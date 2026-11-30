import React from 'react';
import {LocationId} from '../types/schema';
import {LightingMood, MOOD_PALETTES, smoothWave, svgId} from '../config/constants';

export interface LocationStageProps {
  scopeId: string;
  locationId: LocationId;
  mood: LightingMood;
  frame: number;
  parallaxX: number;
  parallaxY: number;
  bellRinging?: boolean;
  teaSteamIntensity?: number;
  busPresent?: boolean;
  rickshawPresent?: boolean;
  headmasterGlassesOnDesk?: boolean;
  blackboardMode?: 'NONE' | 'DATE_AND_ROLL' | 'MENTAL_MATH_250X5' | 'ESSAY_PROMPT' | 'ALGEBRA_CLASS7';
}

export const LocationStage: React.FC<LocationStageProps> = ({
  scopeId,
  locationId,
  mood,
  frame,
  parallaxX,
  parallaxY,
  bellRinging = false,
  teaSteamIntensity = 0.7,
  busPresent = true,
  rickshawPresent = true,
  headmasterGlassesOnDesk = false,
  blackboardMode = 'DATE_AND_ROLL',
}) => {
  const pal = MOOD_PALETTES[mood];
  const skyGradId = svgId(scopeId, 'sky_grad');
  const keyGlowId = svgId(scopeId, 'key_glow');
  const breeze = smoothWave(frame, 0.05, 11);

  return (
    <g>
      <defs>
        <linearGradient id={skyGradId} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={pal.skyTop} />
          <stop offset="100%" stopColor={pal.skyBottom} />
        </linearGradient>
        <radialGradient id={keyGlowId} cx="50%" cy="45%" r="60%">
          <stop offset="0%" stopColor={pal.keyLightColor} stopOpacity={pal.keyLightOpacity} />
          <stop offset="100%" stopColor={pal.keyLightColor} stopOpacity={0} />
        </radialGradient>
      </defs>

      {/* Overscan sky/backdrop (-160..2080, -100..1180) so camera pans never expose edges */}
      <rect x={-180} y={-120} width={2280} height={1320} fill={`url(#${skyGradId})`} />

      {/* =================================================================== */}
      {/* 1. LOC_SCHOOL_EXT — Bangladeshi Mofussil School Gate & Bell Veranda */}
      {/* =================================================================== */}
      {locationId === 'LOC_SCHOOL_EXT' && (
        <g>
          {/* Far Plane (0.2x parallax): Distant trees, mofussil rooftops & morning birds */}
          <g transform={`translate(${parallaxX * 0.2}, ${parallaxY * 0.15})`}>
            <path
              d="M -160 660 Q 140 530 420 640 Q 740 510 1080 630 Q 1420 500 1760 620 L 2080 650 L 2080 780 L -160 780 Z"
              fill={mood === 'DAWN_4AM' ? '#223142' : '#587A62'}
              opacity={0.72}
            />
            {[0, 1, 2].map((bIdx) => {
              const bx = ((frame * 1.4 + bIdx * 340) % 2100) - 100;
              const by = 180 + bIdx * 36 + Math.sin(frame * 0.22 + bIdx) * 8;
              const wing = Math.sin(frame * 0.55 + bIdx * 2) * 6;
              return (
                <path
                  key={bIdx}
                  d={`M ${bx - 9} ${by + wing} Q ${bx - 3} ${by - 4} ${bx} ${by} Q ${bx + 3} ${by - 4} ${bx + 9} ${by + wing}`}
                  stroke="#394A56"
                  strokeWidth={1.8}
                  fill="none"
                  opacity={0.65}
                />
              );
            })}
          </g>

          {/* Mid Plane (0.6x parallax): School building veranda, flagstaff & mango/krishnachura foliage */}
          <g transform={`translate(${parallaxX * 0.55}, ${parallaxY * 0.45})`}>
            {/* Main L-shaped school building */}
            <rect x={260} y={240} width={1360} height={470} fill={pal.wallMain} stroke={pal.wallTrim} strokeWidth={3} />
            <rect x={245} y={222} width={1390} height={24} rx={4} fill="#8D493A" />
            {/* Veranda arches & pillars */}
            {[360, 580, 800, 1020, 1240, 1460].map((px, idx) => (
              <g key={idx}>
                <rect x={px} y={330} width={140} height={220} rx={4} fill="#2A3832" opacity={0.82} />
                <rect x={px - 22} y={300} width={22} height={410} fill="#DFD5C0" stroke="#B5A88F" strokeWidth={1.5} />
              </g>
            ))}
            {/* Hanging Brass School Bell (ঘণ্টা) on Veranda Pillar */}
            <g
              transform={`translate(690, 315) rotate(${
                bellRinging ? Math.sin(frame * 0.85) * 18 : breeze * 1.2
              })`}
            >
              <line x1={0} y1={0} x2={0} y2={38} stroke="#4A3F35" strokeWidth={3} />
              <path d="M -22 72 Q -18 38 0 38 Q 18 38 22 72 Z" fill="#C99A3B" stroke="#7D5C1B" strokeWidth={2} />
              <circle cx={0} cy={75} r={5.5} fill="#6E4F16" />
              {bellRinging && (
                <g opacity={0.75}>
                  <path d="M -34 52 Q -44 62 -34 72" stroke="#FFE394" strokeWidth={2.5} fill="none" />
                  <path d="M 34 52 Q 44 62 34 72" stroke="#FFE394" strokeWidth={2.5} fill="none" />
                </g>
              )}
            </g>

            {/* Lush swaying tree canopy on left courtyard */}
            <g transform={`translate(180, 260) rotate(${breeze * 1.4})`}>
              <rect x={-18} y={120} width={36} height={330} fill="#5B422E" />
              <ellipse cx={0} cy={60} rx={170} ry={115} fill="#3E6B48" />
              <ellipse cx={70} cy={85} rx={125} ry={88} fill="#4D7E56" />
              <ellipse cx={-65} cy={90} rx={120} ry={82} fill="#335B3C" />
            </g>
          </g>

          {/* Main Stage Plane (1.0x): Courtyard earth, boundary wall & wrought-iron Bangla school gate */}
          <g transform={`translate(${parallaxX}, ${parallaxY})`}>
            <rect x={-180} y={705} width={2280} height={495} fill={pal.groundMain} />
            <ellipse cx={960} cy={850} rx={760} ry={95} fill={pal.groundShadow} opacity={0.18} />

            {/* Left & Right Boundary Wall + Monsoon Moss */}
            <rect x={-160} y={470} width={470} height={250} fill="#D9CEB8" stroke="#9B8E76" strokeWidth={2.5} />
            <rect x={-160} y={692} width={470} height={28} fill="#5E6E4E" opacity={0.48} />
            <rect x={1480} y={470} width={580} height={250} fill="#D9CEB8" stroke="#9B8E76" strokeWidth={2.5} />
            <rect x={1480} y={692} width={580} height={28} fill="#5E6E4E" opacity={0.48} />

            {/* Gate Pillars & Overhead Curved Bangla Signboard */}
            <rect x={290} y={420} width={52} height={305} fill="#CFC2A9" stroke="#8C7E65" strokeWidth={2.5} />
            <rect x={1440} y={420} width={52} height={305} fill="#CFC2A9" stroke="#8C7E65" strokeWidth={2.5} />
            <path
              d="M 290 420 Q 890 315 1492 420 L 1492 472 Q 890 368 290 472 Z"
              fill="#1E4D3B"
              stroke="#D8CFB8"
              strokeWidth={4}
            />
            <text
              x={891}
              y={412}
              textAnchor="middle"
              fill="#F7F2E4"
              fontSize={30}
              fontWeight={700}
              fontFamily="'Noto Sans Bengali', 'Hind Siliguri', sans-serif"
            >
              আদর্শ উচ্চ বিদ্যালয়
            </text>

            {/* Open Wrought-Iron Gate Leaves */}
            <g opacity={0.9}>
              <rect x={342} y={495} width={155} height={222} fill="none" stroke="#2D3339" strokeWidth={4} />
              {[372, 402, 432, 462].map((gx) => (
                <line key={gx} x1={gx} y1={495} x2={gx} y2={717} stroke="#2D3339" strokeWidth={2.6} />
              ))}
              <rect x={1285} y={495} width={155} height={222} fill="none" stroke="#2D3339" strokeWidth={4} />
              {[1315, 1345, 1375, 1405].map((gx) => (
                <line key={gx} x1={gx} y1={495} x2={gx} y2={717} stroke="#2D3339" strokeWidth={2.6} />
              ))}
            </g>
          </g>
        </g>
      )}

      {/* =================================================================== */}
      {/* 2. LOC_CLASSROOM — Blackboard, Teacher Dais, Wooden Benches & Sun   */}
      {/* =================================================================== */}
      {locationId === 'LOC_CLASSROOM' && (
        <g transform={`translate(${parallaxX}, ${parallaxY})`}>
          {/* Back & Left Walls */}
          <rect x={-180} y={-100} width={2280} height={780} fill={pal.wallMain} />
          <rect x={-180} y={560} width={2280} height={130} fill="#C6BA9F" />
          {/* Classroom Floor */}
          <rect x={-180} y={685} width={2280} height={510} fill="#9A8C76" />

          {/* Left Barred Classroom Windows + Angled Morning Sunbeams */}
          {[110, 360].map((wx, idx) => (
            <g key={idx}>
              <rect x={wx} y={190} width={150} height={280} rx={4} fill="#CFE4F2" stroke="#6E5239" strokeWidth={6} />
              {[225, 260, 295, 330, 365, 400, 435].map((wy) => (
                <line key={wy} x1={wx} y1={wy} x2={wx + 150} y2={wy} stroke="#464E54" strokeWidth={2.2} />
              ))}
              <polygon
                points={`${wx},190 ${wx + 150},190 ${wx + 470},760 ${wx + 220},760`}
                fill="#FFF6D6"
                opacity={0.14}
              />
            </g>
          ))}

          {/* Right Classroom Doorway (where Mithu & later Suman hesitate!) */}
          <rect x={1560} y={205} width={195} height={480} fill="#364A3E" stroke="#5E432C" strokeWidth={8} />
          <rect x={1572} y={215} width={171} height={470} fill="#CFE0D6" opacity={0.55} />

          {/* Center Slate Blackboard with Authentic Bengali Chalk Writing */}
          <rect x={630} y={155} width={760} height={335} rx={6} fill="#1E382F" stroke="#6B4D33" strokeWidth={11} />
          <rect x={642} y={482} width={736} height={12} fill="#573D27" />
          {/* Pieces of white chalk on ledge */}
          <rect x={760} y={477} width={24} height={5} rx={2} fill="#F5F5F0" />
          <rect x={800} y={477} width={18} height={5} rx={2} fill="#F5F5F0" />

          <g fill="#EAEFE9" opacity={0.9} fontFamily="'Noto Sans Bengali', 'Hind Siliguri', sans-serif">
            <text x={675} y={205} fontSize={22} fontWeight={600}>
              শ্রেণি: {blackboardMode === 'ALGEBRA_CLASS7' ? 'সপ্তম' : 'ষষ্ঠ'} | বিষয়: গণিত
            </text>
            {blackboardMode === 'MENTAL_MATH_250X5' && (
              <g>
                <text x={720} y={278} fontSize={32} fontWeight={700}>
                  ১টি জিনিসের দাম = ২৫০ টাকা
                </text>
                <text x={720} y={336} fontSize={32} fontWeight={700}>
                  ৫টির দাম = ২৫০ × ৫ = ১,২৫০ টাকা
                </text>
                <text x={720} y={396} fontSize={34} fontWeight={700} fill="#FFE9A6">
                  ফেরত = ২,০০০ − ১,২৫০ = ৭৫০ টাকা
                </text>
              </g>
            )}
            {blackboardMode === 'ESSAY_PROMPT' && (
              <g>
                <text x={740} y={300} fontSize={34} fontWeight={700}>
                  রচনা লেখো:
                </text>
                <text x={710} y={362} fontSize={36} fontWeight={700} fill="#FFE9A6">
                  “বড় হয়ে আমি কী হতে চাই”
                </text>
              </g>
            )}
            {blackboardMode === 'DATE_AND_ROLL' && (
              <g>
                <text x={735} y={292} fontSize={31}>
                  অনুশীলনী ৩.২ — ঐকিক নিয়ম ও শতকরা হিসাব
                </text>
                <text x={690} y={356} fontSize={28} opacity={0.82}>
                  প্রথম ঘণ্টা: সকাল ৯:০০ ঘটিকা
                </text>
              </g>
            )}
            {blackboardMode === 'ALGEBRA_CLASS7' && (
              <g>
                <text x={690} y={272} fontSize={28} fontWeight={600}>
                  বীজগণিতীয় সূত্র:
                </text>
                <text x={720} y={332} fontSize={36} fontWeight={700} fill="#FFE9A6">
                  (ক + খ)² = ক² + ২কখ + খ²
                </text>
                <text x={690} y={398} fontSize={27} opacity={0.85}>
                  উপস্থিতি ও বাড়ির কাজ যাচাই
                </text>
              </g>
            )}
          </g>

          {/* Teacher's Wooden Desk + Attendance Register on Left-Center */}
          <g transform="translate(520, 650)">
            <rect x={-130} y={0} width={260} height={18} rx={3} fill="#6E4B30" stroke="#4A311E" strokeWidth={2} />
            <rect x={-115} y={18} width={18} height={115} fill="#5A3C25" />
            <rect x={97} y={18} width={18} height={115} fill="#5A3C25" />
            <rect x={-95} y={22} width={190} height={46} fill="#63432A" />
            {/* Open Attendance Register (Book 1) on Teacher's Desk */}
            <path d="M -45 -10 L 5 -6 L 55 -10 L 62 2 L -52 2 Z" fill="#F2ECE0" stroke="#7A312A" strokeWidth={2} />
          </g>

          {/* Student Wooden Bench-Desks (Foreground & Midground Rows) */}
          {[
            {bx: 1080, by: 735, sc: 0.92},
            {bx: 960, by: 845, sc: 1.04},
          ].map((row, rIdx) => (
            <g key={rIdx} transform={`translate(${row.bx}, ${row.by}) scale(${row.sc})`}>
              {/* Bench seat */}
              <rect x={-320} y={-36} width={640} height={14} rx={3} fill="#7B5638" stroke="#4E3520" strokeWidth={2} />
              <rect x={-295} y={-22} width={14} height={68} fill="#5E4028" />
              <rect x={281} y={-22} width={14} height={68} fill="#5E4028" />
              {/* Writing desk plank in front */}
              <rect x={-330} y={-78} width={660} height={16} rx={3} fill="#875F3E" stroke="#533923" strokeWidth={2} />
              <rect x={-305} y={-62} width={15} height={108} fill="#63442B" />
              <rect x={290} y={-62} width={15} height={108} fill="#63442B" />
            </g>
          ))}
        </g>
      )}

      {/* =================================================================== */}
      {/* 3. LOC_TEA_STALL — Corrugated Tin Roof, 1 Jar & EXACT 3 KETTLES!    */}
      {/* =================================================================== */}
      {locationId === 'LOC_TEA_STALL' && (
        <g>
          {/* Far Background Bazaar Silhouette */}
          <g transform={`translate(${parallaxX * 0.25}, ${parallaxY * 0.2})`}>
            <rect x={-160} y={440} width={2240} height={310} fill={mood === 'DAWN_4AM' ? '#1E293B' : '#9AA4A8'} opacity={0.55} />
          </g>

          {/* Main Tea Stall Structure */}
          <g transform={`translate(${parallaxX}, ${parallaxY})`}>
            {/* Packed Earth Ground */}
            <rect x={-180} y={720} width={2280} height={480} fill={pal.groundMain} />

            {/* Bamboo & Timber Stall Frame + Back Weathered Planks */}
            <rect x={310} y={270} width={1280} height={465} fill="#5B493A" stroke="#3D3025" strokeWidth={3} />
            {[390, 510, 630, 750, 870, 990, 1110, 1230, 1350, 1470].map((px) => (
              <line key={px} x1={px} y1={275} x2={px} y2={730} stroke="#443529" strokeWidth={2.5} />
            ))}

            {/* Small Resting Corner Curtain on Right Inside Stall (where Mou rests in Shot 45 & homework shelf sits) */}
            <rect x={1285} y={320} width={275} height={390} fill="#3F342C" />
            <path d="M 1285 320 Q 1345 450 1315 705 L 1285 705 Z" fill="#7D584B" opacity={0.85} />
            {/* Wooden Homework & Ledger Shelf */}
            <rect x={1330} y={415} width={190} height={12} fill="#7B583B" />
            {/* Shop Credit Ledger (Book 2) on Stall Shelf */}
            <rect x={1355} y={385} width={38} height={30} rx={2} fill="#B88E5A" stroke="#6E4F2B" strokeWidth={1.6} />

            {/* Corrugated Galvanized Tin Roof (ঢেউটিন) */}
            <polygon
              points="230,285 1670,285 1595,185 305,185"
              fill="#7A6B60"
              stroke="#4D423A"
              strokeWidth={3.5}
            />
            {Array.from({length: 22}).map((_, idx) => {
              const rx = 275 + idx * 62;
              return (
                <line
                  key={idx}
                  x1={rx + 25}
                  y1={187}
                  x2={rx}
                  y2={284}
                  stroke="#5E5047"
                  strokeWidth={2.5}
                />
              );
            })}

            {/* Hanging Warm Bulb inside Tea Stall */}
            <line x1={880} y1={285} x2={880} y2={342} stroke="#262423" strokeWidth={2.5} />
            <circle cx={880} cy={350} r={10} fill="#FFE299" />
            <circle cx={880} cy={350} r={85} fill="#FFA940" opacity={mood === 'DAWN_4AM' ? 0.28 : 0.12} />

            {/* Front Wooden Service Counter & Clay Chula Hearth */}
            <rect x={350} y={605} width={910} height={155} fill="#6E4E35" stroke="#46301F" strokeWidth={3} />
            <rect x={338} y={590} width={934} height={20} rx={3} fill="#856042" stroke="#4D3523" strokeWidth={2.2} />

            {/* Clay Two-Mouth Chula with Glowing Hearth Fire */}
            <rect x={445} y={542} width={275} height={52} rx={8} fill="#8C6E58" stroke="#5E4738" strokeWidth={2.2} />
            <ellipse cx={515} cy={586} rx={30} ry={9} fill="#FF7B24" opacity={0.85 + Math.sin(frame * 0.4) * 0.12} />
            <ellipse cx={640} cy={586} rx={26} ry={8} fill="#FF9338" opacity={0.78 + Math.cos(frame * 0.35) * 0.12} />

            {/* =============================================================== */}
            {/* CONTINUITY LOCK: EXACTLY THREE (3) ALUMINIUM KETTLES!          */}
            {/* =============================================================== */}
            {[
              {kx: 515, ky: 520, boiling: true},
              {kx: 640, ky: 523, boiling: true},
              {kx: 775, ky: 566, boiling: false},
            ].map((kt, kIdx) => (
              <g key={kIdx} transform={`translate(${kt.kx}, ${kt.ky})`}>
                {/* Arched kettle handle */}
                <path d="M -20 -8 A 20 18 0 0 1 20 -8" fill="none" stroke="#2F3438" strokeWidth={4} />
                {/* Weathered aluminium body */}
                <ellipse cx={0} cy={8} rx={27} ry={20} fill="#BCC4CC" stroke="#6B747D" strokeWidth={2} />
                <ellipse cx={0} cy={-6} rx={15} ry={5} fill="#9CA5AE" stroke="#5B636B" strokeWidth={1.6} />
                {/* Curved spout */}
                <path d="M 23 4 Q 38 -6 42 -15" fill="none" stroke="#B0B8C0" strokeWidth={5.5} strokeLinecap="round" />
                {/* Animated translucent layered tea steam wisps */}
                {kt.boiling && teaSteamIntensity > 0 && (
                  <g opacity={0.45 * teaSteamIntensity}>
                    {[0, 1, 2].map((sIdx) => {
                      const rise = ((frame * 1.3 + sIdx * 22 + kIdx * 11) % 64);
                      const sx = 40 + Math.sin(frame * 0.12 + sIdx + kIdx) * 8;
                      return (
                        <ellipse
                          key={sIdx}
                          cx={sx}
                          cy={-22 - rise}
                          rx={6 + rise * 0.18}
                          ry={9 + rise * 0.15}
                          fill="#EDF2F7"
                          opacity={Math.max(0, 1 - rise / 64)}
                        />
                      );
                    })}
                  </g>
                )}
              </g>
            ))}

            {/* CONTINUITY LOCK: ONE (1) CLEAR GLASS BISCUIT JAR (বয়াম) */}
            <g transform="translate(935, 535)">
              <rect x={-24} y={0} width={48} height={56} rx={8} fill="rgba(225,242,248,0.42)" stroke="#89A4B0" strokeWidth={2} />
              <rect x={-18} y={-8} width={36} height={9} rx={3} fill="#B83B32" />
              {/* Golden biscuits stacked inside */}
              {[42, 33, 24, 15].map((by, bi) => (
                <rect key={bi} x={-16 + (bi % 2) * 2} y={by} width={30} height={7} rx={2.5} fill="#D49B4B" stroke="#A6722B" strokeWidth={1} />
              ))}
            </g>

            {/* Stacked Tea Cups & Strainer on Counter */}
            {[1035, 1068, 1101, 1134].map((cx, ci) => (
              <path
                key={ci}
                d={`M ${cx - 9} 572 L ${cx + 9} 572 L ${cx + 7} 590 L ${cx - 7} 590 Z`}
                fill="#F3EFE6"
                stroke="#9C9283"
                strokeWidth={1.4}
              />
            ))}

            {/* Customer Wooden Bench in Foreground-Left */}
            <g transform="translate(470, 835)">
              <rect x={-210} y={-36} width={420} height={15} rx={3} fill="#7B583B" stroke="#4A321F" strokeWidth={2} />
              <rect x={-180} y={-21} width={16} height={66} fill="#5C3F28" />
              <rect x={164} y={-21} width={16} height={66} fill="#5C3F28" />
            </g>
          </g>
        </g>
      )}

      {/* =================================================================== */}
      {/* 4. LOC_BUS_STAND_MARKET — Bangladeshi Local Bus & Painted Rickshaw  */}
      {/* =================================================================== */}
      {locationId === 'LOC_BUS_STAND_MARKET' && (
        <g>
          {/* Mid Plane Market Shutters & Power Lines */}
          <g transform={`translate(${parallaxX * 0.5}, ${parallaxY * 0.4})`}>
            <path d="M -160 220 Q 960 285 2080 210" stroke="#2D343B" strokeWidth={2} fill="none" />
            <path d="M -160 242 Q 960 308 2080 232" stroke="#2D343B" strokeWidth={1.6} fill="none" />
            {[120, 520, 1280, 1620].map((sx, idx) => (
              <g key={idx}>
                <rect x={sx} y={380} width={310} height={320} fill="#C7BBA6" stroke="#7E725E" strokeWidth={2.5} />
                <rect x={sx + 25} y={445} width={260} height={255} fill="#6F7A82" />
                <rect x={sx + 15} y={395} width={280} height={38} rx={3} fill={idx % 2 === 0 ? '#275946' : '#7D3B32'} />
              </g>
            ))}
          </g>

          {/* Main Stage Road, Bangladeshi Local Bus & Three-Wheel Pedal Rickshaw */}
          <g transform={`translate(${parallaxX}, ${parallaxY})`}>
            <rect x={-180} y={695} width={2280} height={505} fill={pal.groundMain} />
            <path d="M -180 785 L 2100 785" stroke={pal.groundShadow} strokeWidth={3} strokeDasharray="36 28" opacity={0.35} />

            {/* Authentic Bangladeshi Local Bus (Green/Red/Cream with Roof Rack — NO Indian auto!) */}
            {busPresent && (
              <g transform={`translate(${320 + Math.sin(frame * 0.25) * 0.8}, 410)`}>
                {/* Roof Luggage Carrier */}
                <rect x={35} y={-22} width={450} height={22} fill="none" stroke="#454D54" strokeWidth={3} />
                {/* Bus Body */}
                <rect x={0} y={0} width={540} height={255} rx={18} fill="#2A6B53" stroke="#1B4737" strokeWidth={3} />
                <rect x={4} y={135} width={532} height={36} fill="#B33B32" />
                <rect x={4} y={171} width={532} height={78} rx={10} fill="#DFD7C5" />
                {/* Destination Signboard in Bangla */}
                <rect x={165} y={12} width={210} height={32} rx={4} fill="#182420" />
                <text
                  x={270}
                  y={35}
                  textAnchor="middle"
                  fill="#FFE38E"
                  fontSize={19}
                  fontWeight={700}
                  fontFamily="'Noto Sans Bengali', sans-serif"
                >
                  সদর বাসস্ট্যান্ড
                </text>
                {/* Passenger Windows */}
                {[30, 125, 220, 315, 410].map((wx) => (
                  <rect key={wx} x={wx} y={54} width={78} height={68} rx={6} fill="#AFC6D4" stroke="#1E352C" strokeWidth={2.5} />
                ))}
                {/* Warm Dawn Headlights */}
                {mood === 'DAWN_4AM' && (
                  <polygon points="540,195 790,155 790,265 540,225" fill="#FFD57E" opacity={0.28} />
                )}
                {/* Wheels */}
                <circle cx={115} cy={262} r={38} fill="#222629" stroke="#111315" strokeWidth={4} />
                <circle cx={115} cy={262} r={17} fill="#9BA3AA" />
                <circle cx={425} cy={262} r={38} fill="#222629" stroke="#111315" strokeWidth={4} />
                <circle cx={425} cy={262} r={17} fill="#9BA3AA" />
              </g>
            )}

            {/* Authentic Bangladeshi Hand-Painted Three-Wheel Pedal Rickshaw */}
            {rickshawPresent && (
              <g transform="translate(1390, 565)">
                {/* Colorful Folding Hood (হুড) */}
                <path d="M 35 55 Q 45 -35 145 -22 L 155 75 Z" fill="#C94A38" stroke="#7D271C" strokeWidth={2.5} />
                <path d="M 55 15 Q 98 -8 142 12" stroke="#F2C94C" strokeWidth={3} fill="none" />
                {/* Passenger Seat & Painted Backboard */}
                <rect x={55} y={62} width={92} height={42} rx={4} fill="#246B5A" stroke="#F2C94C" strokeWidth={2.5} />
                {/* Frame to Front Bicycle Fork */}
                <path d="M 55 102 L -35 102 L -58 52 L -42 48" fill="none" stroke="#2D3338" strokeWidth={3.5} />
                {/* Spoked Rear & Front Wheels */}
                <circle cx={115} cy={122} r={42} fill="none" stroke="#2B2F33" strokeWidth={4.5} />
                <circle cx={115} cy={122} r={36} fill="none" stroke="#B8C0C7" strokeWidth={1.2} strokeDasharray="4 6" />
                <circle cx={-62} cy={122} r={40} fill="none" stroke="#2B2F33" strokeWidth={4.2} />
                <circle cx={-62} cy={122} r={34} fill="none" stroke="#B8C0C7" strokeWidth={1.2} strokeDasharray="4 6" />
              </g>
            )}
          </g>
        </g>
      )}

      {/* =================================================================== */}
      {/* 5. LOC_MITHU_HOME — Modest Study Table, Kantha Bed & Father Memory  */}
      {/* =================================================================== */}
      {locationId === 'LOC_MITHU_HOME' && (
        <g transform={`translate(${parallaxX}, ${parallaxY})`}>
          {/* Interior Mud-Plaster & Tin Wall */}
          <rect x={-180} y={-100} width={2280} height={810} fill={pal.wallMain} />
          <rect x={-180} y={705} width={2280} height={495} fill={pal.groundMain} />

          {/* Window to Pre-Dawn / Night Sky */}
          <rect x={280} y={215} width={210} height={240} rx={4} fill={mood === 'NIGHT_STUDY' || mood === 'DAWN_4AM' ? '#131E33' : '#BFD4E3'} stroke="#5E4631" strokeWidth={7} />
          {[322, 364, 406, 448].map((wx) => (
            <line key={wx} x1={wx} y1={215} x2={wx} y2={455} stroke="#3B3F45" strokeWidth={2.4} />
          ))}

          {/* Subtle Respectful Memorial Frame on Back Wall (Father passed 2 years ago) */}
          <g transform="translate(820, 225)">
            <rect x={-48} y={0} width={96} height={118} rx={3} fill="#DED5C3" stroke="#5E452E" strokeWidth={4.5} />
            <circle cx={0} cy={46} r={18} fill="#8C7E6C" />
            <path d="M -26 95 Q 0 68 26 95 Z" fill="#7A6D5D" />
            {/* Dried marigold garland arc */}
            <path d="M -52 12 Q 0 62 52 12" fill="none" stroke="#D1883B" strokeWidth={4.5} strokeDasharray="6 4" />
          </g>

          {/* Low Wooden Chouki Bed with Stitched Nakshi Kantha */}
          <g transform="translate(430, 690)">
            <rect x={-230} y={-28} width={460} height={22} rx={3} fill="#6B4A30" stroke="#47301E" strokeWidth={2} />
            <rect x={-210} y={-6} width={18} height={74} fill="#543924" />
            <rect x={192} y={-6} width={18} height={74} fill="#543924" />
            <rect x={-222} y={-44} width={444} height={18} rx={6} fill="#9E5144" />
            <line x1={-205} y1={-35} x2={205} y2={-35} stroke="#E8CA91" strokeWidth={1.5} strokeDasharray="7 5" />
          </g>

          {/* Mithu's Wooden Study Table + Warm Study Lamp / Hurricane Lantern */}
          <g transform="translate(1220, 665)">
            <rect x={-180} y={-35} width={360} height={16} rx={3} fill="#785336" stroke="#4C3320" strokeWidth={2} />
            <rect x={-160} y={-19} width={16} height={125} fill="#5D3F28" />
            <rect x={144} y={-19} width={16} height={125} fill="#5D3F28" />
            {/* Warm Hurricane / Study Lamp */}
            <g transform="translate(95, -78)">
              <ellipse cx={0} cy={38} rx={20} ry={7} fill="#46535E" />
              <path d="M -13 35 Q -18 12 0 0 Q 18 12 13 35 Z" fill="rgba(255,232,175,0.65)" stroke="#8A96A0" strokeWidth={1.6} />
              <ellipse cx={0} cy={22} rx={6} ry={10} fill="#FFBA49" />
              <circle cx={0} cy={20} r={145} fill="#FFA838" opacity={mood === 'NIGHT_STUDY' || mood === 'DAWN_4AM' ? 0.24 : 0.06} />
            </g>
            {/* Open Math Notebook (Book 3) & Small Brown Personal Expense Ledger (Book 4) */}
            <path d="M -95 -44 L -35 -40 L 25 -44 L 32 -35 L -102 -35 Z" fill="#F5F1E5" stroke="#6E7B88" strokeWidth={1.6} />
            <rect x={-155} y={-45} width={42} height={10} rx={2} fill="#7B5338" />
          </g>
        </g>
      )}

      {/* =================================================================== */}
      {/* 6. LOC_MEETING_ROOM — Headmaster's Office & Conference Table        */}
      {/* =================================================================== */}
      {locationId === 'LOC_MEETING_ROOM' && (
        <g transform={`translate(${parallaxX}, ${parallaxY})`}>
          <rect x={-180} y={-100} width={2280} height={800} fill={pal.wallMain} />
          <rect x={-180} y={695} width={2280} height={505} fill="#8A7660" />

          {/* Steel Office Almirah & Wall Clock */}
          <rect x={230} y={255} width={190} height={440} rx={3} fill="#6E787D" stroke="#4A5256" strokeWidth={3} />
          <line x1={325} y1={255} x2={325} y2={695} stroke="#4A5256" strokeWidth={2.5} />
          <circle cx={960} cy={210} r={38} fill="#F5F1E6" stroke="#5A402A" strokeWidth={5} />
          <line x1={960} y1={210} x2={960} y2={184} stroke="#23201E" strokeWidth={2.6} />
          <line x1={960} y1={210} x2={980} y2={218} stroke="#23201E" strokeWidth={2.2} />

          {/* Wide Mahogany Office Table */}
          <g transform="translate(960, 725)">
            <polygon
              points="-460,-52 460,-52 510,-16 -510,-16"
              fill="#5B3D28"
              stroke="#3B2618"
              strokeWidth={3}
            />
            <polygon points="-490,-16 490,-16 490,8 -490,8" fill="#472F1E" />
            <rect x={-455} y={8} width={24} height={135} fill="#3D2819" />
            <rect x={431} y={8} width={24} height={135} fill="#3D2819" />
            {/* Baize table runner */}
            <polygon points="-280,-46 280,-46 300,-22 -300,-22" fill="#2B4E42" />

            {/* Mithu's Math Notebook resting on the meeting table */}
            <path d="M -55 -42 L 0 -38 L 55 -42 L 62 -28 L -62 -28 Z" fill="#F4EFE2" stroke="#5B6773" strokeWidth={1.8} />

            {/* Shot 59 Continuity Lock: Headmaster's removed rectangular spectacles resting on table! */}
            {headmasterGlassesOnDesk && (
              <g transform="translate(95, -36)">
                <rect x={-16} y={-4} width={14} height={8} rx={1.5} fill="rgba(225,240,248,0.3)" stroke="#2E2924" strokeWidth={1.8} />
                <rect x={2} y={-4} width={14} height={8} rx={1.5} fill="rgba(225,240,248,0.3)" stroke="#2E2924" strokeWidth={1.8} />
                <line x1={-2} y1={0} x2={2} y2={0} stroke="#2E2924" strokeWidth={1.6} />
              </g>
            )}
          </g>
        </g>
      )}

      {/* =================================================================== */}
      {/* 7. LOC_HASHEM_GROCERY — Hashem Chacha's Bazaar Mudi Dokan           */}
      {/* =================================================================== */}
      {locationId === 'LOC_HASHEM_GROCERY' && (
        <g transform={`translate(${parallaxX}, ${parallaxY})`}>
          <rect x={-180} y={-100} width={2280} height={820} fill="#CFC2AB" />
          <rect x={-180} y={715} width={2280} height={485} fill={pal.groundMain} />

          {/* Wooden Grocery Shelves stocked with jars & tins */}
          <rect x={380} y={240} width={1160} height={460} fill="#5E432C" stroke="#3D2B1C" strokeWidth={4} />
          {[335, 435, 535].map((sy) => (
            <rect key={sy} x={395} y={sy} width={1130} height={12} fill="#7E5B3D" />
          ))}
          {/* Oil bottles & spice jars */}
          {[450, 520, 610, 700, 1180, 1260, 1340, 1420].map((jx, ji) => (
            <rect
              key={ji}
              x={jx}
              y={285 + (ji % 2) * 100}
              width={32}
              height={48}
              rx={5}
              fill={ji % 3 === 0 ? '#D99B38' : ji % 3 === 1 ? '#B84C39' : '#DFD8C8'}
              stroke="#4D3A29"
              strokeWidth={1.5}
            />
          ))}

          {/* Wooden Counter + Brass Beam Scale (দাঁড়িপাল্লা) + Burlap Rice Sacks */}
          <rect x={360} y={605} width={1200} height={155} fill="#755236" stroke="#4A321F" strokeWidth={3} />
          <g transform="translate(960, 535)">
            <line x1={0} y1={0} x2={0} y2={70} stroke="#8F6D29" strokeWidth={4} />
            <line x1={-46} y1={12} x2={46} y2={12} stroke="#B88E39" strokeWidth={3.2} />
            <path d="M -46 12 L -58 44 L -34 44 Z" fill="none" stroke="#8F6D29" strokeWidth={1.6} />
            <ellipse cx={-46} cy={46} rx={16} ry={5} fill="#C99E42" />
            <path d="M 46 12 L 34 44 L 58 44 Z" fill="none" stroke="#8F6D29" strokeWidth={1.6} />
            <ellipse cx={46} cy={46} rx={16} ry={5} fill="#C99E42" />
          </g>

          {/* Open Burlap Sacks of Rice (চাল) & Lentils (ডাল) */}
          {[
            {sx: 455, grain: '#F2EFE6'},
            {sx: 555, grain: '#D97B3E'},
            {sx: 1390, grain: '#EDE6D3'},
          ].map((sk, si) => (
            <g key={si} transform={`translate(${sk.sx}, 745)`}>
              <path d="M -42 -48 Q 0 -62 42 -48 L 48 35 Q 0 44 -48 35 Z" fill="#B5966B" stroke="#7D6442" strokeWidth={2.2} />
              <ellipse cx={0} cy={-48} rx={36} ry={11} fill={sk.grain} />
            </g>
          ))}
        </g>
      )}

      {/* Atmospheric Key Light Pool + Subtle Depth Haze */}
      <rect x={-180} y={-120} width={2280} height={1320} fill={`url(#${keyGlowId})`} pointerEvents="none" />
      <rect
        x={-180}
        y={-120}
        width={2280}
        height={1320}
        fill={pal.ambientTint}
        opacity={pal.ambientOpacity}
        pointerEvents="none"
      />
    </g>
  );
};
