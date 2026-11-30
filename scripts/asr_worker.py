#!/usr/bin/env python3
"""Parallel Bengali ASR worker using faster-whisper with ownership vs processing windows.

Runs on an ephemeral GitHub Actions ubuntu-latest worker. Extracts a padded slice
around [ownershipStart, ownershipEnd) from master-audio.wav, runs faster-whisper
with language='bn' and word_timestamps=True, maps word timestamps back to absolute
master-audio seconds, and emits only owned words whose midpoint falls inside
[ownershipStart, ownershipEnd). Never prints story text to CI stdout logs.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
import time
import wave
from pathlib import Path


def probe_wav_duration(wav_path: Path) -> float:
    with wave.open(str(wav_path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--audio", required=True, type=Path)
    ap.add_argument("--chunk-index", required=True, type=int)
    ap.add_argument("--num-chunks", required=True, type=int)
    ap.add_argument("--overlap-sec", default=2.5, type=float)
    ap.add_argument("--model", default="medium")
    ap.add_argument("--threads", default=4, type=int)
    ap.add_argument("--output", required=True, type=Path)
    args = ap.parse_args()

    t0 = time.time()
    duration = probe_wav_duration(args.audio)
    i = args.chunk_index
    n = args.num_chunks
    if not (0 <= i < n):
        raise ValueError(f"chunk_index {i} out of range [0, {n})")

    own_start = (duration * i) / n
    own_end = duration if i == n - 1 else (duration * (i + 1)) / n
    proc_start = max(0.0, own_start - args.overlap_sec)
    proc_end = min(duration, own_end + args.overlap_sec)
    proc_dur = max(0.05, proc_end - proc_start)

    with tempfile.TemporaryDirectory() as td:
        raw_slice_wav = Path(td) / "raw_slice_24k.wav"
        slice_wav = Path(td) / "slice_16k.wav"

        # Slice directly by exact PCM sample position via stdlib wave (immune to source WAV byte_rate header quirks!)
        with wave.open(str(args.audio), "rb") as wf_in:
            sr_in = wf_in.getframerate()
            nch_in = wf_in.getnchannels()
            sw_in = wf_in.getsampwidth()
            total_samples = wf_in.getnframes()
            start_sample = max(0, min(total_samples, int(round(proc_start * sr_in))))
            end_sample = max(start_sample + 1, min(total_samples, int(round(proc_end * sr_in))))
            wf_in.setpos(start_sample)
            slice_pcm = wf_in.readframes(end_sample - start_sample)

        with wave.open(str(raw_slice_wav), "wb") as wf_out:
            wf_out.setnchannels(nch_in)
            wf_out.setsampwidth(sw_in)
            wf_out.setframerate(sr_in)
            wf_out.writeframes(slice_pcm)

        cmd = [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(raw_slice_wav),
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(slice_wav),
        ]
        subprocess.run(cmd, check=True)

        from faster_whisper import WhisperModel
        import numpy as np

        with wave.open(str(slice_wav), "rb") as wf_slice:
            pcm_bytes = wf_slice.readframes(wf_slice.getnframes())
        audio_np = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0

        model = WhisperModel(
            args.model,
            device="cpu",
            compute_type="int8",
            cpu_threads=args.threads,
        )
        # Bengali Unicode script prompt locks Whisper BPE tokens to বাংলা লিপি (prevents Devanagari transliteration)
        bn_script_prompt = "বাংলা ভাষায় স্পষ্ট গল্প ও সংলাপ। স্কুল, শিক্ষক, ছাত্র, সকালবেলা, মা ও দোকানের হিসাব।"
        segments_iter, info = model.transcribe(
            audio_np,
            language="bn",
            task="transcribe",
            beam_size=5,
            word_timestamps=True,
            initial_prompt=bn_script_prompt,
            vad_filter=True,
            vad_parameters={"min_silence_duration_ms": 180, "speech_pad_ms": 120},
            condition_on_previous_text=True,
        )

        owned_words = []
        raw_segments = []
        probs = []

        for seg in segments_iter:
            seg_start = round(proc_start + float(seg.start), 4)
            seg_end = round(proc_start + float(seg.end), 4)
            seg_words = []
            for w in (seg.words or []):
                ws = round(proc_start + float(w.start), 4)
                we = round(max(ws + 0.02, proc_start + float(w.end)), 4)
                mid = 0.5 * (ws + we)
                token = (w.word or "").strip()
                if not token:
                    continue
                prob = round(float(getattr(w, "probability", 0.0)), 4)
                w_obj = {
                    "word": token,
                    "start": max(0.0, min(duration, ws)),
                    "end": max(0.0, min(duration, we)),
                    "probability": prob,
                }
                seg_words.append(w_obj)
                in_owned = (own_start <= mid < own_end) or (i == n - 1 and own_start <= mid <= own_end + 1e-6)
                if in_owned:
                    owned_words.append(w_obj)
                    probs.append(prob)
            raw_segments.append(
                {
                    "start": seg_start,
                    "end": seg_end,
                    "wordCount": len(seg_words),
                }
            )

    avg_prob = round(sum(probs) / len(probs), 4) if probs else 0.0
    elapsed = round(time.time() - t0, 2)
    payload = {
        "schemaVersion": "1.0.0",
        "chunkIndex": i,
        "numChunks": n,
        "audioDurationSeconds": round(duration, 6),
        "ownershipRangeSec": [round(own_start, 6), round(own_end, 6)],
        "processingRangeSec": [round(proc_start, 6), round(proc_end, 6)],
        "language": getattr(info, "language", "bn"),
        "languageProbability": round(float(getattr(info, "language_probability", 1.0)), 4),
        "ownedWordCount": len(owned_words),
        "avgWordProbability": avg_prob,
        "elapsedSeconds": elapsed,
        "ownedWords": owned_words,
        "segmentSummaries": raw_segments,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "OK",
                "chunkIndex": i,
                "ownershipRangeSec": payload["ownershipRangeSec"],
                "ownedWordCount": len(owned_words),
                "avgWordProbability": avg_prob,
                "elapsedSeconds": elapsed,
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
