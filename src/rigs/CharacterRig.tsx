import React from 'react';
import {
  CharacterId,
  ExpressionId,
  FacingDir,
  FootwearState,
  HandBlisterState,
  HandGesture,
  MithuCostume,
  PoseMode,
  ViewAngle,
  VisemeShape,
} from '../types/schema';
import {clamp, hashString, smoothWave, svgId} from '../config/constants';

interface CharacterTheme {
  skin: string;
  skinShadow: string;
  hair: string;
  shirtPrimary: string;
  shirtSecondary: string;
  bottomColor: string;
  heightScale: number;
  shoulderWidth: number;
  torsoHeight: number;
  headRadiusX: number;
  headRadiusY: number;
  isSari?: boolean;
  sariBorder?: string;
  hasMoustache?: boolean;
  hasBeard?: boolean;
  silverHair?: boolean;
  pigtails?: boolean;
  defaultGlasses?: boolean;
}

const CHARACTER_THEMES: Record<CharacterId, CharacterTheme> = {
  mithu: {
    skin: '#BD845B',
    skinShadow: '#9B6743',
    hair: '#1E1B1A',
    shirtPrimary: '#F3F4EE',
    shirtSecondary: '#D8DFD8',
    bottomColor: '#2B394B',
    heightScale: 0.78,
    shoulderWidth: 44,
    torsoHeight: 68,
    headRadiusX: 21,
    headRadiusY: 25,
  },
  rehana: {
    skin: '#B77E56',
    skinShadow: '#93603E',
    hair: '#201C1B',
    shirtPrimary: '#D9C7AE',
    shirtSecondary: '#8B463B',
    bottomColor: '#CBB69B',
    heightScale: 0.94,
    shoulderWidth: 48,
    torsoHeight: 78,
    headRadiusX: 21,
    headRadiusY: 25,
    isSari: true,
    sariBorder: '#8B463B',
  },
  mou: {
    skin: '#C28A62',
    skinShadow: '#9E6B47',
    hair: '#1D1918',
    shirtPrimary: '#D88779',
    shirtSecondary: '#F2D7C9',
    bottomColor: '#6D597A',
    heightScale: 0.57,
    shoulderWidth: 34,
    torsoHeight: 52,
    headRadiusX: 19,
    headRadiusY: 21,
    pigtails: true,
  },
  teacher: {
    skin: '#B57D55',
    skinShadow: '#8F5E3C',
    hair: '#222021',
    shirtPrimary: '#DAE4EA',
    shirtSecondary: '#BACAD4',
    bottomColor: '#2F363D',
    heightScale: 1.0,
    shoulderWidth: 56,
    torsoHeight: 86,
    headRadiusX: 22,
    headRadiusY: 27,
    hasMoustache: true,
  },
  head_teacher: {
    skin: '#AE7751',
    skinShadow: '#8A5A39',
    hair: '#3A3A3C',
    shirtPrimary: '#EAE2D0',
    shirtSecondary: '#CFC4AE',
    bottomColor: '#3A3530',
    heightScale: 1.0,
    shoulderWidth: 58,
    torsoHeight: 86,
    headRadiusX: 23,
    headRadiusY: 27,
    silverHair: true,
    defaultGlasses: true,
  },
  second_teacher: {
    skin: '#BC855E',
    skinShadow: '#966442',
    hair: '#1F1D1C',
    shirtPrimary: '#CBD1C0',
    shirtSecondary: '#AEB7A1',
    bottomColor: '#353B37',
    heightScale: 0.98,
    shoulderWidth: 54,
    torsoHeight: 84,
    headRadiusX: 22,
    headRadiusY: 26,
  },
  naim: {
    skin: '#B37A52',
    skinShadow: '#8D5B39',
    hair: '#1B1918',
    shirtPrimary: '#457276',
    shirtSecondary: '#315457',
    bottomColor: '#4E5D4E',
    heightScale: 0.96,
    shoulderWidth: 53,
    torsoHeight: 82,
    headRadiusX: 21,
    headRadiusY: 26,
  },
  hashem: {
    skin: '#AD754E',
    skinShadow: '#875636',
    hair: '#4A4A4C',
    shirtPrimary: '#EFECE2',
    shirtSecondary: '#D6D0C0',
    bottomColor: '#5B6978',
    heightScale: 0.99,
    shoulderWidth: 58,
    torsoHeight: 86,
    headRadiusX: 23,
    headRadiusY: 27,
    hasBeard: true,
    silverHair: true,
  },
  suman: {
    skin: '#C18A63',
    skinShadow: '#9D6A46',
    hair: '#221E1D',
    shirtPrimary: '#ECEEE8',
    shirtSecondary: '#CFD6CE',
    bottomColor: '#303E4F',
    heightScale: 0.76,
    shoulderWidth: 42,
    torsoHeight: 66,
    headRadiusX: 21,
    headRadiusY: 24,
  },
  customer: {
    skin: '#AE7650',
    skinShadow: '#895838',
    hair: '#252221',
    shirtPrimary: '#9B7E5E',
    shirtSecondary: '#7B6145',
    bottomColor: '#445261',
    heightScale: 0.98,
    shoulderWidth: 54,
    torsoHeight: 84,
    headRadiusX: 22,
    headRadiusY: 26,
    hasMoustache: true,
  },
  narrator_mother: {
    skin: '#BE8760',
    skinShadow: '#9A6744',
    hair: '#231E1D',
    shirtPrimary: '#C6D4C2',
    shirtSecondary: '#4E7358',
    bottomColor: '#B3C4AE',
    heightScale: 0.94,
    shoulderWidth: 48,
    torsoHeight: 78,
    headRadiusX: 21,
    headRadiusY: 25,
    isSari: true,
    sariBorder: '#4E7358',
  },
  bus_driver: {
    skin: '#A9714B',
    skinShadow: '#845232',
    hair: '#222020',
    shirtPrimary: '#6D7F8E',
    shirtSecondary: '#51616E',
    bottomColor: '#3A4148',
    heightScale: 0.99,
    shoulderWidth: 56,
    torsoHeight: 84,
    headRadiusX: 22,
    headRadiusY: 26,
    hasMoustache: true,
  },
  rickshaw_puller: {
    skin: '#A26A45',
    skinShadow: '#7D4E2F',
    hair: '#1E1C1B',
    shirtPrimary: '#8C6249',
    shirtSecondary: '#B84B39',
    bottomColor: '#3E5648',
    heightScale: 0.96,
    shoulderWidth: 52,
    torsoHeight: 82,
    headRadiusX: 21,
    headRadiusY: 25,
  },
  student_a: {
    skin: '#C28B64',
    skinShadow: '#9D6B48',
    hair: '#1E1B1A',
    shirtPrimary: '#F1F2EC',
    shirtSecondary: '#D6DCD4',
    bottomColor: '#2D3B4E',
    heightScale: 0.77,
    shoulderWidth: 43,
    torsoHeight: 66,
    headRadiusX: 20,
    headRadiusY: 24,
  },
  student_b: {
    skin: '#B67E58',
    skinShadow: '#925F3E',
    hair: '#1C1918',
    shirtPrimary: '#F1F2EC',
    shirtSecondary: '#D6DCD4',
    bottomColor: '#2D3B4E',
    heightScale: 0.79,
    shoulderWidth: 44,
    torsoHeight: 67,
    headRadiusX: 20,
    headRadiusY: 24,
  },
};

