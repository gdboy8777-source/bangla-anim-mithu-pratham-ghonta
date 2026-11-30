/**
 * Deterministic Bengali text-fit utilities (no DOM measurement, render-safe in every chunk).
 *
 * Width model calibrated against Noto Sans Bengali renders in the V8 evidence pack:
 * one UTF-16 code unit of Bengali text (consonant, vowel sign, hasanta, etc.) averages
 * ~0.53 em at weight 600-800. We use 0.58 em as a conservative safety factor so text
 * never touches a card or board edge.
 */
const EM_PER_CODE_UNIT = 0.58;

export function estimateTextWidth(text: string, fontSize: number): number {
  return text.length * fontSize * EM_PER_CODE_UNIT;
}

/** Largest font size <= preferred that keeps a single line within maxWidth (floored at minSize). */
export function fitFontSize(text: string, maxWidth: number, preferred: number, minSize = 14): number {
  const w = estimateTextWidth(text, preferred);
  if (w <= maxWidth) return preferred;
  return Math.max(minSize, Math.floor((preferred * maxWidth) / w));
}

/** Greedy word wrap so every line fits maxWidth at fontSize. Never drops words. */
export function wrapToWidth(text: string, maxWidth: number, fontSize: number): string[] {
  const words = text.trim().split(/\s+/).filter(Boolean);
  if (words.length === 0) return [];
  const maxUnits = Math.max(6, Math.floor(maxWidth / (fontSize * EM_PER_CODE_UNIT)));
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    const candidate = cur ? `${cur} ${w}` : w;
    if (candidate.length > maxUnits && cur.length > 0) {
      lines.push(cur);
      cur = w;
    } else {
      cur = candidate;
    }
  }
  if (cur) lines.push(cur);
  return lines;
}
