import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {
  DURATION_IN_FRAMES,
  FPS,
  HEIGHT,
  MOOD_PALETTES,
  WIDTH,
  clamp01,
  easeInOutCubic,
  lerp,
  svgId,
} from './config/constants';
import {
  SanitizedDialogueSpan,
  SanitizedShotSpan,
  SanitizedVisemeCue,
  ShotChoreography,
  VisemeShape,
} from './types/schema';
import {SHOT_CHOREOGRAPHIES} from './data/shots.choreography';
import timelineData from './data/timeline.sanitized.json';
import lipsyncData from './data/lipsync.sanitized.json';
import {LocationStage} from './environments/Locations';
import {CharacterRig, NarratorPovHands} from './rigs/CharacterRig';
import {StoryInsertOverlay} from './props/StoryPropsAndInserts';
import {DialogueBubbleOverlay} from './components/DialogueBubbleOverlay';

export interface MainFilmProps {
  titleBn?: string;
  titleEndFrame?: number;
  dialogueByClause?: Record<string, string>;
  insertLines?: Record<string, string[]>;
}

const SHOTS = timelineData.shots as unknown as SanitizedShotSpan[];
const DIALOGUE_SPANS = timelineData.dialogueSpans as unknown as SanitizedDialogueSpan[];
const VISEME_CUES = lipsyncData.cues as unknown as SanitizedVisemeCue[];

function findActiveShot(frame: number): SanitizedShotSpan {
  let lo = 0;
  let hi = SHOTS.length - 1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    const sh = SHOTS[mid];
    if (frame < sh.startFrame) {
      hi = mid - 1;
    } else if (frame >= sh.endFrame) {
      lo = mid + 1;
    } else {
      return sh;
    }
  }
  return SHOTS[Math.min(SHOTS.length - 1, Math.max(0, lo))];
}