export interface CharacterRigProps {
  scopeId: string;
  characterId: CharacterId;
  x: number;
  y: number;
  scale?: number;
  facing: FacingDir;
  view?: ViewAngle;
  pose: PoseMode;
  expression: ExpressionId;
  viseme: VisemeShape;
  jawOpen: number;
  lipWidth: number;
  frame: number;
  leftHand?: HandGesture;
  rightHand?: HandGesture;
  gazeTargetX?: number;
  gazeTargetY?: number;
  mithuCostume?: MithuCostume;
  footwear?: FootwearState;
  blisterState?: HandBlisterState;
  glassesOn?: boolean;
  locomotionSpeed?: number;
}

/** Deterministic staggered blink [0 = open, 1 = closed] */
function computeBlink(frame: number, seed: number): number {
  const period = 94 + (seed % 37);
  const phase = (frame + (seed % 71)) % period;
  if (phase === 0 || phase === 2) return 0.65;
  if (phase === 1) return 1.0;
  return 0.0;
}

/** Anatomical clipped mouth cavity with expression-aware corners (Playbooks 44 & 75) */
const ClippedVisemeMouth: React.FC<{
  clipId: string;
  viseme: VisemeShape;
  jawOpen: number;
  lipWidth: number;
  expression: ExpressionId;
}> = ({clipId, viseme, jawOpen, lipWidth, expression}) => {
  const cornerDeltaY =
    expression === 'GENTLE_SMILE' || expression === 'PROUD_RELIEF' || expression === 'EMPATHETIC_WARM'
      ? -1.8
      : expression === 'QUIET_HURT' || expression === 'DIGNIFIED_GRIEF' || expression === 'WORRIED_FEVER'
      ? 1.7
      : 0.0;

  if (viseme === 'REST' || viseme === 'CLOSED_MBP') {
    const press = viseme === 'CLOSED_MBP' ? 0.6 : 0;
    const w = viseme === 'CLOSED_MBP' ? 7.2 : 8.0;
    return (
      <g>
        <path
          d={`M ${-w} ${cornerDeltaY} Q 0 ${1.2 - press} ${w} ${cornerDeltaY}`}
          stroke="#5C2D2B"
          strokeWidth={viseme === 'CLOSED_MBP' ? 2.1 : 1.7}
          strokeLinecap="round"
          fill="none"
        />
        <path
          d={`M ${-w * 0.6} ${1.9 + cornerDeltaY * 0.4} Q 0 ${2.6} ${w * 0.6} ${1.9 + cornerDeltaY * 0.4}`}
          stroke="#8C524B"
          strokeWidth={0.9}
          strokeLinecap="round"
          opacity={0.55}
          fill="none"
        />
      </g>
    );
  }

  const baseW =
    viseme === 'ROUND_O_U'
      ? 5.4
      : viseme === 'WIDE_I_EE'
      ? 9.6
      : viseme === 'FV'
      ? 7.8
      : 8.2 * clamp(lipWidth, 0.72, 1.2);
  const openH =
    viseme === 'OPEN_A_AA'
      ? Math.max(4.6, 8.2 * jawOpen)
      : viseme === 'ROUND_O_U'
      ? Math.max(4.2, 6.8 * jawOpen)
      : viseme === 'FV'
      ? 2.6
      : Math.max(2.8, 5.8 * jawOpen);

  const cavityPath =
    viseme === 'ROUND_O_U'
      ? `M ${-baseW} 0 C ${-baseW} ${-openH * 0.55}, ${baseW} ${-openH * 0.55}, ${baseW} 0 C ${baseW} ${openH * 0.85}, ${-baseW} ${openH * 0.85}, ${-baseW} 0 Z`
      : `M ${-baseW} ${cornerDeltaY * 0.5} Q 0 ${-openH * 0.38} ${baseW} ${cornerDeltaY * 0.5} Q ${baseW * 0.75} ${openH} 0 ${openH} Q ${-baseW * 0.75} ${openH} ${-baseW} ${cornerDeltaY * 0.5} Z`;

  const showTeeth = viseme === 'WIDE_I_EE' || viseme === 'FV' || viseme === 'OPEN_A_AA' || viseme === 'TONGUE_ALVEOLAR';
  const tongueLift = viseme === 'TONGUE_ALVEOLAR' ? -openH * 0.35 : 0;

  return (
    <g>
      <defs>
        <clipPath id={clipId}>
          <path d={cavityPath} />
        </clipPath>
      </defs>
      <path d={cavityPath} fill="#3B171B" />
      <g clipPath={`url(#${clipId})`}>
        <ellipse
          cx={0}
          cy={openH * 0.72 + tongueLift}
          rx={baseW * 0.72}
          ry={Math.max(2.2, openH * 0.48)}
          fill="#C25A61"
        />
        {showTeeth && (
          <rect
            x={-baseW * 0.78}
            y={-openH * 0.45}
            width={baseW * 1.56}
            height={Math.min(2.6, openH * 0.42)}
            rx={0.8}
            fill="#F5F1E6"
          />
        )}
      </g>
      <path
        d={cavityPath}
        fill="none"
        stroke="#5E2D2B"
        strokeWidth={1.55}
        strokeLinejoin="round"
      />
    </g>
  );
};

