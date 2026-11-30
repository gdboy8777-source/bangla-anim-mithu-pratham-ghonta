import React from 'react';
import {clamp} from '../config/constants';

export interface DialogueBubbleProps {
  speakerId: string;
  speakerLabelBn: string;
  text: string;
  anchorX: number;
  anchorY: number;
  opacity: number;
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

function wrapBengaliLines(text: string, maxCharsPerLine = 34): string[] {
  const words = text.trim().split(/\s+/).filter(Boolean);
  if (words.length === 0) return [];
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    const candidate = cur ? `${cur} ${w}` : w;
    if (candidate.length > maxCharsPerLine && cur.length > 0) {
      lines.push(cur);
      cur = w;
    } else {
      cur = candidate;
    }
  }
  if (cur) lines.push(cur);
  return lines.slice(0, 3);
}

export const DialogueBubbleOverlay: React.FC<DialogueBubbleProps> = ({
  speakerId,
  speakerLabelBn,
  text,
  anchorX,
  anchorY,
  opacity,
}) => {
  const trimmed = text.trim();
  if (!trimmed || opacity <= 0.01) return null;

  const lines = wrapBengaliLines(trimmed, 34);
  const maxLen = Math.max(...lines.map((l) => l.length), 10);
  const boxW = clamp(maxLen * 19.5 + 84, 320, 780);
  const lineHeightPx = 44;
  const boxH = 52 + lines.length * lineHeightPx;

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

      {/* Bengali dialogue lines with generous matra/ascender/descender clearance */}
      {lines.map((ln, idx) => (
        <text
          key={idx}
          x={boxX + 34}
          y={boxY + 50 + idx * lineHeightPx}
          fill="#1B1F23"
          fontSize={29}
          fontWeight={600}
          fontFamily={fontStack}
        >
          {ln}
        </text>
      ))}
    </g>
  );
};
