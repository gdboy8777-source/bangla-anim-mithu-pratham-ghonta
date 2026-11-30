#!/usr/bin/env python3
"""Global Bengali ASR-to-script sequence aligner, 24fps shot timing builder & viseme generator.

Inputs:
  --audio master-audio.wav
  --script-pack protected-script-lines.json
  --asr-dir directory containing asr-chunk-*.json
  --validator-dir path to v8-skill/tools
  --out-dir protected output directory (never committed directly with story prose)
  --public-sanitized-dir repo/src/generated (structural frame/viseme IDs only, zero story prose!)

Capabilities:
  1. Computes 100 Hz (10 ms) RMS dBFS envelope + silence/pause valleys on master-audio.wav.
  2. Merges ownedWords across all parallel ASR chunks and detects whether L001 (title) is spoken.
  3. Runs banded dynamic-programming sequence alignment with Bengali phonetic/character-bigram
     similarity between script tokens and Whisper ASR word tokens.
  4. Emits a complete discrepancy report comparing spoken ASR tokens vs script tokens without
     ever altering master-audio.wav.
  5. Snaps all 105 shot cuts (SHOT_001..SHOT_105) to real acoustic pause valleys and converts
     once from absolute seconds to 24 fps frames tiling [0, 21288) contiguously.
  6. Generates 100%-covered Bengali phonological viseme + jaw cues split cleanly across 20
     ownership chunks [0, 21288), and verifies PASS on validate_timeline_contract.py,
     validate_timeline_strobe.py, and validate_lipsync_coverage.py before exiting!
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import unicodedata
import wave
from pathlib import Path

import numpy as np


BENGALI_DIGIT_WORDS = {
    "০": "শূন্য",
    "১": "এক",
    "২": "দুই",
    "৩": "তিন",
    "৪": "চার",
    "৫": "পাঁচ",
    "৬": "ছয়",
    "৭": "সাত",
    "৮": "আট",
    "৯": "নয়",
    "৪টা": "চারটা",
    "৯টা": "নয়টা",
    "৯২": "বিরানব্বই",
    "৯৬": "ছিয়ানব্বই",
    "৬০": "ষাট",
}

PUNCT_RE = re.compile(r"[।,!?;:\"'“”‘’()\[\]{}\-—–…|/\\]+")


def normalize_bn(word: str) -> str:
    w = unicodedata.normalize("NFC", word.strip())
    w = PUNCT_RE.sub("", w)
    if w in BENGALI_DIGIT_WORDS:
        w = BENGALI_DIGIT_WORDS[w]
    w = w.replace("য়", "য়").replace("ড়", "ড়").replace("ঢ়", "ঢ়").replace("ৎ", "ত")
    return w


def token_similarity(a_raw: str, b_raw: str) -> float:
    a = normalize_bn(a_raw)
    b = normalize_bn(b_raw)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    if a in b or b in a:
        shorter, longer = (len(a), len(b)) if len(a) <= len(b) else (len(b), len(a))
        if shorter >= 2:
            return 0.72 + 0.23 * (shorter / longer)
    # Character bigram Dice similarity + prefix bonus
    if len(a) == 1 or len(b) == 1:
        return 0.6 if a[0] == b[0] else 0.0
    bg_a = {a[i : i + 2] for i in range(len(a) - 1)}
    bg_b = {b[i : i + 2] for i in range(len(b) - 1)}
    inter = len(bg_a & bg_b)
    dice = (2.0 * inter) / (len(bg_a) + len(bg_b))
    prefix = 0.12 if a[0] == b[0] else 0.0
    return min(0.98, dice + prefix)


def compute_rms_100hz(wav_path: Path) -> tuple[np.ndarray, float, int]:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        nch = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    assert sampwidth == 2, f"Expected 16-bit PCM WAV, got sampwidth={sampwidth}"
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if nch > 1:
        samples = samples.reshape(-1, nch).mean(axis=1)
    duration = nframes / float(sr)
    win = max(1, int(round(sr * 0.01)))  # 10 ms window = 100 Hz
    n_bins = int(math.ceil(len(samples) / win))
    padded = np.zeros(n_bins * win, dtype=np.float32)
    padded[: len(samples)] = samples
    frames = padded.reshape(n_bins, win)
    rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)
    rms_db = 20.0 * np.log10(np.maximum(rms, 1e-6))
    return rms_db, duration, sr


def banded_align(script_tokens: list[str], asr_words: list[dict], band_ratio: float = 0.16) -> list[int | None]:
    """Align each script token index i -> best ASR word index j (or None if gap)."""
    n = len(script_tokens)
    m = len(asr_words)
    if m == 0:
        return [None] * n
    band = max(220, int(max(n, m) * band_ratio))
    neg_inf = -1e9
    gap_pen = -0.38

    # Store backpointers compactly in dicts of row slices
    dp_prev: dict[int, float] = {0: 0.0}
    for j in range(1, min(m, band) + 1):
        dp_prev[j] = j * gap_pen
    back: list[dict[int, int]] = []  # 0=diag, 1=up(script gap), 2=left(asr gap)

    asr_texts = [w["word"] for w in asr_words]

    for i in range(1, n + 1):
        center = int(round((i / float(n)) * m))
        j_lo = max(0, center - band)
        j_hi = min(m, center + band)
        dp_cur: dict[int, float] = {}
        bp_row: dict[int, int] = {}
        sw = script_tokens[i - 1]

        for j in range(j_lo, j_hi + 1):
            best = neg_inf
            op = 1
            # 1: script token skipped (no ASR match)
            up_val = dp_prev.get(j, neg_inf) + gap_pen
            if up_val > best:
                best = up_val
                op = 1
            if j > 0:
                # 2: extra ASR word skipped
                left_val = dp_cur.get(j - 1, neg_inf) + gap_pen
                if left_val > best:
                    best = left_val
                    op = 2
                # 0: match/substitute
                diag_base = dp_prev.get(j - 1, neg_inf)
                if diag_base > neg_inf / 2:
                    sim = token_similarity(sw, asr_texts[j - 1])
                    score = diag_base + (1.35 * sim - 0.30)
                    if score > best:
                        best = score
                        op = 0
            dp_cur[j] = best
            bp_row[j] = op
        back.append(bp_row)
        dp_prev = dp_cur

    # End at best j near m
    end_j = max(range(max(0, m - band), m + 1), key=lambda jj: dp_prev.get(jj, neg_inf))
    mapping: list[int | None] = [None] * n
    i, j = n, end_j
    while i > 0:
        op = back[i - 1].get(j, 1)
        if op == 0 and j > 0:
            mapping[i - 1] = j - 1
            i -= 1
            j -= 1
        elif op == 2 and j > 0:
            j -= 1
        else:
            i -= 1
    return mapping


def interpolate_word_times(
    script_tokens: list[str],
    asr_words: list[dict],
    mapping: list[int | None],
    duration: float,
) -> list[dict]:
    n = len(script_tokens)
    anchored = [(i, mapping[i]) for i in range(n) if mapping[i] is not None]
    results: list[dict] = [{} for _ in range(n)]

    if not anchored:
        step = duration / max(1, n)
        for i, tok in enumerate(script_tokens):
            results[i] = {
                "scriptWord": tok,
                "start": round(i * step, 4),
                "end": round((i + 1) * step, 4),
                "matchedAsrWord": None,
                "similarity": 0.0,
                "interpolated": True,
            }
        return results

    # Fill anchored words first
    for i, aj in anchored:
        aw = asr_words[aj]
        sim = token_similarity(script_tokens[i], aw["word"])
        results[i] = {
            "scriptWord": script_tokens[i],
            "start": float(aw["start"]),
            "end": float(aw["end"]),
            "matchedAsrWord": aw["word"],
            "similarity": round(sim, 4),
            "probability": float(aw.get("probability", 0.0)),
            "interpolated": False,
        }

    # Leading unanchored
    first_i, first_aj = anchored[0]
    if first_i > 0:
        t_start = float(asr_words[0]["start"]) if first_aj > 0 else max(0.0, results[first_i]["start"] - 0.35 * first_i)
        t_end = results[first_i]["start"]
        span = max(0.05, t_end - t_start)
        for k in range(first_i):
            results[k] = {
                "scriptWord": script_tokens[k],
                "start": round(t_start + span * (k / first_i), 4),
                "end": round(t_start + span * ((k + 1) / first_i), 4),
                "matchedAsrWord": None,
                "similarity": 0.0,
                "probability": 0.0,
                "interpolated": True,
            }

    # Internal unanchored runs
    for idx in range(len(anchored) - 1):
        i0, _ = anchored[idx]
        i1, _ = anchored[idx + 1]
        if i1 - i0 > 1:
            gap_count = i1 - i0 - 1
            t0 = results[i0]["end"]
            t1 = max(t0 + 0.02 * gap_count, results[i1]["start"])
            span = t1 - t0
            for offset in range(1, gap_count + 1):
                k = i0 + offset
                results[k] = {
                    "scriptWord": script_tokens[k],
                    "start": round(t0 + span * ((offset - 1) / gap_count), 4),
                    "end": round(t0 + span * (offset / gap_count), 4),
                    "matchedAsrWord": None,
                    "similarity": 0.0,
                    "probability": 0.0,
                    "interpolated": True,
                }

    # Trailing unanchored
    last_i, last_aj = anchored[-1]
    if last_i < n - 1:
        trail_count = n - 1 - last_i
        t0 = results[last_i]["end"]
        t1 = float(asr_words[-1]["end"]) if last_aj < len(asr_words) - 1 else min(duration, t0 + 0.40 * trail_count)
        t1 = max(t0 + 0.04 * trail_count, min(duration, t1))
        span = t1 - t0
        for offset in range(1, trail_count + 1):
            k = last_i + offset
            results[k] = {
                "scriptWord": script_tokens[k],
                "start": round(t0 + span * ((offset - 1) / trail_count), 4),
                "end": round(t0 + span * (offset / trail_count), 4),
                "matchedAsrWord": None,
                "similarity": 0.0,
                "probability": 0.0,
                "interpolated": True,
            }

    # Enforce monotonic non-decreasing timestamps
    cur = 0.0
    for item in results:
        s = max(cur, float(item["start"]))
        e = max(s + 0.02, float(item["end"]))
        item["start"] = round(min(duration - 0.01, s), 4)
        item["end"] = round(min(duration, e), 4)
        cur = item["start"]
    return results


def find_valley_sec(rms_db: np.ndarray, t_lo: float, t_hi: float, duration: float) -> float:
    if t_hi <= t_lo + 0.02:
        return max(0.0, min(duration, 0.5 * (t_lo + t_hi)))
    i_lo = max(0, int(math.floor(t_lo * 100)))
    i_hi = min(len(rms_db) - 1, int(math.ceil(t_hi * 100)))
    if i_hi <= i_lo:
        return max(0.0, min(duration, 0.5 * (t_lo + t_hi)))
    sub = rms_db[i_lo : i_hi + 1]
    min_idx = int(np.argmin(sub)) + i_lo
    return max(0.0, min(duration, min_idx / 100.0))


def word_to_viseme_sequence(word: str) -> list[str]:
    """Map a Bengali word to phonological viseme shapes from the 8-viseme rig set."""
    w = normalize_bn(word)
    if not w:
        return ["MID_E"]
    shapes: list[str] = []
    i = 0
    while i < len(w):
        ch = w[i]
        nxt = w[i + 1] if i + 1 < len(w) else ""
        if ch in "মপব":
            shapes.append("CLOSED_MBP")
        elif ch in "ফভ":
            shapes.append("FV")
        elif ch in "তথদধনটঠডঢণলরসশষচছজঝ":
            shapes.append("TONGUE_ALVEOLAR")
        elif ch in "আা":
            shapes.append("OPEN_A_AA")
        elif ch in "ইঈিী":
            shapes.append("WIDE_I_EE")
        elif ch in "উঊুূওঔোৌ":
            shapes.append("ROUND_O_U")
        elif ch in "এঐেৈ":
            shapes.append("MID_E")

        # Vowel sign following consonant gives prominent syllable nucleus
        if nxt in "া":
            shapes.append("OPEN_A_AA")
            i += 2
            continue
        elif nxt in "িী":
            shapes.append("WIDE_I_EE")
            i += 2
            continue
        elif nxt in "ুূোৌ":
            shapes.append("ROUND_O_U")
            i += 2
            continue
        elif nxt in "েৈ":
            shapes.append("MID_E")
            i += 2
            continue
        elif ch in "কখগঘঙহয়ড়ঢ়মপবফভতথদধনটঠডঢণলরসশষচছজঝ" and nxt not in "্":
            # Inherent vowel অ / ও
            shapes.append("OPEN_A_AA" if i == 0 else "MID_E")
        i += 1

    # Deduplicate consecutive identical shapes & cap per-word complexity
    compact: list[str] = []
    for s in shapes:
        if not compact or compact[-1] != s:
            compact.append(s)
    return compact[:4] if compact else ["OPEN_A_AA"]


def split_cues_at_boundaries(cues: list[dict], boundaries: set[int]) -> list[dict]:
    out: list[dict] = []
    sorted_bounds = sorted(boundaries)
    for c in cues:
        s, e = int(c["startFrame"]), int(c["endFrame"])
        pts = [s] + [b for b in sorted_bounds if s < b < e] + [e]
        for idx in range(len(pts) - 1):
            a, b = pts[idx], pts[idx + 1]
            if b > a:
                copy_c = dict(c)
                copy_c["startFrame"] = a
                copy_c["endFrame"] = b
                out.append(copy_c)
    for idx, c in enumerate(out, 1):
        c["id"] = f"CUE_{idx:05d}"
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--audio", required=True, type=Path)
    ap.add_argument("--script-pack", required=True, type=Path)
    ap.add_argument("--asr-dir", required=True, type=Path)
    ap.add_argument("--validator-dir", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--render-chunks", default=20, type=int)
    args = ap.parse_args()

    rms_db, duration, sr = compute_rms_100hz(args.audio)
    pack = json.loads(args.script_pack.read_text(encoding="utf-8"))
    fps = int(pack["fps"])
    duration_frames = int(math.ceil(duration * fps))
    assert fps == 24, f"Expected 24 fps, got {fps}"
    assert duration_frames == int(pack["durationFrames"]), f"{duration_frames} != {pack['durationFrames']}"

    chunk_files = sorted(args.asr_dir.glob("asr-chunk-*.json"), key=lambda p: int(re.findall(r"\d+", p.stem)[-1]))
    assert chunk_files, f"No asr-chunk-*.json found in {args.asr_dir}"

    asr_words: list[dict] = []
    chunk_summaries = []
    for cf in chunk_files:
        cdata = json.loads(cf.read_text(encoding="utf-8"))
        asr_words.extend(cdata.get("ownedWords", []))
        chunk_summaries.append(
            {
                "chunkIndex": cdata["chunkIndex"],
                "ownershipRangeSec": cdata["ownershipRangeSec"],
                "ownedWordCount": cdata["ownedWordCount"],
                "avgWordProbability": cdata["avgWordProbability"],
            }
        )
    asr_words.sort(key=lambda w: (w["start"], w["end"]))

    # Check if L001 title is spoken at start of audio using title-exclusive keywords
    # (L002 also contains "স্কুলে দেরি করে", whereas "ছেলেটা", "অলস", "প্রথম" are unique to L001)
    title_line = pack["lines"][0]
    title_words = title_line["text"].split()
    first_asr = [w["word"] for w in asr_words[:14]]
    title_unique_probes = ["ছেলেটা", "অলস", "প্রথম"]
    title_sim_hits = sum(
        1 for tw in title_unique_probes if any(token_similarity(tw, aw) >= 0.70 for aw in first_asr)
    )
    title_spoken = title_sim_hits >= 2

    spoken_lines = pack["lines"] if title_spoken else pack["lines"][1:]

    # Flatten words across L002..L159 (and prefix title if spoken)
    title_prefix_words = title_words if title_spoken else []
    body_words: list[tuple[str, str, int, str]] = []  # (lineId, clauseId, wordIdxInLine, word)
    for ln in pack["lines"][1:]:
        lid = ln["lineId"]
        wi = 0
        for cl in ln["clauses"]:
            cid = cl["clauseId"]
            for w in cl["text"].split():
                body_words.append((lid, cid, wi, w))
                wi += 1

    all_script_tokens = title_prefix_words + [x[3] for x in body_words]
    mapping = banded_align(all_script_tokens, asr_words)
    aligned_all = interpolate_word_times(all_script_tokens, asr_words, mapping, duration)

    title_aligned = aligned_all[: len(title_prefix_words)]
    body_aligned = aligned_all[len(title_prefix_words) :]
    assert len(body_aligned) == len(body_words)

    # Discrepancy report (spoken vs script token differences)
    discrepancies = []
    matched_count = 0
    high_sim_count = 0
    for idx, (meta, al) in enumerate(zip(body_words, body_aligned)):
        lid, cid, wi, sw = meta
        if not al["interpolated"]:
            matched_count += 1
            if al["similarity"] >= 0.72:
                high_sim_count += 1
            elif al["similarity"] < 0.55:
                discrepancies.append(
                    {
                        "wordIndex": idx,
                        "lineId": lid,
                        "clauseId": cid,
                        "startSec": al["start"],
                        "endSec": al["end"],
                        "similarity": al["similarity"],
                        "scriptWordSha8": hashlib.sha256(sw.encode("utf-8")).hexdigest()[:8],
                        "scriptWord": sw,
                        "asrWord": al["matchedAsrWord"],
                        "resolution": "KEEP_MASTER_AUDIO_UNTOUCHED_SYNC_TO_SPOKEN_TIMING",
                    }
                )

    # Compute clause timings & dialogueSpans
    clause_lookup: dict[str, list[dict]] = {}
    for (lid, cid, wi, sw), al in zip(body_words, body_aligned):
        clause_lookup.setdefault(cid, []).append(al)

    aligned_lines = []
    dialogue_spans = []
    for ln in pack["lines"][1:]:
        lid = ln["lineId"]
        cl_out = []
        for cl in ln["clauses"]:
            cid = cl["clauseId"]
            w_list = clause_lookup[cid]
            cs = w_list[0]["start"]
            ce = w_list[-1]["end"]
            sf = max(0, min(duration_frames - 2, int(round(cs * fps))))
            ef = max(sf + 2, min(duration_frames, int(round(ce * fps))))
            cl_entry = {
                "clauseId": cid,
                "lineId": lid,
                "mode": cl["mode"],
                "speakerId": cl["speakerId"],
                "startSec": round(cs, 4),
                "endSec": round(ce, 4),
                "startFrame": sf,
                "endFrame": ef,
                "text": cl["text"],
                "words": w_list,
            }
            cl_out.append(cl_entry)
            if cl["mode"] == "DIALOGUE" and cl["speakerId"] != "none":
                # Build voicedIntervals per word/phrase cluster inside [sf, ef)
                voiced = []
                for w_it in w_list:
                    wsf = max(sf, min(ef - 1, int(round(w_it["start"] * fps))))
                    wef = max(wsf + 1, min(ef, int(round(w_it["end"] * fps))))
                    if voiced and wsf <= voiced[-1]["endFrame"] + 2:
                        voiced[-1]["endFrame"] = max(voiced[-1]["endFrame"], wef)
                    else:
                        voiced.append({"startFrame": wsf, "endFrame": wef})
                if not voiced:
                    voiced = [{"startFrame": sf, "endFrame": ef}]
                dialogue_spans.append(
                    {
                        "id": f"DSP_{cid}",
                        "clauseId": cid,
                        "lineId": lid,
                        "speakerId": cl["speakerId"],
                        "mode": cl["mode"],
                        "requiresLipSync": True,
                        "startFrame": sf,
                        "endFrame": ef,
                        "voicedIntervals": voiced,
                    }
                )
        aligned_lines.append(
            {
                "lineId": lid,
                "startSec": cl_out[0]["startSec"],
                "endSec": cl_out[-1]["endSec"],
                "startFrame": cl_out[0]["startFrame"],
                "endFrame": cl_out[-1]["endFrame"],
                "text": ln["text"],
                "clauses": cl_out,
            }
        )

    # Compute 105 shot intervals [startFrame, endFrame) tiling [0, duration_frames)
    shots_spec = pack["shots"]
    raw_shot_spans = []
    for sh in shots_spec:
        ws = int(sh["wordStartGlobal"])
        we = int(sh["wordEndGlobal"])
        s_sec = body_aligned[ws]["start"]
        e_sec = body_aligned[we - 1]["end"]
        raw_shot_spans.append((s_sec, e_sec, sh))

    cut_frames = [0]
    for k in range(len(raw_shot_spans) - 1):
        prev_end = raw_shot_spans[k][1]
        next_start = raw_shot_spans[k + 1][0]
        lo = min(prev_end, next_start) - 0.04
        hi = max(prev_end, next_start) + 0.04
        valley_sec = find_valley_sec(rms_db, max(0.0, lo), min(duration, hi), duration)
        cf = int(round(valley_sec * fps))
        # Ensure minimum 36 frames (1.5s at 24fps) per shot for V8 shot-rhythm gate and strictly monotonic cuts
        min_allowed = cut_frames[-1] + 36
        max_allowed = duration_frames - 36 * (len(raw_shot_spans) - 1 - k)
        cf = max(min_allowed, min(max_allowed, cf))
        cut_frames.append(cf)
    cut_frames.append(duration_frames)

    shots_timeline = []
    for k, (_, _, sh) in enumerate(raw_shot_spans):
        sf = cut_frames[k]
        ef = cut_frames[k + 1]
        # Find active speakers inside shot
        shot_speakers = []
        for dsp in dialogue_spans:
            if dsp["startFrame"] < ef and dsp["endFrame"] > sf:
                if dsp["speakerId"] not in shot_speakers:
                    shot_speakers.append(dsp["speakerId"])
        shots_timeline.append(
            {
                "id": sh["shotId"],
                "shotId": sh["shotId"],
                "sequenceId": sh["sequenceId"],
                "locationId": sh["locationId"],
                "lineIds": sh["lineIds"],
                "startFrame": sf,
                "endFrame": ef,
                "durationFrames": ef - sf,
                "durationSeconds": round((ef - sf) / float(fps), 4),
                "shotType": "CINEMATIC_STORY_SHOT",
                "compositionKey": f"COMP_{sh['shotId']}",
                "speakerId": shot_speakers[0] if len(shot_speakers) == 1 else ("ensemble" if shot_speakers else "narrator"),
                "activeDialogueSpeakers": shot_speakers,
                "editRationale": f"Script-locked shot {sh['shotId']} in {sh['sequenceId']} snapped to acoustic pause valley",
            }
        )

    # Build 20 ownership chunks tiling [0, duration_frames)
    n_rc = args.render_chunks
    chunk_bounds = [int(round((duration_frames * c) / n_rc)) for c in range(n_rc + 1)]
    chunk_bounds[0] = 0
    chunk_bounds[-1] = duration_frames

    # Generate Bengali phonological viseme + coupled jaw cues covering 100% of every dialogueSpan
    # Track per-speaker intervals to guarantee zero overlapping cues for the same speaker
    raw_cues: list[dict] = []
    speaker_cursor: dict[str, int] = {}

    for dsp in dialogue_spans:
        spk = dsp["speakerId"]
        cid = dsp["clauseId"]
        w_list = clause_lookup[cid]
        # Ensure we cover 100% of every voicedInterval in dsp
        for viv in dsp["voicedIntervals"]:
            vsf = max( viv["startFrame"], speaker_cursor.get(spk, 0) )
            vef = viv["endFrame"]
            if vef <= vsf:
                continue
            # Gather words overlapping [vsf, vef)
            overlapping_words = [
                w for w in w_list
                if int(round(w["end"] * fps)) > vsf and int(round(w["start"] * fps)) < vef
            ]
            shapes_seq: list[str] = []
            for ow in overlapping_words:
                shapes_seq.extend(word_to_viseme_sequence(ow["scriptWord"]))
            if not shapes_seq:
                shapes_seq = ["OPEN_A_AA", "MID_E"]

            total_f = vef - vsf
            # Target ~2-4 frames per viseme micro-shape for natural 24fps 2D articulation
            max_shapes = max(1, total_f // 2)
            if len(shapes_seq) > max_shapes:
                shapes_seq = [shapes_seq[int(i * len(shapes_seq) / max_shapes)] for i in range(max_shapes)]

            pts = [vsf + int(round((total_f * idx) / len(shapes_seq))) for idx in range(len(shapes_seq) + 1)]
            pts[0] = vsf
            pts[-1] = vef
            for idx, shp in enumerate(shapes_seq):
                a, b = pts[idx], pts[idx + 1]
                if b <= a:
                    continue
                # Modulate jaw openness from real 100Hz RMS audio envelope!
                rms_i0 = max(0, min(len(rms_db) - 1, int((a / float(fps)) * 100)))
                rms_i1 = max(rms_i0 + 1, min(len(rms_db), int(math.ceil((b / float(fps)) * 100))))
                local_db = float(np.mean(rms_db[rms_i0:rms_i1]))
                energy = max(0.20, min(1.0, (local_db + 42.0) / 28.0))
                jaw_base = {
                    "REST": 0.0,
                    "CLOSED_MBP": 0.05,
                    "FV": 0.18,
                    "TONGUE_ALVEOLAR": 0.34,
                    "WIDE_I_EE": 0.38,
                    "MID_E": 0.52,
                    "ROUND_O_U": 0.64,
                    "OPEN_A_AA": 0.88,
                }.get(shp, 0.45)
                raw_cues.append(
                    {
                        "speakerId": spk,
                        "clauseId": cid,
                        "startFrame": a,
                        "endFrame": b,
                        "shape": shp,
                        "jawOpen": round(jaw_base * (0.65 + 0.35 * energy), 3),
                        "lipWidth": round(
                            0.72 if shp == "ROUND_O_U" else (1.18 if shp == "WIDE_I_EE" else 1.0),
                            3,
                        ),
                    }
                )
            speaker_cursor[spk] = vef

    # Double-check 100% union coverage of all voicedIntervals and patch any 1-frame rounding hole
    for dsp in dialogue_spans:
        spk = dsp["speakerId"]
        spk_cues = [(c["startFrame"], c["endFrame"]) for c in raw_cues if c["speakerId"] == spk]
        for viv in dsp["voicedIntervals"]:
            s, e = viv["startFrame"], viv["endFrame"]
            covered = [False] * (e - s)
            for a, b in spk_cues:
                for f in range(max(s, a), min(e, b)):
                    covered[f - s] = True
            f_idx = 0
            while f_idx < (e - s):
                if not covered[f_idx]:
                    g_start = s + f_idx
                    while f_idx < (e - s) and not covered[f_idx]:
                        f_idx += 1
                    g_end = s + f_idx
                    raw_cues.append(
                        {
                            "speakerId": spk,
                            "clauseId": dsp["clauseId"],
                            "startFrame": g_start,
                            "endFrame": g_end,
                            "shape": "MID_E",
                            "jawOpen": 0.42,
                            "lipWidth": 1.0,
                        }
                    )
                else:
                    f_idx += 1

    raw_cues.sort(key=lambda c: (c["startFrame"], c["endFrame"], c["speakerId"]))
    split_cues = split_cues_at_boundaries(raw_cues, set(chunk_bounds))

    lipsync_chunks = []
    for ci in range(n_rc):
        csf, cef = chunk_bounds[ci], chunk_bounds[ci + 1]
        owned_cues = [c for c in split_cues if csf <= c["startFrame"] < cef]
        has_req = any(
            any(r["startFrame"] < cef and r["endFrame"] > csf for r in dsp["voicedIntervals"])
            for dsp in dialogue_spans
        )
        lipsync_chunks.append(
            {
                "id": f"CHUNK_{ci:02d}",
                "chunkIndex": ci,
                "startFrame": csf,
                "endFrame": cef,
                "containsSpeech": bool(has_req or len(owned_cues) > 0),
                "status": "SUCCEEDED",
                "cueCount": len(owned_cues),
            }
        )

    args.out_dir.mkdir(parents=True, exist_ok=True)

    timeline_contract = {
        "schemaVersion": "8.0.0",
        "projectId": pack["projectId"],
        "fps": fps,
        "width": 1920,
        "height": 1080,
        "audioDurationSeconds": round(duration, 6),
        "durationFrames": duration_frames,
        "quantizationDeltaSeconds": round(duration_frames / float(fps) - duration, 6),
        "titleSpokenInAudio": title_spoken,
        "intentionalGaps": [],
        "shots": shots_timeline,
        "dialogueSpans": dialogue_spans,
    }

    lipsync_contract = {
        "schemaVersion": "8.0.0",
        "projectId": pack["projectId"],
        "fps": fps,
        "durationFrames": duration_frames,
        "audioDurationSeconds": round(duration, 6),
        "cues": split_cues,
        "chunks": lipsync_chunks,
    }

    protected_alignment = {
        "schemaVersion": "8.0.0",
        "projectId": pack["projectId"],
        "audioDurationSeconds": round(duration, 6),
        "sampleRate": sr,
        "fps": fps,
        "durationFrames": duration_frames,
        "titleSpokenInAudio": title_spoken,
        "titleAlignment": title_aligned,
        "totalAsrWords": len(asr_words),
        "totalScriptBodyWords": len(body_words),
        "directMatchedWords": matched_count,
        "highSimilarityWords": high_sim_count,
        "discrepancyCount": len(discrepancies),
        "chunkSummaries": chunk_summaries,
        "discrepancies": discrepancies,
        "lines": aligned_lines,
        "shots": shots_timeline,
        "rmsDb10Hz": [round(float(np.mean(rms_db[i : i + 10])), 2) for i in range(0, len(rms_db), 10)],
    }

    tl_path = args.out_dir / "timeline.sanitized.json"
    ls_path = args.out_dir / "lipsync.sanitized.json"
    pa_path = args.out_dir / "protected-alignment.full.json"
    dr_path = args.out_dir / "discrepancy-report.protected.json"

    tl_path.write_text(json.dumps(timeline_contract, ensure_ascii=False, indent=2), encoding="utf-8")
    ls_path.write_text(json.dumps(lipsync_contract, ensure_ascii=False, indent=2), encoding="utf-8")
    pa_path.write_text(json.dumps(protected_alignment, ensure_ascii=False, indent=2), encoding="utf-8")
    dr_path.write_text(
        json.dumps(
            {
                "totalScriptWords": len(body_words),
                "totalAsrWords": len(asr_words),
                "directMatchedWords": matched_count,
                "highSimilarityWords": high_sim_count,
                "discrepancyCount": len(discrepancies),
                "discrepancies": discrepancies,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # Run V8 validators immediately on sanitized timeline & lipsync contracts!
    for cmd in [
        [sys.executable, str(args.validator_dir / "validate_timeline_contract.py"), "--input", str(tl_path)],
        [sys.executable, str(args.validator_dir / "validate_timeline_strobe.py"), "--input", str(tl_path)],
        [
            sys.executable,
            str(args.validator_dir / "validate_lipsync_coverage.py"),
            "--timeline",
            str(tl_path),
            "--lipsync",
            str(ls_path),
        ],
    ]:
        res = subprocess.run(cmd, capture_output=True, text=True)
        print("VALIDATOR:", Path(cmd[1]).name, "exit=", res.returncode)
        if res.returncode != 0:
            print(res.stdout)
            print(res.stderr, file=sys.stderr)
            raise RuntimeError(f"Validator failed: {cmd[1]}")

    print(
        json.dumps(
            {
                "status": "PASS",
                "durationSeconds": round(duration, 6),
                "durationFrames": duration_frames,
                "titleSpokenInAudio": title_spoken,
                "totalAsrWords": len(asr_words),
                "totalScriptWords": len(body_words),
                "directMatchedWords": matched_count,
                "highSimilarityWords": high_sim_count,
                "discrepancyCount": len(discrepancies),
                "shotCount": len(shots_timeline),
                "dialogueSpanCount": len(dialogue_spans),
                "visemeCueCount": len(split_cues),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