/** Anatomical 5-digit silhouette-clear hand + held prop socket (Playbook 82 & 83) */
const AnatomicalHand: React.FC<{
  skin: string;
  skinShadow: string;
  gesture: HandGesture;
  isRight: boolean;
  blisterState?: HandBlisterState;
}> = ({skin, skinShadow, gesture, isRight, blisterState = 'NONE'}) => {
  return (
    <g>
      {/* Palm */}
      <ellipse cx={0} cy={4} rx={5.4} ry={6.2} fill={skin} stroke={skinShadow} strokeWidth={1.1} />
      {/* Opposing thumb */}
      <path
        d={isRight ? 'M -4 2 Q -8 4 -6 9' : 'M 4 2 Q 8 4 6 9'}
        stroke={skin}
        strokeWidth={3.1}
        strokeLinecap="round"
        fill="none"
      />
      {/* 4 Finger group shaped by gesture */}
      {gesture === 'POINT_BLACKBOARD' ? (
        <g>
          <line x1={-1.5} y1={9} x2={-1.5} y2={17} stroke={skin} strokeWidth={2.6} strokeLinecap="round" />
          <circle cx={1.8} cy={9.5} r={2.4} fill={skinShadow} />
        </g>
      ) : (
        <g>
          <line x1={-3.2} y1={8.5} x2={-3.4} y2={13.5} stroke={skin} strokeWidth={2.2} strokeLinecap="round" />
          <line x1={-1.0} y1={9.0} x2={-1.0} y2={14.5} stroke={skin} strokeWidth={2.2} strokeLinecap="round" />
          <line x1={1.2} y1={9.0} x2={1.2} y2={14.0} stroke={skin} strokeWidth={2.2} strokeLinecap="round" />
          <line x1={3.3} y1={8.2} x2={3.5} y2={12.6} stroke={skin} strokeWidth={2.0} strokeLinecap="round" />
        </g>
      )}

      {/* Continuity-locked burn blister / healed scar on Mithu's right index & middle fingers */}
      {isRight && blisterState === 'FRESH_BLISTER' && (
        <g>
          <circle cx={-1.0} cy={11.5} r={1.8} fill="#D96B52" opacity={0.88} />
          <circle cx={1.2} cy={11.2} r={1.5} fill="#E3886F" opacity={0.85} />
        </g>
      )}
      {isRight && blisterState === 'HEALED_SCAR' && (
        <path d="M -2.0 11.2 L 2.0 11.0" stroke="#8C5B42" strokeWidth={1.1} opacity={0.65} strokeLinecap="round" />
      )}

      {/* Attached hand-held props */}
      {gesture === 'PINCH_PEN_WRITE' && (
        <g transform="translate(-1, 11) rotate(-28)">
          <rect x={-1.4} y={-14} width={2.8} height={22} rx={1.2} fill="#245799" />
          <polygon points="-1.4,8 1.4,8 0,12" fill="#D9C7A3" />
          <circle cx={0} cy={12} r={0.8} fill="#162A4A" />
        </g>
      )}
      {(gesture === 'OFFER_CUP' || gesture === 'HOLD_CUP_DRINK') && (
        <g transform="translate(0, 10)">
          <path d="M -7 -4 L 7 -4 L 5.5 11 L -5.5 11 Z" fill="#EFEAE0" stroke="#9B8E7B" strokeWidth={1.2} />
          <ellipse cx={0} cy={-3.5} rx={6.4} ry={2.0} fill="#B36734" />
        </g>
      )}
      {(gesture === 'HOLD_KETTLE' || gesture === 'POUR_TEA') && (
        <g transform={`translate(0, 10) rotate(${gesture === 'POUR_TEA' ? 14 : 0})`}>
          {/* Brass tea strainer (ছাঁকনি) + glass cup — preserves exact 3-kettle count on stall */}
          <line x1={-12} y1={2} x2={-2} y2={2} stroke="#8F6B32" strokeWidth={2.2} strokeLinecap="round" />
          <ellipse cx={4} cy={2} rx={6.5} ry={2.4} fill="#D9C8A9" stroke="#8F6B32" strokeWidth={1.3} />
          <path d="M -2 2 Q 4 9 10 2" fill="#C4B393" opacity={0.85} />
          {gesture === 'POUR_TEA' && (
            <g>
              <line x1={4} y1={6} x2={4} y2={18} stroke="#A85826" strokeWidth={2.2} strokeLinecap="round" />
              <path d="M -2 18 L 10 18 L 8.5 31 L -0.5 31 Z" fill="#EFEAE0" stroke="#9B8E7B" strokeWidth={1.1} />
              <ellipse cx={4} cy={18.5} rx={5.5} ry={1.8} fill="#B36734" />
            </g>
          )}
        </g>
      )}
      {gesture === 'HOLD_NOTEBOOK' && (
        <g transform="translate(2, 10) rotate(-10)">
          <rect x={-12} y={-4} width={24} height={30} rx={2} fill="#F4EFE2" stroke="#5A4A3A" strokeWidth={1.4} />
          <line x1={-8} y1={3} x2={8} y2={3} stroke="#8B99A8" strokeWidth={1.1} />
          <line x1={-8} y1={8} x2={8} y2={8} stroke="#8B99A8" strokeWidth={1.1} />
          <line x1={-8} y1={13} x2={6} y2={13} stroke="#8B99A8" strokeWidth={1.1} />
        </g>
      )}
      {gesture === 'WIPE_COUNTER' && (
        <path
          d="M -9 10 Q 0 7 10 11 Q 8 17 -7 16 Z"
          fill="#C99A72"
          stroke="#8C6240"
          strokeWidth={1.1}
        />
      )}
    </g>
  );
};

