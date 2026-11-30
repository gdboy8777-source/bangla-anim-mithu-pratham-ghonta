import {LightingMood} from '../config/constants';

export type LocationId =
  | 'LOC_SCHOOL_EXT'
  | 'LOC_CLASSROOM'
  | 'LOC_TEA_STALL'
  | 'LOC_BUS_STAND_MARKET'
  | 'LOC_MITHU_HOME'
  | 'LOC_MEETING_ROOM'
  | 'LOC_HASHEM_GROCERY';

export type CharacterId =
  | 'mithu'
  | 'rehana'
  | 'mou'
  | 'teacher'
  | 'head_teacher'
  | 'second_teacher'
  | 'naim'
  | 'hashem'
  | 'suman'
  | 'customer'
  | 'narrator_mother'
  | 'bus_driver'
  | 'rickshaw_puller'
  | 'student_a'
  | 'student_b';

export type VisemeShape =
  | 'REST'
  | 'CLOSED_MBP'
  | 'OPEN_A_AA'
  | 'WIDE_I_EE'
  | 'MID_E'
  | 'ROUND_O_U'
  | 'FV'
  | 'TONGUE_ALVEOLAR';

export type ExpressionId =
  | 'NEUTRAL'
  | 'TIRED_DETERMINED'
  | 'ATTENTIVE_CALC'
  | 'GENTLE_SMILE'
  | 'QUIET_HURT'
  | 'WORRIED_FEVER'
  | 'DIGNIFIED_GRIEF'
  | 'SURPRISED_RESPECT'
  | 'STERN_TEACHER'
  | 'EMPATHETIC_WARM'
  | 'PROUD_RELIEF'
  | 'HESITANT_SHY';

export type PoseMode =
  | 'STAND'
  | 'WALK'
  | 'HURRY_WALK'
  | 'SIT_BENCH'
  | 'SIT_CHAIR'
  | 'SIT_FLOOR_STUDY'
  | 'STAND_STALL_WORK'
  | 'CROUCH_WASH'
  | 'LIE_KANTHA_FEVER';

export type HandGesture =
  | 'RELAXED'
  | 'HOLD_STRAP'
  | 'PINCH_PEN_WRITE'
  | 'HOLD_KETTLE'
  | 'POUR_TEA'
  | 'OFFER_CUP'
  | 'HOLD_CUP_DRINK'
  | 'HOLD_NOTEBOOK'
  | 'WIPE_COUNTER'
  | 'POINT_BLACKBOARD'
  | 'FOLDED_TABLE'
  | 'BLESS_HEAD'
  | 'ADJUST_GLASSES';

export type FacingDir = 'LEFT' | 'RIGHT';
export type ViewAngle = 'FRONT' | 'THREE_QUARTER' | 'PROFILE';

export type MithuCostume = 'SCHOOL_CLASS6' | 'SCHOOL_CLASS7' | 'STALL_WORK';
export type FootwearState = 'SANDALS_WORN' | 'SHOES_LACED' | 'SANDALS_NEW_150TK' | 'BAREFOOT_INDOOR';
export type HandBlisterState = 'NONE' | 'FRESH_BLISTER' | 'HEALED_SCAR';

export type InsertCardType =
  | 'NONE'
  | 'ATTENDANCE_RED_LATE'
  | 'ATTENDANCE_ABSENT_STREAK'
  | 'ATTENDANCE_BLACK_PRESENT'
  | 'BLACKBOARD_MENTAL_MATH'
  | 'CLOCK_4AM'
  | 'CLOCK_855AM'
  | 'CLOCK_900AM'
  | 'SHOP_CREDIT_LEDGER'
  | 'ESSAY_NOTEBOOK_DREAM'
  | 'HALF_YEARLY_REPORT_92'
  | 'SOLVED_HOMEWORK_PAGES'
  | 'PERSONAL_EXPENSE_LEDGER_4ROWS'
  | 'HEADMASTER_GLASSES_ON_TABLE'
  | 'LACED_SCHOOL_SHOES_CLOSEUP'
  | 'BLISTER_FRESH_CLOSEUP'
  | 'BLISTER_SCAR_CLOSEUP'
  | 'FINAL_RESULT_96_THIRD'
  | 'CLASS7_UPDATED_LEDGER_HEADINGS'
  | 'REHANA_NEW_SANDALS_CLOSEUP'
  | 'LEDGER_FIRST_PAGE_PROMISE';

export interface ActorPlacement {
  characterId: CharacterId;
  /** Stage X in [180..1740] on 1920-wide stage */
  x: number;
  /** Optional X at end of shot for smooth locomotion */
  endX?: number;
  /** Ground/seat Y anchor in stage coordinates */
  y: number;
  scale?: number;
  facing: FacingDir;
  view?: ViewAngle;
  pose: PoseMode;
  expression: ExpressionId;
  leftHand?: HandGesture;
  rightHand?: HandGesture;
  gazeTargetX?: number;
  gazeTargetY?: number;
  mithuCostume?: MithuCostume;
  footwear?: FootwearState;
  blisterState?: HandBlisterState;
  glassesOn?: boolean;
  layer?: 'BG' | 'MID' | 'FG';
}

export interface CameraSpec {
  startZoom: number;
  endZoom: number;
  startPanX: number;
  endPanX: number;
  startPanY: number;
  endPanY: number;
}

export interface PovActionSpec {
  visible: boolean;
  gesture: 'NONE' | 'WALK_BESIDE' | 'RECEIVE_NOTEBOOK' | 'WRITE_BENCH' | 'POINT_LEDGER';
}

export interface ShotChoreography {
  shotId: string;
  sequenceId: string;
  locationId: LocationId;
  mood: LightingMood;
  camera: CameraSpec;
  actors: ActorPlacement[];
  pov?: PovActionSpec;
  insertCard?: InsertCardType;
  insertPlacement?: 'FULL_INSERT' | 'PICTURE_IN_PICTURE_RIGHT' | 'PICTURE_IN_PICTURE_LEFT';
  bellRinging?: boolean;
  teaSteamIntensity?: number;
  busPresent?: boolean;
  rickshawPresent?: boolean;
  headmasterGlassesOnDesk?: boolean;
  blackboardMode?: 'NONE' | 'DATE_AND_ROLL' | 'MENTAL_MATH_250X5' | 'ESSAY_PROMPT' | 'ALGEBRA_CLASS7';
}

export interface SanitizedVisemeCue {
  id: string;
  speakerId: string;
  clauseId: string;
  startFrame: number;
  endFrame: number;
  shape: VisemeShape;
  jawOpen: number;
  lipWidth: number;
}

export interface SanitizedDialogueSpan {
  id: string;
  clauseId: string;
  lineId: string;
  speakerId: string;
  mode: string;
  requiresLipSync: boolean;
  startFrame: number;
  endFrame: number;
}

export interface SanitizedShotSpan {
  id: string;
  shotId: string;
  sequenceId: string;
  locationId: LocationId;
  lineIds: string[];
  startFrame: number;
  endFrame: number;
  durationFrames: number;
  activeDialogueSpeakers: string[];
}
