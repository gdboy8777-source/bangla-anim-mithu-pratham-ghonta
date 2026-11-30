import React from 'react';
import {InsertCardType} from '../types/schema';
import {fitFontSize, wrapToWidth} from '../components/textFit';

export interface InsertOverlayProps {
  insertType: InsertCardType;
  placement?: 'FULL_INSERT' | 'PICTURE_IN_PICTURE_RIGHT' | 'PICTURE_IN_PICTURE_LEFT';
  frame: number;
  /** Hydrated at cloud-render time from protected runtime pack; empty/generic fallback in public git */
  protectedLines?: Record<string, string[]>;
}

const DEFAULT_LABELS: Record<string, string[]> = {
  ESSAY_DREAM: ['[রচনার খাতা]'],
  // Row format: "<label>\t<amount in Bengali digits>" (amount optional)
  LEDGER_4ROWS: ['—\t৬,৫০০', '—\t১,৮০০', '—\t২২০', '—\t১৫০'],
  LEDGER_CLASS7: ['—', '—', '—', '—', '—'],
  FIRST_PAGE_PROMISE: ['[প্রথম পাতার লেখা]'],
};

export const StoryInsertOverlay: React.FC<InsertOverlayProps> = ({
  insertType,
  placement = 'PICTURE_IN_PICTURE_RIGHT',
  frame,
  protectedLines = {},
}) => {
  if (!insertType || insertType === 'NONE') return null;

  const boxX =
    placement === 'FULL_INSERT'
      ? 410
      : placement === 'PICTURE_IN_PICTURE_LEFT'
      ? 120
      : 1120;
  const boxY = placement === 'FULL_INSERT' ? 145 : 96;
  const boxW = placement === 'FULL_INSERT' ? 1100 : 670;
  const boxH = placement === 'FULL_INSERT' ? 760 : 455;
  const pipScale = placement === 'FULL_INSERT' ? 1.0 : 0.82;

  const fontStack = "'Noto Sans Bengali', 'Hind Siliguri', sans-serif";
  const subtleFloat = Math.sin(frame * 0.08) * 1.5;

  const linesFor = (key: string): string[] => protectedLines[key] || DEFAULT_LABELS[key] || [];
  /** Single-line text auto-shrunk so it never crosses the card edge */
  const fit = (text: string, availW: number, preferred: number) => fitFontSize(text, availW, preferred, 15);
  const pageW = boxW - 56;

  return (
    <g transform={`translate(${boxX}, ${boxY + subtleFloat}) scale(${pipScale})`}>
      {/* Drop shadow & framed insert card */}
      <rect x={10} y={14} width={boxW} height={boxH} rx={16} fill="rgba(12,16,22,0.42)" />
      <rect
        x={0}
        y={0}
        width={boxW}
        height={boxH}
        rx={16}
        fill="#2A241E"
        stroke="#C8B48E"
        strokeWidth={3.5}
      />

      {/* =================================================================== */}
      {/* BOOK 1: SCHOOL ATTENDANCE REGISTER (RED LATE / ABSENT / BLACK PRESENT) */}
      {/* =================================================================== */}
      {(insertType === 'ATTENDANCE_RED_LATE' ||
        insertType === 'ATTENDANCE_ABSENT_STREAK' ||
        insertType === 'ATTENDANCE_BLACK_PRESENT') && (
        <g transform="translate(28, 26)">
          <rect x={0} y={0} width={boxW - 56} height={boxH - 52} rx={8} fill="#F6F1E4" stroke="#7A2F28" strokeWidth={4} />
          <rect x={0} y={0} width={boxW - 56} height={58} rx={6} fill="#7A2F28" />
          <text x={28} y={39} fill="#FAF5E8" fontSize={26} fontWeight={700} fontFamily={fontStack}>
            হাজিরা খাতা — ষষ্ঠ শ্রেণি
          </text>
          {[115, 185, 255, 325].map((ry, idx) => (
            <line key={idx} x1={20} y1={ry} x2={boxW - 76} y2={ry} stroke="#BFC8D0" strokeWidth={1.8} />
          ))}
          <line x1={150} y1={60} x2={150} y2={boxH - 56} stroke="#C97A74" strokeWidth={2} />
          <text x={36} y={162} fill="#2C3238" fontSize={25} fontFamily={fontStack}>
            রোল ১৩
          </text>
          <text x={175} y={162} fill="#2C3238" fontSize={26} fontWeight={600} fontFamily={fontStack}>
            উপস্থিত
          </text>

          {/* Highlighted Row for Mithu (Roll 14) */}
          <rect x={14} y={194} width={boxW - 84} height={54} rx={4} fill="rgba(226,198,132,0.24)" />
          <text x={36} y={232} fill="#1E2328" fontSize={26} fontWeight={700} fontFamily={fontStack}>
            মিঠু
          </text>
          {insertType === 'ATTENDANCE_RED_LATE' && (
            <text x={175} y={233} fill="#C42525" fontSize={30} fontWeight={800} fontFamily={fontStack}>
              দেরি (লাল কালি)
            </text>
          )}
          {insertType === 'ATTENDANCE_ABSENT_STREAK' && (
            <text x={175} y={233} fill="#B82828" fontSize={fit('অনুপস্থিত — অনুপস্থিত — অনুপস্থিত', boxW - 56 - 175 - 30, 27)} fontWeight={700} fontFamily={fontStack}>
              অনুপস্থিত — অনুপস্থিত — অনুপস্থিত
            </text>
          )}
          {insertType === 'ATTENDANCE_BLACK_PRESENT' && (
            <text x={175} y={233} fill="#182026" fontSize={fit('উপস্থিত ✓ (কালো কালি)', boxW - 56 - 175 - 30, 30)} fontWeight={800} fontFamily={fontStack}>
              উপস্থিত ✓ (কালো কালি)
            </text>
          )}
        </g>
      )}

      {/* =================================================================== */}
      {/* BLACKBOARD / MENTAL MATH VISUALIZATION (250x5=1250, 2000-1250=750)  */}
      {/* =================================================================== */}
      {insertType === 'BLACKBOARD_MENTAL_MATH' && (
        <g transform="translate(26, 26)">
          <rect x={0} y={0} width={boxW - 52} height={boxH - 52} rx={10} fill="#1E3A30" stroke="#6E4E32" strokeWidth={6} />
          <text x={42} y={88} fill="#EAF2EC" fontSize={30} fontWeight={700} fontFamily={fontStack}>
            মৌখিক হিসাব:
          </text>
          <text x={42} y={168} fill="#FFFFFF" fontSize={34} fontWeight={700} fontFamily={fontStack}>
            ২৫০ টাকা × ৫ = ১,২৫০ টাকা
          </text>
          <text x={42} y={248} fill="#FFE599" fontSize={36} fontWeight={800} fontFamily={fontStack}>
            ২,০০০ − ১,২৫০ = ৭৫০ টাকা
          </text>
        </g>
      )}

      {/* =================================================================== */}
      {/* ANALOG WALL CLOCK INSERTS (4:00 AM, 8:55 AM, 9:00 AM)               */}
      {/* =================================================================== */}
      {(insertType === 'CLOCK_4AM' || insertType === 'CLOCK_855AM' || insertType === 'CLOCK_900AM') && (
        <g transform={`translate(${boxW / 2}, ${boxH / 2})`}>
          <circle cx={0} cy={-16} r={145} fill="#F5EFE0" stroke="#5A402B" strokeWidth={12} />
          {Array.from({length: 12}).map((_, i) => {
            const ang = (i * Math.PI) / 6;
            return (
              <line
                key={i}
                x1={Math.sin(ang) * 118}
                y1={-16 - Math.cos(ang) * 118}
                x2={Math.sin(ang) * 132}
                y2={-16 - Math.cos(ang) * 132}
                stroke="#2E2925"
                strokeWidth={i % 3 === 0 ? 4.5 : 2.2}
              />
            );
          })}
          {/* Hour & Minute hands */}
          {insertType === 'CLOCK_4AM' && (
            <g transform="translate(0, -16)">
              <line x1={0} y1={0} x2={68} y2={40} stroke="#231F1C" strokeWidth={7} strokeLinecap="round" />
              <line x1={0} y1={0} x2={0} y2={-106} stroke="#231F1C" strokeWidth={4.5} strokeLinecap="round" />
              <text x={0} y={192} textAnchor="middle" fill="#FFE2A4" fontSize={30} fontWeight={700} fontFamily={fontStack}>
                ভোর ৪:০০
              </text>
            </g>
          )}
          {insertType === 'CLOCK_855AM' && (
            <g transform="translate(0, -16)">
              <line x1={0} y1={0} x2={-76} y2={4} stroke="#231F1C" strokeWidth={7} strokeLinecap="round" />
              <line x1={0} y1={0} x2={-52} y2={-92} stroke="#231F1C" strokeWidth={4.5} strokeLinecap="round" />
              <text x={0} y={192} textAnchor="middle" fill="#FFE2A4" fontSize={30} fontWeight={700} fontFamily={fontStack}>
                সকাল ৮:৫৫
              </text>
            </g>
          )}
          {insertType === 'CLOCK_900AM' && (
            <g transform="translate(0, -16)">
              <line x1={0} y1={0} x2={-82} y2={0} stroke="#231F1C" strokeWidth={7} strokeLinecap="round" />
              <line x1={0} y1={0} x2={0} y2={-106} stroke="#C42B2B" strokeWidth={4.5} strokeLinecap="round" />
              <text x={0} y={192} textAnchor="middle" fill="#FFE2A4" fontSize={30} fontWeight={700} fontFamily={fontStack}>
                সকাল ৯:০০ — প্রথম ঘণ্টা
              </text>
            </g>
          )}
          <circle cx={0} cy={-16} r={7} fill="#5A402B" />
        </g>
      )}

      {/* =================================================================== */}
      {/* BOOK 2: DOG-EARED TEA-STALL CREDIT NOTEBOOK (বাকির খাতা)             */}
      {/* =================================================================== */}
      {insertType === 'SHOP_CREDIT_LEDGER' && (
        <g transform="translate(32, 26)">
          <rect x={0} y={0} width={boxW - 64} height={boxH - 52} rx={6} fill="#E6D8BD" stroke="#7E5D3B" strokeWidth={4} />
          {/* Tea cup ring stain on kraft page */}
          <circle cx={boxW - 150} cy={95} r={42} fill="none" stroke="#B8874D" strokeWidth={3.5} opacity={0.45} />
          <text x={32} y={58} fill="#4A3520" fontSize={28} fontWeight={700} fontFamily={fontStack}>
            চায়ের দোকানের বাকির খাতা
          </text>
          {['লাল চা (চিনি ছাড়া) — ১ কাপ', 'দুধ চা ও বিস্কুট — ২ কাপ', 'সকালের বাস স্টাফ — ৪ কাপ'].map((row, idx) => (
            <g key={idx}>
              <line x1={28} y1={125 + idx * 78} x2={boxW - 92} y2={125 + idx * 78} stroke="#B8A688" strokeWidth={1.6} />
              <text x={36} y={114 + idx * 78} fill="#2F2419" fontSize={fit(row, boxW - 64 - 72, 25)} fontFamily={fontStack}>
                {row}
              </text>
            </g>
          ))}
        </g>
      )}

      {/* =================================================================== */}
      {/* BOOK 3: STUDENT EXERCISE BOOK (ESSAY / HOMEWORK / EXAM RESULTS)     */}
      {/* =================================================================== */}
      {(insertType === 'ESSAY_NOTEBOOK_DREAM' ||
        insertType === 'SOLVED_HOMEWORK_PAGES' ||
        insertType === 'HALF_YEARLY_REPORT_92' ||
        insertType === 'FINAL_RESULT_96_THIRD') && (
        <g transform="translate(28, 26)">
          <rect x={0} y={0} width={boxW - 56} height={boxH - 52} rx={8} fill="#FAF7EE" stroke="#4D667A" strokeWidth={3.5} />
          {[95, 155, 215, 275, 335].map((ly) => (
            <line key={ly} x1={24} y1={ly} x2={boxW - 80} y2={ly} stroke="#C8D6E2" strokeWidth={1.6} />
          ))}
          <line x1={68} y1={16} x2={68} y2={boxH - 68} stroke="#DF8B8B" strokeWidth={1.8} />

          {insertType === 'ESSAY_NOTEBOOK_DREAM' && (() => {
            const header = 'রচনা: বড় হয়ে আমি কী হতে চাই';
            const bodyFont = placement === 'FULL_INSERT' ? 30 : 25;
            const bodyLines = linesFor('ESSAY_DREAM').flatMap((ln) => wrapToWidth(ln, pageW - 84 - 48, bodyFont));
            return (
              <g fontFamily={fontStack}>
                <text x={84} y={70} fill="#1E3F5A" fontSize={fit(header, pageW - 84 - 48, 28)} fontWeight={800}>
                  {header}
                </text>
                {bodyLines.map((ln, idx) => (
                  <text key={idx} x={84} y={145 + idx * 60} fill="#22282E" fontSize={bodyFont} fontWeight={600}>
                    {ln}
                  </text>
                ))}
              </g>
            );
          })()}

          {insertType === 'SOLVED_HOMEWORK_PAGES' && (
            <g fill="#1F3452" fontFamily={fontStack}>
              <text x={86} y={84} fontSize={fit('বাড়ির কাজ — অনুশীলনী সম্পূর্ণ সমাধান ✓', pageW - 84 - 36, 27)} fontWeight={700}>
                বাড়ির কাজ — অনুশীলনী সম্পূর্ণ সমাধান ✓
              </text>
              <text x={86} y={146} fontSize={fit('১) ঐকিক নিয়মে ক্রয়মূল্য = ১,২৫০ টাকা (সমাধানকৃত)', pageW - 84 - 36, 25)}>
                ১) ঐকিক নিয়মে ক্রয়মূল্য = ১,২৫০ টাকা (সমাধানকৃত)
              </text>
              <text x={86} y={206} fontSize={fit('২) অবশিষ্ট ফেরত = ২,০০০ − ১,২৫০ = ৭৫০ টাকা ✓', pageW - 84 - 36, 25)}>
                ২) অবশিষ্ট ফেরত = ২,০০০ − ১,২৫০ = ৭৫০ টাকা ✓
              </text>
              <text x={86} y={266} fontSize={fit('৩) শতকরা লাভ ও সুদের অংক — সকল ধাপ সঠিক ✓', pageW - 84 - 36, 25)}>
                ৩) শতকরা লাভ ও সুদের অংক — সকল ধাপ সঠিক ✓
              </text>
            </g>
          )}

          {insertType === 'HALF_YEARLY_REPORT_92' && (
            <g fontFamily={fontStack}>
              <text x={84} y={82} fill="#1E2B38" fontSize={fit('অর্ধবার্ষিক পরীক্ষার ফলাফল (ষষ্ঠ শ্রেণি)', pageW - 84 - 36, 27)} fontWeight={700}>
                অর্ধবার্ষিক পরীক্ষার ফলাফল (ষষ্ঠ শ্রেণি)
              </text>
              <text x={84} y={146} fill="#1B5E3A" fontSize={fit('গণিত: ৯২ (দ্বিতীয় সর্বোচ্চ নম্বর)', pageW - 84 - 36, 30)} fontWeight={800}>
                গণিত: ৯২ (দ্বিতীয় সর্বোচ্চ নম্বর)
              </text>
              <text x={84} y={206} fill="#B82929" fontSize={fit('বাংলা: ২টি পরীক্ষা অনুপস্থিত', pageW - 84 - 36, 25)} fontWeight={700}>
                বাংলা: ২টি পরীক্ষা অনুপস্থিত
              </text>
              <text x={84} y={266} fill="#B82929" fontSize={fit('বিজ্ঞান: ১টি পরীক্ষা অনুপস্থিত', pageW - 84 - 36, 25)} fontWeight={700}>
                বিজ্ঞান: ১টি পরীক্ষা অনুপস্থিত
              </text>
            </g>
          )}

          {insertType === 'FINAL_RESULT_96_THIRD' && (
            <g fontFamily={fontStack}>
              <text x={84} y={82} fill="#1E2B38" fontSize={fit('বার্ষিক পরীক্ষার চূড়ান্ত ফলাফল', pageW - 84 - 36, 27)} fontWeight={700}>
                বার্ষিক পরীক্ষার চূড়ান্ত ফলাফল
              </text>
              <text x={84} y={146} fill="#18633B" fontSize={fit('গণিত: ৯৬', pageW - 84 - 36, 32)} fontWeight={800}>
                গণিত: ৯৬
              </text>
              <text x={84} y={206} fill="#1E4D7B" fontSize={fit('সম্মিলিত মেধাস্থান: তৃতীয় (৩য়)', pageW - 84 - 36, 29)} fontWeight={800}>
                সম্মিলিত মেধাস্থান: তৃতীয় (৩য়)
              </text>
              <text x={84} y={266} fill="#253038" fontSize={fit('উপস্থিতি: সকল পরীক্ষায় অংশগ্রহণ ✓', pageW - 84 - 36, 25)} fontWeight={600}>
                উপস্থিতি: সকল পরীক্ষায় অংশগ্রহণ ✓
              </text>
            </g>
          )}
        </g>
      )}

      {/* =================================================================== */}
      {/* BOOK 4: SMALL PERSONAL EXPENSE LEDGER (4 ROWS / CLASS 7 / PROMISE)  */}
      {/* =================================================================== */}
      {(insertType === 'PERSONAL_EXPENSE_LEDGER_4ROWS' ||
        insertType === 'CLASS7_UPDATED_LEDGER_HEADINGS' ||
        insertType === 'LEDGER_FIRST_PAGE_PROMISE') && (
        <g transform="translate(34, 26)">
          <rect x={0} y={0} width={boxW - 68} height={boxH - 52} rx={8} fill="#EFE4CC" stroke="#6B4428" strokeWidth={5} />
          <rect x={0} y={0} width={22} height={boxH - 52} fill="#6B4428" />

          {insertType === 'PERSONAL_EXPENSE_LEDGER_4ROWS' && (() => {
            const ledW = boxW - 68;
            const amountRightX = ledW - 70;
            const labelMaxW = amountRightX - 48 - 190;
            const rows = linesFor('LEDGER_4ROWS').map((r) => {
              const [label, amount] = r.split('\t');
              return {label: (label || '').trim(), amount: (amount || '').trim()};
            });
            const allFour = rows.length >= 4;
            return (
              <g fontFamily={fontStack}>
                <text x={52} y={66} fill="#5A3A22" fontSize={28} fontWeight={800}>
                  হিসাব
                </text>
                <line x1={40} y1={84} x2={ledW - 40} y2={84} stroke="#8E6B4A" strokeWidth={2.4} />
                <line x1={amountRightX - 175} y1={92} x2={amountRightX - 175} y2={boxH - 80} stroke="#C99B8E" strokeWidth={1.6} />
                {rows.map((row, idx) => {
                  const baseY = 150 + idx * 82;
                  return (
                    <g key={idx}>
                      <line x1={40} y1={baseY + 20} x2={ledW - 40} y2={baseY + 20} stroke="#C2B193" strokeWidth={1.6} />
                      <text x={52} y={baseY} fill="#2C2117" fontSize={fit(row.label, labelMaxW, 32)} fontWeight={700}>
                        {row.label}
                      </text>
                      {row.amount && (
                        <text x={amountRightX} y={baseY} textAnchor="end" fill="#2C2117" fontSize={34} fontWeight={800}>
                          ৳ {row.amount}
                        </text>
                      )}
                    </g>
                  );
                })}
                {allFour && (
                  /* the small pencil mark beside the last line: wanting to save, not yet able */
                  <path
                    d={`M ${amountRightX + 18} ${150 + 3 * 82 - 18} l 14 10 l -6 4`}
                    stroke="#6F5A49"
                    strokeWidth={3}
                    fill="none"
                    strokeLinecap="round"
                  />
                )}
              </g>
            );
          })()}

          {insertType === 'CLASS7_UPDATED_LEDGER_HEADINGS' && (() => {
            const ledW = boxW - 68;
            const headings = linesFor('LEDGER_CLASS7');
            return (
              <g fontFamily={fontStack}>
                <text x={52} y={66} fill="#5A3A22" fontSize={28} fontWeight={800}>
                  হিসাব
                </text>
                <line x1={40} y1={84} x2={ledW - 40} y2={84} stroke="#8E6B4A" strokeWidth={2.4} />
                <line x1={ledW - 245} y1={92} x2={ledW - 245} y2={boxH - 80} stroke="#C99B8E" strokeWidth={1.6} />
                {headings.map((hd, idx) => {
                  const baseY = 145 + idx * 74;
                  return (
                    <g key={idx}>
                      <line x1={40} y1={baseY + 18} x2={ledW - 40} y2={baseY + 18} stroke="#C2B193" strokeWidth={1.5} />
                      <text x={52} y={baseY} fill="#2C2117" fontSize={fit(`${idx + 1}. ${hd}`, ledW - 245 - 70, 31)} fontWeight={700}>
                        {`${idx + 1}. ${hd}`}
                      </text>
                    </g>
                  );
                })}
              </g>
            );
          })()}

          {insertType === 'LEDGER_FIRST_PAGE_PROMISE' && (
            <g fontFamily={fontStack}>
              {linesFor('FIRST_PAGE_PROMISE').flatMap((ln) => wrapToWidth(ln, boxW - 68 - 120, 40)).map((ln, idx) => (
                <text
                  key={idx}
                  x={(boxW - 68) / 2 + 8}
                  y={(boxH - 52) / 2 - 10 + idx * 62}
                  textAnchor="middle"
                  fill="#4A2C18"
                  fontSize={40}
                  fontWeight={800}
                >
                  {ln}
                </text>
              ))}
            </g>
          )}
        </g>
      )}

      {/* =================================================================== */}
      {/* CONTINUITY PROP CLOSE-UPS (SHOES, BLISTER/SCAR, GLASSES, SANDALS)   */}
      {/* =================================================================== */}
      {insertType === 'LACED_SCHOOL_SHOES_CLOSEUP' && (
        <g transform={`translate(${boxW / 2}, ${boxH / 2 + 30})`}>
          <rect x={-260} y={35} width={520} height={85} rx={8} fill="#B8A78B" />
          {[-95, 75].map((sx, idx) => (
            <g key={idx} transform={`translate(${sx}, 20)`}>
              <path d="M -58 -24 L 62 -20 Q 92 -12 94 22 L -64 22 Z" fill="#23201E" stroke="#110F0E" strokeWidth={3} />
              {/* Crisp tied shoelace bow */}
              <path d="M 4 -22 L 24 -8 M 16 -21 L 36 -7 M 12 -22 Q 2 -38 -8 -26 M 14 -22 Q 28 -38 34 -24" stroke="#E8E4DA" strokeWidth={3} fill="none" strokeLinecap="round" />
            </g>
          ))}
        </g>
      )}

      {(insertType === 'BLISTER_FRESH_CLOSEUP' || insertType === 'BLISTER_SCAR_CLOSEUP') && (
        <g transform={`translate(${boxW / 2}, ${boxH / 2 + 10}) scale(1.75)`}>
          {/* Anatomical close-up of Mithu's right palm & index/middle fingers */}
          <path
            d="M -75 120 L -65 10 Q -62 -85 -38 -85 Q -18 -85 -18 -10 L -15 -98 Q 6 -102 10 -10 L 14 -82 Q 34 -82 34 -4 L 38 -58 Q 56 -55 54 15 L 48 120 Z"
            fill="#BD845B"
            stroke="#8E5D3B"
            strokeWidth={3.5}
          />
          {insertType === 'BLISTER_FRESH_CLOSEUP' ? (
            <g>
              <ellipse cx={-28} cy={-48} rx={10} ry={13} fill="#DF6B53" stroke="#A83E2B" strokeWidth={2} />
              <ellipse cx={-3} cy={-54} rx={9} ry={11} fill="#E68870" stroke="#A83E2B" strokeWidth={1.8} />
              <ellipse cx={-31} cy={-53} rx={3} ry={4} fill="#FBE3D8" opacity={0.85} />
              <ellipse cx={-6} cy={-58} rx={2.6} ry={3.4} fill="#FBE3D8" opacity={0.85} />
            </g>
          ) : (
            <g>
              {/* Healed burn: pale, glossy scar tissue patches with darker rims (no open wound) */}
              <ellipse cx={-28} cy={-48} rx={10} ry={13} fill="#E2B595" stroke="#7E4F33" strokeWidth={1.8} />
              <ellipse cx={-3} cy={-54} rx={9} ry={11} fill="#E6BD9F" stroke="#7E4F33" strokeWidth={1.6} />
              <path d="M -33 -50 Q -28 -54 -23 -49" stroke="#F4D8C2" strokeWidth={2} fill="none" strokeLinecap="round" />
              <path d="M -7 -56 Q -3 -59 1 -55" stroke="#F4D8C2" strokeWidth={1.8} fill="none" strokeLinecap="round" />
            </g>
          )}
        </g>
      )}

      {insertType === 'HEADMASTER_GLASSES_ON_TABLE' && (
        <g transform={`translate(${boxW / 2}, ${boxH / 2 + 10})`}>
          <rect x={-270} y={-110} width={540} height={220} rx={10} fill="#5B3D28" />
          <rect x={-115} y={-22} width={98} height={54} rx={8} fill="rgba(220,238,248,0.28)" stroke="#D4C29A" strokeWidth={4.5} />
          <rect x={17} y={-22} width={98} height={54} rx={8} fill="rgba(220,238,248,0.28)" stroke="#D4C29A" strokeWidth={4.5} />
          <line x1={-17} y1={2} x2={17} y2={2} stroke="#D4C29A" strokeWidth={4.5} />
          <path d="M -115 -14 L -155 -58 M 115 -14 L 155 -58" stroke="#B8A379" strokeWidth={4} strokeLinecap="round" />
        </g>
      )}

      {insertType === 'REHANA_NEW_SANDALS_CLOSEUP' && (
        <g transform={`translate(${boxW / 2}, ${boxH / 2 + 25})`}>
          <rect x={-260} y={30} width={520} height={85} rx={8} fill="#C2B197" />
          {[-105, 65].map((sx, idx) => (
            <g key={idx} transform={`translate(${sx}, 22)`}>
              <rect x={-52} y={0} width={128} height={16} rx={7} fill="#7B4B2A" stroke="#4D2D17" strokeWidth={2.5} />
              <path d="M -18 0 Q 18 -34 52 0" fill="none" stroke="#965D36" strokeWidth={9} strokeLinecap="round" />
            </g>
          ))}
        </g>
      )}
    </g>
  );
};
