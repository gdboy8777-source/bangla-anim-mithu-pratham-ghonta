import React from 'react';
import {clamp} from '../config/constants';
import {estimateTextWidth, wrapToWidth} from './textFit';

export interface DialogueBubbleProps {
  speakerId: string;
  speakerLabelBn: string;
  text: string;
  anchorX: number;
  anchorY: number;
  opacity: number;
  /** 0..1 progress through the active dialogue span (drives page turns for long lines) */
  progress?: number;
}

const SPEAKER_BADGE_BN: Record<string, string> = {
  mithu: 'মিঠু',
  rehana: 'রেহানা খালা',
  teacher: 'স্যার',
  head_teacher: 'হেডস্যার',
  second_teacher: 'শিক্ষক',
  hashem: 'হাসেম চাচা',
  customer: 'ক্রেতা',
  narrator_mother: 'আম্মা',
};

const MAX_LINES_PER_PAGE = 3;
const BUBBLE_FONT_PX = 29;
const BUBBLE_TEXT_MAX_W = 640;

/**
 * Split dialogue into pages of <= 3 wrapped lines (never truncates). Each page is shown for a
 * share of the spoken span proportional to its character count, so captions track the voice.
 */
function paginateDialogue(text: string): {lines: string[]; weight: number}[] {
  const all = wrapToWidth(text, BUBBLE_TEXT_MAX_W, BUBBLE_FONT_PX);
  const pages: {lines: string[]; weight: number}[] = [];
  for (let i = 0; i < all.length; i += MAX_LINES_PER_PAGE) {
    const lines = all.slice(i, i + MAX_LINES_PER_PAGE);
    pages.push({lines, weight: lines.join(' ').length});
  }
  return pages;
}

export const DialogueBubbleOverlay: React.FC<DialogueBubbleProps> = ({
  speakerId,
  speakerLabelBn,
  text,
  anchorX,
  anchorY,
  opacity,
  progress = 0,
}) => {
  const trimmed = text.trim();
  if (!trimmed || opacity <= 0.01) return null;

  const pages = paginateDialogue(trimmed);
  if (pages.length === 0) return null;
  const totalWeight = pages.reduce((a, pg) => a + pg.weight, 0) || 1;
  let pageIdx = 0;
  let acc = 0;
  for (let i = 0; i < pages.length; i++) {
    acc += pages[i].weight / totalWeight;
    pageIdx = i;
    if (clamp(progress, 0, 0.9999) < acc) break;
  }
  const lines = pages[pageIdx].lines;
  // Stable bubble size across all pages of one utterance (no jitter on page turn)
  const maxLineW = Math.max(
    ...pages.flatMap((pg) => pg.lines.map((l) => estimateTextWidth(l, BUBBLE_FONT_PX))),
    160
  );
  const maxPageLines = Math.max(...pages.map((pg) => pg.lines.length));
  const boxW = clamp(maxLineW + 76, 320, 780);
  const lineHeightPx = 44;
  const boxH = 52 + maxPageLines * lineHeightPx;

  // Safe-area clamping inside 1920x1080 [108..1812] x [68..960] (Playbook 67 & 78)
  const boxX = clamp(anchorX - boxW * 0.5, 108, 1812 - boxW);
  // Place cleanly above speaker head without occluding face; if head is near top, place in lower safe third
  const preferAboveY = anchorY - boxH - 42;
  const boxY = preferAboveY >= 68 ? preferAboveY : clamp(anchorY + 185, 68, 972 - boxH);
  const isAbove = boxY < anchorY;

  const tailTipX = clamp(anchorX, boxX + 42, boxX + boxW - 42);
  const tailBaseX = clamp(tailTipX, boxX + 54, boxX + boxW - 54);
  const tailTipY = isAbove ? Math.min(anchorY - 12, boxY + boxH + 28) : Math.max(anchorY + 150, boxY - 28);

  const badge = speakerLabelBn || SPEAKER_BADGE_BN[speakerId] || '';
  const fontStack = "'Noto Sans Bengali', 'Hind Siliguri', sans-serif";

  return (
    <g opacity={opacity}>
      {/* Subtle drop shadow */}
      <rect
        x={boxX + 4}
        y={boxY + 6}
        width={boxW}
        height={boxH}
        rx={18}
        fill="rgba(14, 18, 24, 0.28)"
      />
      {/* Directional speech tail */}
      <polygon
        points={
          isAbove
            ? `${tailBaseX - 14},${boxY + boxH - 2} ${tailBaseX + 14},${boxY + boxH - 2} ${tailTipX},${tailTipY}`
            : `${tailBaseX - 14},${boxY + 2} ${tailBaseX + 14},${boxY + 2} ${tailTipX},${tailTipY}`
        }
        fill="#FDFBF4"
        stroke="#3A3128"
        strokeWidth={2.5}
        strokeLinejoin="round"
      />
      {/* Main speech card */}
      <rect
        x={boxX}
        y={boxY}
        width={boxW}
        height={boxH}
        rx={18}
        fill="#FDFBF4"
        stroke="#3A3128"
        strokeWidth={2.6}
      />
      {/* Cover seam over tail base */}
      <line
        x1={tailBaseX - 13}
        y1={isAbove ? boxY + boxH : boxY}
        x2={tailBaseX + 13}
        y2={isAbove ? boxY + boxH : boxY}
        stroke="#FDFBF4"
        strokeWidth={3.4}
      />

      {/* Speaker pill badge */}
      {badge && (
        <g transform={`translate(${boxX + 22}, ${boxY - 15})`}>
          <rect x={0} y={0} width={badge.length * 14 + 34} height={28} rx={14} fill="#2A4D3E" />
          <text
            x={(badge.length * 14 + 34) / 2}
            y={20}
            textAnchor="middle"
            fill="#FAF6EC"
            fontSize={17}
            fontWeight={700}
            fontFamily={fontStack}
          >
            {badge}
          </text>
        </g>
      )}

      {/* Page-turn dots for multi-page utterances */}
      {pages.length > 1 && (
        <g>
          {pages.map((_, i) => (
            <circle
              key={i}
              cx={boxX + boxW - 30 - (pages.length - 1 - i) * 16}
              cy={boxY + boxH - 16}
              r={4.5}
              fill={i === pageIdx ? '#2A4D3E' : '#CFC6B4'}
            />
          ))}
        </g>
      )}

      {/* Bengali dialogue lines with generous matra/ascender/descender clearance */}
      {lines.map((ln, idx) => (
        <text
          key={idx}
          x={boxX + 34}
          y={boxY + 50 + idx * lineHeightPx}
          fill="#1B1F23"
          fontSize={BUBBLE_FONT_PX}
          fontWeight={600}
          fontFamily={fontStack}
        >
          {ln}
        </text>
      ))}
    </g>
  );
};