export const MainFilm: React.FC<MainFilmProps> = ({
  titleBn = '',
  titleEndFrame = 105,
  dialogueByClause = {},
  insertLines = {},
}) => {
  const frame = useCurrentFrame();

  // Pre-index viseme cues by speakerId for fast binary lookup per frame
  const cuesBySpeaker = useMemo(() => {
    const map: Record<string, SanitizedVisemeCue[]> = {};
    for (const c of VISEME_CUES) {
      if (!map[c.speakerId]) map[c.speakerId] = [];
      map[c.speakerId].push(c);
    }
    return map;
  }, []);

  const activeShot = findActiveShot(frame);
  const baseChoreo: ShotChoreography =
    SHOT_CHOREOGRAPHIES[activeShot.shotId] || SHOT_CHOREOGRAPHIES.SHOT_001;

  // Dynamic 3-beat Opening Hook progression inside SHOT_001 (Playbook 86):
  // Beat 1A [0..108): Title & pre-dawn steam / school bell silhouette
  // Beat 1B [108..235): School gate 9:00 AM bell ringing & Mithu hurrying late
  // Beat 1C [235..end): Flashback reveal of Mithu pouring 60 cups of morning tea across the 3 kettles!
  let choreo: ShotChoreography = baseChoreo;
  let subStartFrame = activeShot.startFrame;
  let subEndFrame = activeShot.endFrame;

  if (activeShot.shotId === 'SHOT_001') {
    const b1 = Math.min(activeShot.endFrame - 24, Math.max(96, titleEndFrame + 4));
    const b2 = Math.min(activeShot.endFrame - 12, 235);
    if (frame < b1) {
      subStartFrame = 0;
      subEndFrame = b1;
      choreo = {
        ...baseChoreo,
        locationId: 'LOC_SCHOOL_EXT',
        mood: 'DAWN_4AM',
        bellRinging: true,
        camera: {startZoom: 1.08, endZoom: 1.15, startPanX: 0, endPanX: 18, startPanY: -12, endPanY: -20},
      };
    } else if (frame < b2) {
      subStartFrame = b1;
      subEndFrame = b2;
    } else {
      subStartFrame = b2;
      subEndFrame = activeShot.endFrame;
      choreo = {
        shotId: 'SHOT_001_HOOK_TEA',
        sequenceId: 'SEQ_01',
        locationId: 'LOC_TEA_STALL',
        mood: 'DAWN_4AM',
        teaSteamIntensity: 1.0,
        camera: {startZoom: 1.12, endZoom: 1.2, startPanX: -35, endPanX: -5, startPanY: -4, endPanY: -12},
        actors: [
          {
            characterId: 'mithu',
            x: 745,
            y: 758,
            facing: 'LEFT',
            pose: 'STAND_STALL_WORK',
            expression: 'TIRED_DETERMINED',
            rightHand: 'POUR_TEA',
            mithuCostume: 'STALL_WORK',
          },
          {
            characterId: 'customer',
            x: 465,
            y: 830,
            facing: 'RIGHT',
            pose: 'SIT_BENCH',
            expression: 'NEUTRAL',
            rightHand: 'HOLD_CUP_DRINK',
          },
        ],
      };
    }
  }

  // Multi-beat camera & focus progression for long dramatic holds (>= 14s, Playbook 79)
  const localSpan = Math.max(1, subEndFrame - subStartFrame);
  const rawProgress = clamp01((frame - subStartFrame) / localSpan);
  const easedProgress = easeInOutCubic(rawProgress);
  const longBeatBoost =
    localSpan >= 14 * FPS && rawProgress > 0.52
      ? easeInOutCubic((rawProgress - 0.52) / 0.48) * 0.06
      : 0;

  const camZoom = lerp(choreo.camera.startZoom, choreo.camera.endZoom, easedProgress) + longBeatBoost;
  const camPanX = lerp(choreo.camera.startPanX, choreo.camera.endPanX, easedProgress);
  const camPanY = lerp(choreo.camera.startPanY, choreo.camera.endPanY, easedProgress);

  const lookupSpeakerViseme = (speakerId: string): {shape: VisemeShape; jawOpen: number; lipWidth: number} => {
    const list = cuesBySpeaker[speakerId];
    if (!list || list.length === 0) {
      return {shape: 'REST', jawOpen: 0, lipWidth: 1};
    }
    let lo = 0;
    let hi = list.length - 1;
    while (lo <= hi) {
      const mid = (lo + hi) >> 1;
      const c = list[mid];
      if (frame < c.startFrame) {
        hi = mid - 1;
      } else if (frame >= c.endFrame) {
        lo = mid + 1;
      } else {
        return {shape: c.shape, jawOpen: c.jawOpen, lipWidth: c.lipWidth};
      }
    }
    return {shape: 'REST', jawOpen: 0, lipWidth: 1};
  };

  // Active direct-dialogue span for speech bubble rendering (ONLY mode === 'DIALOGUE')
  const activeDialogue = DIALOGUE_SPANS.find(
    (d) => d.mode === 'DIALOGUE' && frame >= d.startFrame && frame < d.endFrame
  );

  // Resolve actor screen positions, cinema scale (1.66x human proportion) & speech bubble anchoring
  const CHARACTER_CINEMA_SCALE = 1.66;
  const resolvedActors = choreo.actors.map((act) => {
    const curX = act.endX !== undefined ? lerp(act.x, act.endX, easedProgress) : act.x;
    const speed = act.endX !== undefined ? Math.abs(act.endX - act.x) / localSpan : 0;
    const vis = lookupSpeakerViseme(act.characterId);
    const effScale = (act.scale ?? 1.0) * CHARACTER_CINEMA_SCALE;
    // In LOC_MEETING_ROOM, seat characters behind the mahogany conference table (y ~ 825) so upper torsos rise cleanly above tabletop (y=673)
    const effY =
      choreo.locationId === 'LOC_MEETING_ROOM' && act.pose.startsWith('SIT')
        ? Math.max(act.y, 825)
        : choreo.locationId === 'LOC_TEA_STALL'
        ? Math.max(act.y, 828)
        : act.y;
    return {
      ...act,
      curX,
      effY,
      effScale,
      speed,
      vis,
    };
  });

  // Compute screen-space anchor for active speaker's speech bubble
  let bubbleAnchorX = WIDTH * 0.5;
  let bubbleAnchorY = HEIGHT * 0.3;
  if (activeDialogue) {
    const speakerActor = resolvedActors.find((a) => a.characterId === activeDialogue.speakerId);
    if (speakerActor) {
      const headWorldX = speakerActor.curX + camPanX;
      const headWorldY = speakerActor.effY - 182 * speakerActor.effScale + camPanY;
      bubbleAnchorX = WIDTH * 0.5 + (headWorldX - WIDTH * 0.5) * camZoom;
      bubbleAnchorY = HEIGHT * 0.5 + (headWorldY - HEIGHT * 0.5) * camZoom;
    }
  }

  const dialogueText = activeDialogue ? dialogueByClause[activeDialogue.clauseId] || '' : '';
  const dialogueFade = activeDialogue
    ? Math.min(
        clamp01((frame - activeDialogue.startFrame + 1) / 3),
        clamp01((activeDialogue.endFrame - frame) / 3)
      )
    : 0;

  // Progressive 4-row reveal on SHOT_050 personal expense ledger
  let effectiveInsertLines = insertLines;
  if (activeShot.shotId === 'SHOT_050' && insertLines.LEDGER_4ROWS) {
    const visibleRows = Math.max(1, Math.min(4, Math.floor(rawProgress * 4.4) + 1));
    effectiveInsertLines = {
      ...insertLines,
      LEDGER_4ROWS: insertLines.LEDGER_4ROWS.slice(0, visibleRows),
    };
  }

  const pal = MOOD_PALETTES[choreo.mood];
  const vignetteGradId = svgId(activeShot.shotId, 'vignette');

  // Subtle filmic fade-in on frame 0..16 and gentle closing fade on final 20 frames
  const globalFadeBlack =
    frame < 16
      ? 1 - frame / 16
      : frame > DURATION_IN_FRAMES - 20
      ? (frame - (DURATION_IN_FRAMES - 20)) / 20
      : 0;

  // Title card visibility during spoken L001 [4 .. titleEndFrame]
  const showTitleCard = Boolean(titleBn) && frame >= 4 && frame <= titleEndFrame + 6;
  const titleOpacity = showTitleCard
    ? Math.min(clamp01((frame - 4) / 10), clamp01((titleEndFrame + 6 - frame) / 10))
    : 0;

  return (
    <AbsoluteFill style={{backgroundColor: '#0E1218', overflow: 'hidden'}}>
      <svg
        width={WIDTH}
        height={HEIGHT}
        viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
        xmlns="http://www.w3.org/2000/svg"
      >
        <defs>
          <radialGradient id={vignetteGradId} cx="50%" cy="50%" r="72%">
            <stop offset="62%" stopColor="#000000" stopOpacity={0} />
            <stop offset="100%" stopColor="#07090D" stopOpacity={pal.vignetteOpacity} />
          </radialGradient>
        </defs>

        {/* CAMERA RIG TRANSFORM AROUND STAGE CENTER (960, 540) */}
        <g
          transform={`translate(${WIDTH / 2}, ${HEIGHT / 2}) scale(${camZoom}) translate(${
            -WIDTH / 2 + camPanX
          }, ${-HEIGHT / 2 + camPanY})`}
        >
          {/* Multi-Plane 2.5D Environment Stage */}
          <LocationStage
            scopeId={choreo.shotId}
            locationId={choreo.locationId}
            mood={choreo.mood}
            frame={frame}
            parallaxX={camPanX * 0.25}
            parallaxY={camPanY * 0.2}
            bellRinging={choreo.bellRinging}
            teaSteamIntensity={choreo.teaSteamIntensity}
            busPresent={choreo.busPresent}
            rickshawPresent={choreo.rickshawPresent}
            headmasterGlassesOnDesk={choreo.headmasterGlassesOnDesk}
            blackboardMode={choreo.blackboardMode}
          />

          {/* Depth-sorted Character Rigs */}
          {[...resolvedActors]
            .sort((a, b) => a.effY - b.effY)
            .map((act, idx) => (
              <CharacterRig
                key={`${act.characterId}_${idx}`}
                scopeId={`${choreo.shotId}_${idx}`}
                characterId={act.characterId}
                x={act.curX}
                y={act.effY}
                scale={act.effScale}
                facing={act.facing}
                view={act.view}
                pose={act.pose}
                expression={act.expression}
                viseme={act.vis.shape}
                jawOpen={act.vis.jawOpen}
                lipWidth={act.vis.lipWidth}
                frame={frame}
                leftHand={act.leftHand}
                rightHand={act.rightHand}
                gazeTargetX={act.gazeTargetX}
                gazeTargetY={act.gazeTargetY}
                mithuCostume={act.mithuCostume}
                footwear={act.footwear}
                blisterState={act.blisterState}
                glassesOn={act.glassesOn}
                locomotionSpeed={act.speed}
              />
            ))}

          {/* Multiplane Foreground Conference Table Overlay for LOC_MEETING_ROOM */}
          {choreo.locationId === 'LOC_MEETING_ROOM' && (
            <g transform={`translate(${960 + camPanX * 0.25}, ${735 + camPanY * 0.2})`}>
              <polygon
                points="-490,-52 490,-52 540,-14 -540,-14"
                fill="#5B3D28"
                stroke="#3B2618"
                strokeWidth={3}
              />
              <polygon points="-520,-14 520,-14 520,12 -520,12" fill="#472F1E" />
              {/* Solid wooden front modesty panel & table legs hiding seated knees */}
              <rect x={-465} y={12} width={930} height={115} fill="#4D3320" stroke="#382416" strokeWidth={2} />
              <rect x={-495} y={12} width={26} height={145} fill="#3D2819" />
              <rect x={469} y={12} width={26} height={145} fill="#3D2819" />
              {/* Green baize runner + Mithu's Math Notebook on conference table */}
              <polygon points="-310,-46 310,-46 330,-20 -330,-20" fill="#2B4E42" />
              <path
                d="M -60 -42 L 0 -37 L 60 -42 L 68 -26 L -68 -26 Z"
                fill="#F4EFE2"
                stroke="#5B6773"
                strokeWidth={1.8}
              />
              {/* Shot 59 Continuity Lock: Headmaster's removed rectangular spectacles resting clearly on table! */}
              {choreo.headmasterGlassesOnDesk && (
                <g transform="translate(115, -34) scale(1.25)">
                  <rect
                    x={-16}
                    y={-4}
                    width={14}
                    height={8}
                    rx={1.5}
                    fill="rgba(225,240,248,0.35)"
                    stroke="#231F1B"
                    strokeWidth={1.8}
                  />
                  <rect
                    x={2}
                    y={-4}
                    width={14}
                    height={8}
                    rx={1.5}
                    fill="rgba(225,240,248,0.35)"
                    stroke="#231F1B"
                    strokeWidth={1.8}
                  />
                  <line x1={-2} y1={0} x2={2} y2={0} stroke="#231F1B" strokeWidth={1.6} />
                </g>
              )}
            </g>
          )}
        </g>

        {/* First-Person Narrator ("আমি") Foreground POV Hands */}
        {choreo.pov?.visible && (
          <NarratorPovHands gesture={choreo.pov.gesture} frame={frame} />
        )}

        {/* Story-Critical Close-Up / Picture-in-Picture Insert Cards */}
        {choreo.insertCard && choreo.insertCard !== 'NONE' && (
          <StoryInsertOverlay
            insertType={choreo.insertCard}
            placement={choreo.insertPlacement}
            frame={frame}
            protectedLines={effectiveInsertLines}
          />
        )}

        {/* Safe-Area-Clamped Bengali Direct-Dialogue Speech Bubble */}
        {activeDialogue && dialogueText && (
          <DialogueBubbleOverlay
            speakerId={activeDialogue.speakerId}
            speakerLabelBn=""
            text={dialogueText}
            anchorX={bubbleAnchorX}
            anchorY={bubbleAnchorY}
            opacity={dialogueFade}
            progress={
              activeDialogue
                ? (frame - activeDialogue.startFrame) /
                  Math.max(1, activeDialogue.endFrame - activeDialogue.startFrame)
                : 0
            }
          />
        )}

        {/* Opening Spoken Title Card Overlay (frames 4 .. titleEndFrame) */}
        {showTitleCard && (
          <g opacity={titleOpacity}>
            <rect
              x={230}
              y={745}
              width={1460}
              height={175}
              rx={20}
              fill="rgba(16, 23, 34, 0.84)"
              stroke="#D8B36A"
              strokeWidth={3}
            />
            <text
              x={960}
              y={848}
              textAnchor="middle"
              fill="#FAF3E3"
              fontSize={44}
              fontWeight={800}
              fontFamily="'Noto Sans Bengali', 'Hind Siliguri', sans-serif"
            >
              {titleBn}
            </text>
          </g>
        )}

        {/* Filmic Atmospheric Vignette */}
        <rect
          x={0}
          y={0}
          width={WIDTH}
          height={HEIGHT}
          fill={`url(#${vignetteGradId})`}
          pointerEvents="none"
        />

        {/* Global Opening/Closing Fade */}
        {globalFadeBlack > 0.005 && (
          <rect
            x={0}
            y={0}
            width={WIDTH}
            height={HEIGHT}
            fill="#07090D"
            opacity={clamp01(globalFadeBlack)}
            pointerEvents="none"
          />
        )}
      </svg>
    </AbsoluteFill>
  );
};