export const CharacterRig: React.FC<CharacterRigProps> = ({
  scopeId,
  characterId,
  x,
  y,
  scale = 1,
  facing,
  view = 'THREE_QUARTER',
  pose,
  expression,
  viseme,
  jawOpen,
  lipWidth,
  frame,
  leftHand = 'RELAXED',
  rightHand = 'RELAXED',
  gazeTargetX,
  gazeTargetY,
  mithuCostume = 'SCHOOL_CLASS6',
  footwear = 'SANDALS_WORN',
  blisterState = 'NONE',
  glassesOn,
  locomotionSpeed = 0,
}) => {
  const baseTheme = CHARACTER_THEMES[characterId];
  const seed = hashString(`${scopeId}_${characterId}`);
  const blink = computeBlink(frame, seed);
  const breath = Math.sin(frame * 0.1 + (seed % 17)) * 1.4;

  const isMithu = characterId === 'mithu';
  const effectiveHeightScale =
    isMithu && mithuCostume === 'SCHOOL_CLASS7' ? 0.81 : baseTheme.heightScale;
  const shirtColor =
    isMithu && mithuCostume === 'STALL_WORK' ? '#6D8396' : baseTheme.shirtPrimary;
  const shirtTrim =
    isMithu && mithuCostume === 'STALL_WORK' ? '#53687A' : baseTheme.shirtSecondary;
  const bottomCol =
    isMithu && mithuCostume === 'STALL_WORK' ? '#495E70' : baseTheme.bottomColor;

  const showGlasses = glassesOn !== undefined ? glassesOn : Boolean(baseTheme.defaultGlasses);

  // Special horizontal fever pose for Mou under kantha quilt (Shot 45)
  if (pose === 'LIE_KANTHA_FEVER') {
    return (
      <g transform={`translate(${x}, ${y}) scale(${scale})`}>
        {/* Kantha stitched quilt */}
        <path
          d="M -95 0 Q -20 -34 75 -12 L 85 26 L -95 26 Z"
          fill="#9E4F42"
          stroke="#6A3128"
          strokeWidth={2}
        />
        <path
          d="M -78 4 L 68 -2 M -72 13 L 72 9"
          stroke="#E5C58B"
          strokeWidth={1.4}
          strokeDasharray="6 5"
        />
        {/* Mou's head on pillow + damp forehead cloth strip (জলপট্টি) */}
        <ellipse cx={-92} cy={4} rx={26} ry={14} fill="#EAE3D2" stroke="#B5AA95" strokeWidth={1.5} />
        <ellipse cx={-82} cy={-4} rx={19} ry={17} fill={baseTheme.skin} stroke={baseTheme.skinShadow} strokeWidth={1.4} />
        <path d="M -98 -10 Q -82 -24 -64 -8" fill={baseTheme.hair} />
        {/* Damp fever compress */}
        <rect x={-93} y={-14} width={22} height={6} rx={2} fill="#DCE8EE" stroke="#9EB4C0" strokeWidth={1} />
        {/* Closed feverish eyes */}
        <path d="M -88 -2 Q -84 0 -80 -2" stroke="#3B251A" strokeWidth={1.5} fill="none" />
      </g>
    );
  }

  const flipX = facing === 'LEFT' ? -1 : 1;
  const isWalking = pose === 'WALK' || pose === 'HURRY_WALK' || locomotionSpeed > 0.2;
  const walkFreq = pose === 'HURRY_WALK' ? 0.42 : 0.27;
  const walkSwing = isWalking ? Math.sin(frame * walkFreq + (seed % 11)) : 0;
  const walkBob = isWalking ? Math.abs(Math.cos(frame * walkFreq + (seed % 11))) * -4.5 : 0;

  const isSeated = pose === 'SIT_BENCH' || pose === 'SIT_CHAIR' || pose === 'SIT_FLOOR_STUDY';
  const legLength = 74;
  const torsoH = baseTheme.torsoHeight;
  const pelvisY = isSeated ? -36 : -legLength + walkBob;
  const shoulderY = pelvisY - torsoH + breath * 0.6;
  const neckY = shoulderY - 8;
  const headCenterY = neckY - baseTheme.headRadiusY * 0.88;

  // Coupled lower jaw drop during active Bengali visemes
  const activeJawDrop = viseme === 'REST' || viseme === 'CLOSED_MBP' ? 0 : jawOpen * 4.2;

  // Eye gaze offset toward partner or prop
  let pupilDx = view === 'PROFILE' ? 2.4 : 1.0;
  let pupilDy = 0.0;
  if (gazeTargetX !== undefined) {
    const relX = (gazeTargetX - x) * flipX;
    pupilDx = clamp(relX / 180, -2.6, 2.8);
  }
  if (gazeTargetY !== undefined) {
    const worldEyeY = y + headCenterY * effectiveHeightScale * scale;
    pupilDy = clamp((gazeTargetY - worldEyeY) / 140, -2.0, 2.4);
  }

  // Arm joint angles driven by gesture & locomotion
  const armAngles = (g: HandGesture, isFrontArm: boolean): [number, number] => {
    const idle = smoothWave(frame, 0.06, seed + (isFrontArm ? 3 : 9)) * 3.5;
    switch (g) {
      case 'PINCH_PEN_WRITE':
        return [38 + idle * 0.4, -68 + Math.sin(frame * 0.45) * 4.5];
      case 'POUR_TEA':
        return [48, -62];
      case 'HOLD_KETTLE':
        return [24, -42];
      case 'OFFER_CUP':
        return [52, -38];
      case 'HOLD_CUP_DRINK':
        return [68, -108];
      case 'HOLD_NOTEBOOK':
        return [34, -56];
      case 'WIPE_COUNTER':
        return [42 + Math.sin(frame * 0.32) * 10, -48];
      case 'POINT_BLACKBOARD':
        return [78, -24];
      case 'FOLDED_TABLE':
        return [36, -74];
      case 'BLESS_HEAD':
        return [66, -22];
      case 'HOLD_STRAP':
        return [14, -95];
      default:
        return isWalking
          ? [(isFrontArm ? -22 : 22) * walkSwing, -18 - Math.abs(walkSwing) * 12]
          : [6 + idle, -12 + idle * 0.5];
    }
  };

  const [backUpperDeg, backForeDeg] = armAngles(leftHand, false);
  const [frontUpperDeg, frontForeDeg] = armAngles(rightHand, true);

  // Brow angle by expression
  const browTilt =
    expression === 'STERN_TEACHER'
      ? 7
      : expression === 'QUIET_HURT' || expression === 'DIGNIFIED_GRIEF' || expression === 'WORRIED_FEVER' || expression === 'HESITANT_SHY'
      ? -8
      : expression === 'SURPRISED_RESPECT'
      ? -4
      : 0;
  const browLift =
    expression === 'SURPRISED_RESPECT'
      ? -3.2
      : expression === 'TIRED_DETERMINED'
      ? 1.2
      : 0;

  const mouthClipId = svgId(`${scopeId}_${characterId}`, 'mouth_clip');
  const totalScale = effectiveHeightScale * scale;

  const renderFoot = (fx: number, fy: number) => {
    if (footwear === 'SHOES_LACED') {
      return (
        <g transform={`translate(${fx}, ${fy})`}>
          <path d="M -8 -5 L 14 -5 Q 19 -4 19 2 L -9 2 Z" fill="#23201E" stroke="#12100F" strokeWidth={1.2} />
          {/* Neat tied white/grey shoelaces (Shot 76 continuity!) */}
          <path d="M 2 -5 L 6 -2 M 5 -5 L 9 -2" stroke="#D9D5CC" strokeWidth={1.2} strokeLinecap="round" />
        </g>
      );
    }
    if (footwear === 'SANDALS_NEW_150TK') {
      return (
        <g transform={`translate(${fx}, ${fy})`}>
          <rect x={-8} y={-2} width={25} height={4} rx={1.8} fill="#7B4B2A" />
          <path d="M -1 -2 Q 6 -9 12 -2" fill="none" stroke="#8F5832" strokeWidth={2.4} />
        </g>
      );
    }
    if (footwear === 'BAREFOOT_INDOOR') {
      return (
        <g transform={`translate(${fx}, ${fy})`}>
          <path d="M -7 -4 L 13 -3 Q 16 -2 16 1 L -7 1 Z" fill={baseTheme.skin} />
        </g>
      );
    }
    // Worn rubber/leather sandal
    return (
      <g transform={`translate(${fx}, ${fy})`}>
        <rect x={-8} y={-1.5} width={24} height={3.5} rx={1.5} fill="#4D433B" />
        <path d="M 0 -1.5 Q 6 -7 11 -1.5" fill="none" stroke="#3B332C" strokeWidth={1.9} />
      </g>
    );
  };

  return (
    <g transform={`translate(${x}, ${y})`}>
      {/* Grounded contact shadow scaled to stance */}
      <ellipse
        cx={0}
        cy={2}
        rx={28 * totalScale}
        ry={7 * totalScale}
        fill="#0D1014"
        opacity={isSeated ? 0.22 : 0.3}
      />

      <g transform={`scale(${flipX * totalScale}, ${totalScale})`}>
        {/* BACK ARM (Shoulder -> Elbow -> Wrist -> Hand) */}
        <g transform={`translate(${-baseTheme.shoulderWidth * 0.36}, ${shoulderY + 8}) rotate(${-backUpperDeg})`}>
          <line x1={0} y1={0} x2={0} y2={30} stroke={shirtTrim} strokeWidth={11} strokeLinecap="round" />
          <g transform={`translate(0, 30) rotate(${backForeDeg})`}>
            <line x1={0} y1={0} x2={0} y2={26} stroke={baseTheme.skinShadow} strokeWidth={8.5} strokeLinecap="round" />
            <g transform="translate(0, 26)">
              <AnatomicalHand
                skin={baseTheme.skinShadow}
                skinShadow="#7A4E31"
                gesture={leftHand}
                isRight={false}
              />
            </g>
          </g>
        </g>

        {/* LEGS & FEET (Joint-pinned Pelvis -> Knee -> Ankle -> Foot) */}
        {isSeated ? (
          <g>
            {/* Grounded wooden chair/stool support directly beneath seated hip (zero floating poses!) */}
            <g>
              <rect
                x={-22}
                y={pelvisY + 8}
                width={46}
                height={7}
                rx={2}
                fill="#734F34"
                stroke="#4A311E"
                strokeWidth={1.3}
              />
              <rect x={-18} y={pelvisY + 15} width={6} height={Math.max(8, -pelvisY - 14)} fill="#593C26" />
              <rect x={14} y={pelvisY + 15} width={6} height={Math.max(8, -pelvisY - 14)} fill="#593C26" />
            </g>
            {/* Seated thighs extending forward on bench/chair + vertical shins grounded to floor */}
            <path
              d={`M -6 ${pelvisY} L 26 ${pelvisY + 4} L 26 -4`}
              fill="none"
              stroke={bottomCol}
              strokeWidth={14}
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d={`M 4 ${pelvisY + 2} L 34 ${pelvisY + 6} L 34 -4`}
              fill="none"
              stroke={bottomCol}
              strokeWidth={14}
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            {renderFoot(26, -2)}
            {renderFoot(34, -2)}
          </g>
        ) : (
          <g>
            {/* Back Leg */}
            <g transform={`translate(-6, ${pelvisY}) rotate(${walkSwing * 22})`}>
              <line x1={0} y1={0} x2={0} y2={37} stroke={bottomCol} strokeWidth={14} strokeLinecap="round" />
              <g transform={`translate(0, 37) rotate(${Math.max(0, -walkSwing * 18)})`}>
                <line x1={0} y1={0} x2={0} y2={35} stroke={bottomCol} strokeWidth={12.5} strokeLinecap="round" />
                {renderFoot(2, 36)}
              </g>
            </g>
            {/* Front Leg */}
            <g transform={`translate(7, ${pelvisY}) rotate(${-walkSwing * 22})`}>
              <line x1={0} y1={0} x2={0} y2={37} stroke={bottomCol} strokeWidth={14.5} strokeLinecap="round" />
              <g transform={`translate(0, 37) rotate(${Math.max(0, walkSwing * 18)})`}>
                <line x1={0} y1={0} x2={0} y2={35} stroke={bottomCol} strokeWidth={13} strokeLinecap="round" />
                {renderFoot(2, 36)}
              </g>
            </g>
          </g>
        )}

        {/* TORSO & COSTUME */}
        <g>
          <path
            d={`M ${-baseTheme.shoulderWidth * 0.48} ${shoulderY}
                Q 0 ${shoulderY - 5} ${baseTheme.shoulderWidth * 0.48} ${shoulderY}
                L ${baseTheme.shoulderWidth * 0.42} ${pelvisY + 6}
                L ${-baseTheme.shoulderWidth * 0.42} ${pelvisY + 6} Z`}
            fill={shirtColor}
            stroke={shirtTrim}
            strokeWidth={1.6}
          />

          {/* Shirt collar */}
          {!baseTheme.isSari && (
            <path
              d={`M -9 ${shoulderY - 1} L -3 ${shoulderY + 10} L 3 ${shoulderY + 3} L 9 ${shoulderY + 10} L 12 ${shoulderY - 1}`}
              fill={shirtTrim}
              stroke="#8B949C"
              strokeWidth={1}
            />
          )}

          {/* Bengali cotton tant sari anchal & border for Rehana / Narrator's Mother */}
          {baseTheme.isSari && (
            <g>
              <path
                d={`M ${-baseTheme.shoulderWidth * 0.46} ${pelvisY + 6}
                    L ${baseTheme.shoulderWidth * 0.34} ${shoulderY}
                    L ${baseTheme.shoulderWidth * 0.48} ${shoulderY + 8}
                    L ${-baseTheme.shoulderWidth * 0.24} ${pelvisY + 10} Z`}
                fill={shirtColor}
                stroke={baseTheme.sariBorder}
                strokeWidth={3.2}
              />
              {/* Draped lower sari pleats */}
              {!isSeated && (
                <path
                  d={`M ${-baseTheme.shoulderWidth * 0.42} ${pelvisY + 4}
                      L ${baseTheme.shoulderWidth * 0.42} ${pelvisY + 4}
                      L ${baseTheme.shoulderWidth * 0.46} -6
                      L ${-baseTheme.shoulderWidth * 0.44} -6 Z`}
                  fill={shirtColor}
                  stroke={baseTheme.sariBorder}
                  strokeWidth={2.6}
                />
              )}
            </g>
          )}

          {/* Mithu's signature school-uniform props: Left pocket + blue pen + persistent pale-yellow tea stain! */}
          {isMithu && mithuCostume !== 'STALL_WORK' && (
            <g transform={`translate(7, ${shoulderY + 20})`}>
              <rect x={0} y={0} width={11} height={13} rx={1.5} fill="#EAEDE6" stroke="#B7C0B8" strokeWidth={1.1} />
              {/* Clipped blue pen */}
              <rect x={3} y={-4} width={2.4} height={9} rx={1} fill="#1E5AA8" />
              {/* Fixed yellow tea stain right beside pocket (Storyboard 3.1 & 5.5) */}
              <path
                d="M -6 4 Q -2 1 0 6 Q -1 11 -6 10 Q -9 8 -6 4 Z"
                fill="#D4AC5A"
                opacity={0.54}
              />
            </g>
          )}

          {/* Teacher's red & black pens in pocket */}
          {characterId === 'teacher' && (
            <g transform={`translate(8, ${shoulderY + 22})`}>
              <rect x={0} y={0} width={12} height={14} rx={1.5} fill="#CFDCE4" stroke="#9DB0BC" strokeWidth={1} />
              <rect x={3} y={-4} width={2.2} height={8} rx={1} fill="#B82929" />
              <rect x={7} y={-4} width={2.2} height={8} rx={1} fill="#1F2429" />
            </g>
          )}

          {/* Mithu / Suman school bag strap when walking in school uniform */}
          {(isMithu || characterId === 'suman') && mithuCostume !== 'STALL_WORK' && !isSeated && (
            <g>
              <path
                d={`M -16 ${shoulderY + 2} Q -26 ${shoulderY + 28} -20 ${pelvisY + 4}`}
                stroke="#4A5446"
                strokeWidth={5}
                fill="none"
              />
              <path
                d={`M -12 ${shoulderY + 1} L 8 ${pelvisY - 8}`}
                stroke="#586453"
                strokeWidth={4.2}
                fill="none"
              />
            </g>
          )}
        </g>

        {/* NECK & HEAD GROUP */}
        <g transform={`translate(2, ${headCenterY})`}>
          {/* Neck */}
          <rect
            x={-6}
            y={baseTheme.headRadiusY * 0.72}
            width={12}
            height={14}
            rx={4}
            fill={baseTheme.skinShadow}
          />

          {/* Back hair / Sari bun (খোঁপা) / Pigtails */}
          {baseTheme.isSari && (
            <circle cx={-baseTheme.headRadiusX - 4} cy={4} r={9.5} fill={baseTheme.hair} />
          )}
          {baseTheme.pigtails && (
            <g>
              <path d="M -18 4 Q -27 14 -24 24" stroke={baseTheme.hair} strokeWidth={5} strokeLinecap="round" fill="none" />
              <circle cx={-21} cy={8} r={2.6} fill="#D94E4E" />
            </g>
          )}

          {/* Cranium + Coupled Lower Jaw Silhouette */}
          <path
            d={`M ${-baseTheme.headRadiusX} -4
                C ${-baseTheme.headRadiusX} ${-baseTheme.headRadiusY * 1.15},
                  ${baseTheme.headRadiusX} ${-baseTheme.headRadiusY * 1.15},
                  ${baseTheme.headRadiusX} -2
                C ${baseTheme.headRadiusX} ${baseTheme.headRadiusY * 0.62},
                  ${baseTheme.headRadiusX * 0.58} ${baseTheme.headRadiusY + activeJawDrop},
                  2 ${baseTheme.headRadiusY + activeJawDrop}
                C ${-baseTheme.headRadiusX * 0.62} ${baseTheme.headRadiusY + activeJawDrop},
                  ${-baseTheme.headRadiusX} ${baseTheme.headRadiusY * 0.55},
                  ${-baseTheme.headRadiusX} -4 Z`}
            fill={baseTheme.skin}
            stroke={baseTheme.skinShadow}
            strokeWidth={1.4}
          />

          {/* Ear */}
          <ellipse
            cx={-baseTheme.headRadiusX + 2}
            cy={2}
            rx={4.2}
            ry={6.5}
            fill={baseTheme.skin}
            stroke={baseTheme.skinShadow}
            strokeWidth={1.2}
          />

          {/* Hair Cap & Character-Specific Hair Silhouette */}
          {baseTheme.silverHair ? (
            <path
              d={`M ${-baseTheme.headRadiusX - 1} 2
                  C ${-baseTheme.headRadiusX - 3} ${-baseTheme.headRadiusY * 1.15},
                    ${baseTheme.headRadiusX * 0.65} ${-baseTheme.headRadiusY * 1.18},
                    ${baseTheme.headRadiusX * 0.55} ${-baseTheme.headRadiusY * 0.55}
                  Q 0 ${-baseTheme.headRadiusY * 0.72} ${-baseTheme.headRadiusX + 4} -5 Z`}
              fill={baseTheme.hair}
            />
          ) : (
            <path
              d={`M ${-baseTheme.headRadiusX - 1} 4
                  C ${-baseTheme.headRadiusX - 3} ${-baseTheme.headRadiusY * 1.24},
                    ${baseTheme.headRadiusX + 2} ${-baseTheme.headRadiusY * 1.22},
                    ${baseTheme.headRadiusX + 1} -6
                  Q ${baseTheme.headRadiusX * 0.45} ${-baseTheme.headRadiusY * 0.62}
                    ${-baseTheme.headRadiusX + 4} -4 Z`}
              fill={baseTheme.hair}
            />
          )}
          {/* Mithu's signature front forelock */}
          {isMithu && (
            <path
              d={`M 4 ${-baseTheme.headRadiusY * 0.72} Q 12 ${-baseTheme.headRadiusY * 0.35} 8 ${-baseTheme.headRadiusY * 0.18}`}
              stroke={baseTheme.hair}
              strokeWidth={3.2}
              strokeLinecap="round"
              fill="none"
            />
          )}

          {/* Hashem Chacha's salt-and-pepper beard */}
          {baseTheme.hasBeard && (
            <path
              d={`M -10 8 Q 4 ${baseTheme.headRadiusY + 10 + activeJawDrop} 18 6 L 16 16 Q 3 ${baseTheme.headRadiusY + 14 + activeJawDrop} -11 14 Z`}
              fill="#5C5E61"
              opacity={0.88}
            />
          )}

          {/* Eyebrows */}
          <g transform={`translate(0, ${browLift})`}>
            <path
              d="M -6 -8 Q -1 -10 3 -8"
              stroke={baseTheme.hair}
              strokeWidth={2.0}
              strokeLinecap="round"
              fill="none"
              transform={`rotate(${-browTilt}, -1, -8)`}
            />
            <path
              d="M 8 -8 Q 13 -10 17 -8"
              stroke={baseTheme.hair}
              strokeWidth={2.0}
              strokeLinecap="round"
              fill="none"
              transform={`rotate(${browTilt}, 12, -8)`}
            />
          </g>

          {/* Eyes + Deterministic Staggered Blink + Gaze Tracking */}
          {[-1, 12].map((eyeX, idx) => (
            <g key={idx} transform={`translate(${eyeX}, -2)`}>
              {blink > 0.8 ? (
                <path d="M -4 0 Q 0 1.8 4 0" stroke="#261A15" strokeWidth={1.8} strokeLinecap="round" fill="none" />
              ) : (
                <g>
                  <ellipse cx={0} cy={0} rx={4.2} ry={3.1 * (1 - blink * 0.6)} fill="#FAF8F2" />
                  <circle cx={pupilDx} cy={pupilDy} r={2.0} fill="#231814" />
                  <circle cx={pupilDx + 0.7} cy={pupilDy - 0.7} r={0.65} fill="#FFFFFF" />
                  <path d="M -4.3 -1.2 Q 0 -3.4 4.3 -1.0" stroke="#231814" strokeWidth={1.3} fill="none" />
                </g>
              )}
              {/* Tired dawn/fever subtle under-eye shadow */}
              {(expression === 'TIRED_DETERMINED' || expression === 'WORRIED_FEVER' || expression === 'DIGNIFIED_GRIEF') && (
                <path d="M -3.5 4.2 Q 0 5.5 3.5 4.2" stroke={baseTheme.skinShadow} strokeWidth={1.0} opacity={0.65} fill="none" />
              )}
            </g>
          ))}

          {/* Headmaster's rectangular spectacles (worn until Shot 59!) */}
          {showGlasses && (
            <g transform="translate(0, -2)">
              <rect x={-6.5} y={-4.5} width={10.5} height={8} rx={1.4} fill="rgba(225,240,248,0.18)" stroke="#3D3731" strokeWidth={1.4} />
              <rect x={6.8} y={-4.5} width={10.5} height={8} rx={1.4} fill="rgba(225,240,248,0.18)" stroke="#3D3731" strokeWidth={1.4} />
              <line x1={4.0} y1={-1} x2={6.8} y2={-1} stroke="#3D3731" strokeWidth={1.3} />
              <line x1={-6.5} y1={-1} x2={-17} y2={0} stroke="#3D3731" strokeWidth={1.2} />
            </g>
          )}

          {/* Nose bridge & tip */}
          <path
            d="M 6 -2 L 9.5 6.5 L 5.5 7.5"
            fill="none"
            stroke={baseTheme.skinShadow}
            strokeWidth={1.45}
            strokeLinecap="round"
            strokeLinejoin="round"
          />

          {/* Moustache (Math Teacher / Driver / Customer) */}
          {baseTheme.hasMoustache && (
            <path
              d={`M -1 ${11 + activeJawDrop * 0.25} Q 6 ${8.5 + activeJawDrop * 0.25} 13 ${11 + activeJawDrop * 0.25}`}
              stroke="#24201F"
              strokeWidth={2.7}
              strokeLinecap="round"
              fill="none"
            />
          )}

          {/* Clipped Multi-Layer Bengali Viseme Mouth Cavity */}
          <g transform={`translate(5.5, ${14.5 + activeJawDrop * 0.58})`}>
            <ClippedVisemeMouth
              clipId={mouthClipId}
              viseme={viseme}
              jawOpen={jawOpen}
              lipWidth={lipWidth}
              expression={expression}
            />
          </g>
        </g>

        {/* FRONT ARM (Shoulder -> Elbow -> Wrist -> Anatomical Hand + Bangles / Wristwatch / Blister) */}
        <g transform={`translate(${baseTheme.shoulderWidth * 0.34}, ${shoulderY + 8}) rotate(${frontUpperDeg})`}>
          <line x1={0} y1={0} x2={0} y2={30} stroke={shirtColor} strokeWidth={12} strokeLinecap="round" />
          <line x1={0} y1={0} x2={0} y2={16} stroke={shirtTrim} strokeWidth={12.5} strokeLinecap="butt" />
          <g transform={`translate(0, 30) rotate(${frontForeDeg})`}>
            <line x1={0} y1={0} x2={0} y2={26} stroke={baseTheme.skin} strokeWidth={8.8} strokeLinecap="round" />
            {/* Rehana's glass bangles (চুড়ি) */}
            {baseTheme.isSari && (
              <g transform="translate(0, 21)">
                <line x1={-4.8} y1={0} x2={4.8} y2={0} stroke="#A33434" strokeWidth={1.8} />
                <line x1={-4.8} y1={2.4} x2={4.8} y2={2.4} stroke="#2E6F4E" strokeWidth={1.8} />
              </g>
            )}
            {/* Teacher's wristwatch */}
            {characterId === 'teacher' && (
              <rect x={-4.8} y={20} width={9.6} height={3.2} rx={1} fill="#363B40" />
            )}
            <g transform="translate(0, 26)">
              <AnatomicalHand
                skin={baseTheme.skin}
                skinShadow={baseTheme.skinShadow}
                gesture={rightHand}
                isRight={true}
                blisterState={isMithu ? blisterState : 'NONE'}
              />
            </g>
          </g>
        </g>
      </g>
    </g>
  );
};

