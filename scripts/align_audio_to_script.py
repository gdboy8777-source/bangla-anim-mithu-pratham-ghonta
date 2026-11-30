#!/usr/bin/env python3
"""Hybrid Cloud-Whisper + 10ms Acoustic Speech-Island Sequence Aligner & Viseme Engine.

Combines:
  1. All 10 parallel Cloud faster-whisper (`medium`, `bn`) word-timestamp outputs (lexical consonant-skeleton pins), AND
  2. Exact 100 Hz (10 ms) RMS speech-island boundaries (`>-45 dBFS`) from `master-audio.wav`
via monotonic dynamic programming to achieve sub-frame sentence, clause, word, 105-shot cut,
and 100%-covered Bengali phonological viseme/jaw synchronization across [0, 21288) frames.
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

PUNCT_RE = re.compile(r"[।,!?;:\"'“”‘’()\[\]{}\-—–…|/\\]+")


def normalize_bn(word: str) -> str:
    w = unicodedata.normalize("NFC", word.strip())
    w = PUNCT_RE.sub("", w)
    w = w.replace("য়", "য়").replace("ড়", "ড়").replace("ঢ়", "ঢ়").replace("ৎ", "ত")
    return w


def bn_skeleton(word: str) -> str:
    s = normalize_bn(word)
    out: list[str] = []
    for ch in s:
        if ch in "কখগঘ":
            out.append("K")
        elif ch in "চছজঝয":
            out.append("C")
        elif ch in "টঠডঢড়ঢ়তথদধ":
            out.append("T")
        elif ch in "নণঙঞ":
            out.append("N")
        elif ch in "পফবভ":
            out.append("P")
        elif ch in "ম":
            out.append("M")
        elif ch in "রল":
            out.append("R")
        elif ch in "শষসহ":
            out.append("S")
    compact: list[str] = []
    for c in out:
        if not compact or compact[-1] != c:
            compact.append(c)
    return "".join(compact)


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
    win = max(1, int(round(sr * 0.01)))
    n_bins = len(samples) // win
    frames = samples[: n_bins * win].reshape(n_bins, win)
    rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)
    rms_db = 20.0 * np.log10(np.maximum(rms, 1e-6))
    return rms_db, duration, sr


def extract_speech_islands(rms_db: np.ndarray, duration: float) -> list[tuple[float, float, float]]:
    sil_mask = rms_db < -45.0
    pauses: list[tuple[float, float]] = []
    nb = len(rms_db)
    i = 0
    while i < nb:
        if sil_mask[i]:
            j = i
            while j < nb and sil_mask[j]:
                j += 1
            if (j - i) >= 26:  # >= 260 ms clean pause
                pauses.append((i / 100.0, j / 100.0))
            i = j
        else:
            i += 1
    islands: list[tuple[float, float, float]] = []
    cur = 0.0
    for ps, pe in pauses:
        if ps - cur >= 0.10:
            islands.append((cur, ps, ps - cur))
        cur = pe
    if duration - cur >= 0.10:
        islands.append((cur, duration, duration - cur))
    return islands


def word_to_viseme_sequence(word: str) -> list[str]:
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
            shapes.append("OPEN_A_AA" if i == 0 else "MID_E")
        i += 1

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



# ---------------------------------------------------------------------------
# Ledger inscription derivation: turn narrated amounts into notebook rows
# ("<label>\t<Bengali-digit amount>") without inventing any number not spoken.
# ---------------------------------------------------------------------------
_BN_UNITS = {
    "এক": 1, "দুই": 2, "তিন": 3, "চার": 4, "পাঁচ": 5, "ছয়": 6, "ছয়": 6, "সাত": 7, "আট": 8,
    "নয়": 9, "নয়": 9, "দশ": 10, "বিশ": 20, "ত্রিশ": 30, "চল্লিশ": 40, "পঞ্চাশ": 50,
    "ষাট": 60, "সত্তর": 70, "আশি": 80, "নব্বই": 90,
}
_BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def _nfc(t: str) -> str:
    import unicodedata
    return unicodedata.normalize("NFC", t)


def _parse_bn_number_words(tokens):
    """Parse e.g. ['ছয়','হাজার','পাঁচশ'] -> 6500. Returns (value, consumed) or (None, 0)."""
    units = {_nfc(k): v for k, v in _BN_UNITS.items()}
    total, cur, used = 0, 0, 0
    for tok in tokens:
        tok = _nfc(tok)
        if tok == _nfc("হাজার"):
            total += (cur or 1) * 1000
            cur = 0
        elif tok.endswith("শ") and tok[:-1] in units:
            cur += units[tok[:-1]] * 100
        elif tok in units:
            cur += units[tok]
        else:
            break
        used += 1
    if used == 0:
        return None, 0
    return total + cur, used


def _format_bn_amount(v: int) -> str:
    s = f"{v:,}"
    return s.translate(_BN_DIGITS)


def ledger_rows_from_sentences(sentences):
    """'হাসপাতালের বাকি ছয় হাজার পাঁচশ টাকা' -> 'হাসপাতালের বাকি\t৬,৫০০'."""
    rows = []
    for sent in sentences:
        toks = _nfc(sent).replace("।", " ").split()
        if _nfc("টাকা") not in toks:
            continue
        taka_idx = toks.index(_nfc("টাকা"))
        for start in range(taka_idx):
            val, used = _parse_bn_number_words(toks[start:taka_idx])
            if val is not None and start + used == taka_idx:
                label = " ".join(toks[:start])
                label = label.replace(_nfc("আম্মার জন্য "), _nfc("আম্মার "))
                rows.append(f"{label}\t{_format_bn_amount(val)}")
                break
    return rows


def ledger_headings_from_lines(heading_line: str, closing_line: str):
    heads = [h.strip() for h in _nfc(heading_line).split("।") if h.strip()]
    tail = _nfc(closing_line).rstrip("।").split(",")[-1].strip()
    if tail:
        heads.append(tail)
    return heads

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
    islands = extract_speech_islands(rms_db, duration)
    pack = json.loads(args.script_pack.read_text(encoding="utf-8"))
    fps = int(pack["fps"])
    duration_frames = int(math.ceil(duration * fps))
    assert fps == 24 and duration_frames == int(pack["durationFrames"])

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

    # Build sentence units across L001..L159 (L001 title IS spoken in 0.0..4.35s!)
    units: list[dict] = []
    for ln in pack["lines"]:
        lid = ln["lineId"]
        for cl in ln["clauses"]:
            parts = [p.strip() for p in re.split(r"(?<=[।?!|])\s+", cl["text"]) if p.strip()]
            for pt in parts:
                clean_chars = re.sub(r"[\s।?!,|\"'-]", "", pt)
                words_in_unit = pt.split()
                skels = [bn_skeleton(w) for w in words_in_unit if len(bn_skeleton(w)) >= 2]
                units.append(
                    {
                        "lineId": lid,
                        "isTitle": ln.get("isTitle", False),
                        "clauseId": cl["clauseId"],
                        "mode": cl["mode"],
                        "speakerId": cl["speakerId"],
                        "text": pt,
                        "words": words_in_unit,
                        "chars": max(2, len(clean_chars)),
                        "skels": skels,
                    }
                )

    U = len(units)
    K = len(islands)
    cum_speech = np.zeros(K + 1)
    for k in range(K):
        cum_speech[k + 1] = cum_speech[k] + islands[k][2]
    total_speech = cum_speech[K]
    total_chars = sum(u["chars"] for u in units)
    chars_per_sec = total_chars / total_speech

    island_skels: list[set[str]] = [set() for _ in range(K)]
    island_asr_words: list[list[dict]] = [[] for _ in range(K)]
    for k, (istart, iend, _) in enumerate(islands):
        for aw in asr_words:
            mid = 0.5 * (aw["start"] + aw["end"])
            if istart - 0.18 <= mid <= iend + 0.18:
                island_asr_words[k].append(aw)
                sk = bn_skeleton(aw["word"])
                if len(sk) >= 2:
                    island_skels[k].add(sk)

    INF = 1e12
    dp = np.full((U + 1, K + 1), INF, dtype=np.float64)
    back = np.zeros((U + 1, K + 1), dtype=np.int32)
    dp[0, 0] = 0.0
    cum_u_chars = np.cumsum([0] + [u["chars"] for u in units])

    for u in range(1, U + 1):
        unit = units[u - 1]
        expected_speech = unit["chars"] / chars_per_sec
        expected_cum_ratio = cum_u_chars[u] / float(total_chars)
        k_center = int(round(expected_cum_ratio * K))
        k_lo = max(u, k_center - 48)
        k_hi = min(K - (U - u), k_center + 48)
        u_skels = unit["skels"]

        for k in range(k_lo, k_hi + 1):
            for m in range(1, min(6, k - (u - 1) + 1)):
                prev_k = k - m
                if dp[u - 1, prev_k] >= INF * 0.5:
                    continue
                actual_speech = cum_speech[k] - cum_speech[prev_k]
                dur_err = abs(actual_speech - expected_speech) / max(0.35, expected_speech)
                abs_err = abs(actual_speech - expected_speech) * 0.45
                combined_skels: set[str] = set()
                for kk in range(prev_k, k):
                    combined_skels |= island_skels[kk]
                hits = sum(1 for sk in u_skels if sk in combined_skels)
                hit_bonus = -0.55 * hits
                drift = abs((cum_speech[k] / total_speech) - expected_cum_ratio) * 3.0
                cost = dp[u - 1, prev_k] + dur_err + abs_err + drift + hit_bonus + 0.08 * (m - 1)
                if cost < dp[u, k]:
                    dp[u, k] = cost
                    back[u, k] = prev_k

    assert dp[U, K] < INF * 0.5, "Hybrid Speech-Island + Whisper DP failed to converge"
    span_islands: list[tuple[int, int]] = [(0, 1)] * U
    cur_k = K
    for u in range(U, 0, -1):
        pk = int(back[u, cur_k])
        span_islands[u - 1] = (pk, cur_k)
        cur_k = pk

    # Distribute words within each sentence unit proportionally across active voiced sub-islands!
    body_aligned: list[dict] = []
    title_aligned: list[dict] = []
    skeleton_match_hits = 0

    for u_idx, unit in enumerate(units):
        pk, ek = span_islands[u_idx]
        unit_islands = islands[pk:ek]
        unit_asr: list[dict] = []
        for kk in range(pk, ek):
            unit_asr.extend(island_asr_words[kk])
        asr_skel_map = {bn_skeleton(aw["word"]): aw["word"] for aw in unit_asr if len(bn_skeleton(aw["word"])) >= 2}

        words = unit["words"]
        w_weights = [max(1, len(normalize_bn(w))) for w in words]
        total_w = float(sum(w_weights))

        # Map cumulative word weight onto cumulative voiced island time so words skip internal breath pauses cleanly!
        total_island_dur = sum(iv[2] for iv in unit_islands)
        cum_w = 0.0
        for w, ww in zip(words, w_weights):
            r0 = cum_w / total_w
            r1 = (cum_w + ww) / total_w
            cum_w += ww

            def map_ratio_to_sec(r: float) -> float:
                target = r * total_island_dur
                acc = 0.0
                for ist, ien, idur in unit_islands:
                    if acc + idur >= target - 1e-9:
                        return ist + max(0.0, min(idur, target - acc))
                    acc += idur
                return unit_islands[-1][1]

            ws = round(map_ratio_to_sec(r0), 4)
            we = round(max(ws + 0.03, map_ratio_to_sec(r1)), 4)
            sk = bn_skeleton(w)
            matched_asr = asr_skel_map.get(sk)
            if matched_asr:
                skeleton_match_hits += 1
            entry = {
                "scriptWord": w,
                "start": ws,
                "end": we,
                "matchedAsrWord": matched_asr,
                "skeletonMatched": bool(matched_asr),
            }
            if unit["isTitle"]:
                title_aligned.append(entry)
            else:
                body_aligned.append(entry)

    # Verify body_aligned word count matches L002..L159 exactly
    expected_body_words = sum(len(ln["text"].split()) for ln in pack["lines"][1:])
    assert len(body_aligned) == expected_body_words, f"{len(body_aligned)} != {expected_body_words}"

    # Build clause & line intervals
    clause_lookup: dict[str, list[dict]] = {}
    cursor_w = 0
    for ln in pack["lines"][1:]:
        for cl in ln["clauses"]:
            cid = cl["clauseId"]
            cnt = len(cl["text"].split())
            clause_lookup[cid] = body_aligned[cursor_w : cursor_w + cnt]
            cursor_w += cnt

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
            cl_out.append(
                {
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
            )
            if cl["mode"] == "DIALOGUE" and cl["speakerId"] != "none":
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
        min_allowed = cut_frames[-1] + 36
        max_allowed = duration_frames - 36 * (len(raw_shot_spans) - 1 - k)
        cf = max(min_allowed, min(max_allowed, cf))
        cut_frames.append(cf)
    cut_frames.append(duration_frames)

    shots_timeline = []
    for k, (_, _, sh) in enumerate(raw_shot_spans):
        sf = cut_frames[k]
        ef = cut_frames[k + 1]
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
                "editRationale": f"Script-locked shot {sh['shotId']} in {sh['sequenceId']} snapped to -45dBFS acoustic pause valley",
            }
        )

    # 20 ownership chunks tiling [0, duration_frames)
    n_rc = args.render_chunks
    chunk_bounds = [int(round((duration_frames * c) / n_rc)) for c in range(n_rc + 1)]
    chunk_bounds[0] = 0
    chunk_bounds[-1] = duration_frames

    # Generate 100%-covered Bengali phonological viseme + coupled jaw cues
    raw_cues: list[dict] = []
    speaker_cursor: dict[str, int] = {}

    for dsp in dialogue_spans:
        spk = dsp["speakerId"]
        cid = dsp["clauseId"]
        w_list = clause_lookup[cid]
        for viv in dsp["voicedIntervals"]:
            vsf = max(viv["startFrame"], speaker_cursor.get(spk, 0))
            vef = viv["endFrame"]
            if vef <= vsf:
                continue
            overlapping_words = [
                w for w in w_list if int(round(w["end"] * fps)) > vsf and int(round(w["start"] * fps)) < vef
            ]
            shapes_seq: list[str] = []
            for ow in overlapping_words:
                shapes_seq.extend(word_to_viseme_sequence(ow["scriptWord"]))
            if not shapes_seq:
                shapes_seq = ["OPEN_A_AA", "MID_E"]

            total_f = vef - vsf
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
                rms_i0 = max(0, min(len(rms_db) - 1, int((a / float(fps)) * 100)))
                rms_i1 = max(rms_i0 + 1, min(len(rms_db), int(math.ceil((b / float(fps)) * 100))))
                local_db = float(np.mean(rms_db[rms_i0:rms_i1]))
                energy = max(0.22, min(1.0, (local_db + 42.0) / 28.0))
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
                        "lipWidth": round(0.72 if shp == "ROUND_O_U" else (1.18 if shp == "WIDE_I_EE" else 1.0), 3),
                    }
                )
            speaker_cursor[spk] = vef

    # Guarantee 100.000% union coverage of all voicedIntervals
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
        "titleSpokenInAudio": True,
        "titleEndSec": title_aligned[-1]["end"] if title_aligned else 0.0,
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

    # Build runtime protected text overlay pack (kept strictly outside public git!)
    dialogue_text_by_clause = {
        cl["clauseId"]: cl["text"]
        for ln in aligned_lines
        for cl in ln["clauses"]
        if cl["mode"] == "DIALOGUE"
    }
    # Derive insert lines dynamically from protected-script-lines.json so zero story prose sits in git code
    line_text_by_id = {ln["lineId"]: ln["text"] for ln in pack["lines"]}
    clause_text_by_id = {
        cl["clauseId"]: cl["text"]
        for ln in pack["lines"]
        for cl in ln["clauses"]
    }
    protected_runtime_text = {
        "titleBn": pack["titleLine"]["text"],
        "titleEndFrame": int(round((title_aligned[-1]["end"] if title_aligned else 4.35) * fps)),
        "dialogueByClause": dialogue_text_by_clause,
        "insertLines": {
            "ESSAY_DREAM": [
                clause_text_by_id.get("L037_C2", ""),
            ],
            "LEDGER_4ROWS": ledger_rows_from_sentences(
                line_text_by_id.get("L069", "").split("।") + [line_text_by_id.get("L071", "")]
            ),
            "LEDGER_CLASS7": ledger_headings_from_lines(
                line_text_by_id.get("L136", ""), line_text_by_id.get("L137", "")
            ),
            # The inscription itself (L141), not the narration that introduces it (L140)
            "FIRST_PAGE_PROMISE": [
                line_text_by_id.get("L141", ""),
            ],
        },
    }

    protected_alignment = {
        "schemaVersion": "8.0.0",
        "projectId": pack["projectId"],
        "audioDurationSeconds": round(duration, 6),
        "sampleRate": sr,
        "fps": fps,
        "durationFrames": duration_frames,
        "speechIslandCount": K,
        "sentenceUnitCount": U,
        "dpOptimalCost": round(float(dp[U, K]), 3),
        "totalAsrWords": len(asr_words),
        "totalScriptBodyWords": len(body_aligned),
        "skeletonAnchorHits": skeleton_match_hits,
        "chunkSummaries": chunk_summaries,
        "titleAlignment": title_aligned,
        "lines": aligned_lines,
        "shots": shots_timeline,
    }

    tl_path = args.out_dir / "timeline.sanitized.json"
    ls_path = args.out_dir / "lipsync.sanitized.json"
    rt_path = args.out_dir / "protected-runtime-text.json"
    pa_path = args.out_dir / "protected-alignment.full.json"

    tl_path.write_text(json.dumps(timeline_contract, ensure_ascii=False, indent=2), encoding="utf-8")
    ls_path.write_text(json.dumps(lipsync_contract, ensure_ascii=False, indent=2), encoding="utf-8")
    rt_path.write_text(json.dumps(protected_runtime_text, ensure_ascii=False, indent=2), encoding="utf-8")
    pa_path.write_text(json.dumps(protected_alignment, ensure_ascii=False, indent=2), encoding="utf-8")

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
                "speechIslands": K,
                "sentenceUnits": U,
                "dpOptimalCost": round(float(dp[U, K]), 3),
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