/** Strictly First-Person Narrator ("আমি") Foreground POV Hands — NEVER renders a 3rd-person body/face! */
export const NarratorPovHands: React.FC<{
  gesture: 'NONE' | 'WALK_BESIDE' | 'RECEIVE_NOTEBOOK' | 'WRITE_BENCH' | 'POINT_LEDGER';
  frame: number;
}> = ({gesture, frame}) => {
  if (gesture === 'NONE') return null;
  const sway = Math.sin(frame * 0.14) * 5;
  return (
    <g transform={`translate(0, ${sway})`}>
      {gesture === 'RECEIVE_NOTEBOOK' && (
        <g transform="translate(420, 930)">
          <path d="M -110 170 L -30 15 Q -12 -10 18 4 L 40 30 L -30 170 Z" fill="#C48C63" stroke="#9B6743" strokeWidth={2.5} />
          <rect x={-20} y={-45} width={150} height={110} rx={6} fill="#F5F0E3" stroke="#6D5A46" strokeWidth={2.5} transform="rotate(-8)" />
        </g>
      )}
      {gesture === 'WRITE_BENCH' && (
        <g transform="translate(340, 965)">
          <rect x={-140} y={-25} width={240} height={140} rx={5} fill="#F4EFE1" stroke="#7E6B56" strokeWidth={2} />
          <path d="M 80 130 L 35 10 Q 25 -8 45 -12 L 70 8 L 135 130 Z" fill="#C48C63" stroke="#9B6743" strokeWidth={2.2} />
        </g>
      )}
      {gesture === 'POINT_LEDGER' && (
        <g transform="translate(520, 955)">
          <path d="M -80 140 L 10 5 Q 22 -12 36 2 L -20 140 Z" fill="#C48C63" stroke="#9B6743" strokeWidth={2.2} />
        </g>
      )}
      {gesture === 'WALK_BESIDE' && (
        <g transform={`translate(${200 + Math.sin(frame * 0.24) * 10}, ${1080 + Math.cos(frame * 0.24) * 6})`}>
          {/* Narrator's forearm entering from lower-left: shirt sleeve, cuff, hand — reads clearly as POV */}
          <path d="M -150 20 L -40 -150 L 25 -118 L -60 20 Z" fill="#DCE4EA" stroke="#9FB0BD" strokeWidth={2.5} strokeLinejoin="round" />
          <path d="M -46 -142 L 22 -108 L 30 -124 L -36 -158 Z" fill="#C9D4DC" stroke="#9FB0BD" strokeWidth={2} />
          <path d="M -34 -160 Q -20 -196 8 -200 Q 30 -198 36 -176 Q 38 -150 26 -128 Z" fill="#C48C63" stroke="#9B6743" strokeWidth={2.2} />
          <path d="M 30 -170 Q 46 -176 44 -160 Q 40 -150 30 -148" fill="#C48C63" stroke="#9B6743" strokeWidth={2} />
        </g>
      )}
    </g>
  );
};
