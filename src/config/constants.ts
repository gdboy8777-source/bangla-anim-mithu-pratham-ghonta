export const FPS = 24 as const;
export const WIDTH = 1920 as const;
export const HEIGHT = 1080 as const;
export const DURATION_IN_FRAMES = 21288 as const;
export const AUDIO_DURATION_SECONDS = 886.99 as const;

export function clamp01(v: number): number {
  return v < 0 ? 0 : v > 1 ? 1 : v;
}

export function clamp(v: number, lo: number, hi: number): number {
  return v < lo ? lo : v > hi ? hi : v;
}

export function lerp(a: number, b: number, t: number): number {
  return a + (b - a) * clamp01(t);
}

export function easeInOutCubic(t: number): number {
  const x = clamp01(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}

export function easeOutCubic(t: number): number {
  const x = clamp01(t);
  return 1 - Math.pow(1 - x, 3);
}

export function easeOutBack(t: number): number {
  const x = clamp01(t);
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}

/** Deterministic seeded PRNG (Mulberry32) — zero Math.random() calls */
export function seededUnit(seed: number): number {
  let t = (seed + 0x6d2b79f5) | 0;
  t = Math.imul(t ^ (t >>> 15), t | 1);
  t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}

export function hashString(s: string): number {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619) >>> 0;
  }
  return h;
}

/** Deterministic smooth 1D fractional Brownian motion for steam, foliage, subtle hand tremor */
export function smoothWave(frame: number, freq: number, seedOffset: number): number {
  const p1 = seedOffset * 1.37;
  const p2 = seedOffset * 2.91;
  return (
    0.62 * Math.sin(frame * freq + p1) +
    0.26 * Math.sin(frame * freq * 1.93 + p2) +
    0.12 * Math.cos(frame * freq * 3.17 + p1 * 0.5)
  );
}

/** Scoped SVG defs ID helper preventing duplicate IDs across mounted SVG trees */
export function svgId(scope: string, localName: string): string {
  return `id_${scope.replace(/[^a-zA-Z0-9_]/g, '_')}_${localName}`;
}

export type LightingMood =
  | 'DAWN_4AM'
  | 'MORNING_MARKET'
  | 'SCHOOL_MORNING'
  | 'NIGHT_STUDY'
  | 'FEVER_MONSOON'
  | 'OFFICE_GRAVITY'
  | 'GOLDEN_RESOLUTION';

export interface MoodPalette {
  skyTop: string;
  skyBottom: string;
  hazeColor: string;
  hazeOpacity: number;
  groundMain: string;
  groundShadow: string;
  wallMain: string;
  wallTrim: string;
  keyLightColor: string;
  keyLightOpacity: number;
  rimLightColor: string;
  vignetteOpacity: number;
  ambientTint: string;
  ambientOpacity: number;
}

export const MOOD_PALETTES: Record<LightingMood, MoodPalette> = {
  DAWN_4AM: {
    skyTop: '#131C2B',
    skyBottom: '#2A3B56',
    hazeColor: '#5B7499',
    hazeOpacity: 0.24,
    groundMain: '#333944',
    groundShadow: '#1B2029',
    wallMain: '#464E5C',
    wallTrim: '#2D3542',
    keyLightColor: '#F59B42',
    keyLightOpacity: 0.34,
    rimLightColor: '#FFCA7A',
    vignetteOpacity: 0.38,
    ambientTint: '#1C2B45',
    ambientOpacity: 0.22,
  },
  MORNING_MARKET: {
    skyTop: '#C2D5E3',
    skyBottom: '#EAE3D3',
    hazeColor: '#F3E5CA',
    hazeOpacity: 0.2,
    groundMain: '#B9A68B',
    groundShadow: '#7D6D58',
    wallMain: '#D8CCB8',
    wallTrim: '#7E5E45',
    keyLightColor: '#FFF1D0',
    keyLightOpacity: 0.22,
    rimLightColor: '#FFE4A8',
    vignetteOpacity: 0.2,
    ambientTint: '#E5CFA8',
    ambientOpacity: 0.08,
  },
  SCHOOL_MORNING: {
    skyTop: '#BDD4E6',
    skyBottom: '#EDF2F5',
    hazeColor: '#FFFFFF',
    hazeOpacity: 0.14,
    groundMain: '#C7BA9E',
    groundShadow: '#8A7E66',
    wallMain: '#EAE1CE',
    wallTrim: '#8C6D4F',
    keyLightColor: '#FFF7DF',
    keyLightOpacity: 0.24,
    rimLightColor: '#FFF0C2',
    vignetteOpacity: 0.18,
    ambientTint: '#F2EBD9',
    ambientOpacity: 0.06,
  },
  NIGHT_STUDY: {
    skyTop: '#0E1420',
    skyBottom: '#1B2436',
    hazeColor: '#2B3852',
    hazeOpacity: 0.18,
    groundMain: '#2A2623',
    groundShadow: '#151312',
    wallMain: '#383430',
    wallTrim: '#24201D',
    keyLightColor: '#F6A94B',
    keyLightOpacity: 0.42,
    rimLightColor: '#FFD68A',
    vignetteOpacity: 0.44,
    ambientTint: '#141B2B',
    ambientOpacity: 0.26,
  },
  FEVER_MONSOON: {
    skyTop: '#7E8D99',
    skyBottom: '#B7C0C4',
    hazeColor: '#CBD2D6',
    hazeOpacity: 0.26,
    groundMain: '#8E887B',
    groundShadow: '#59554C',
    wallMain: '#B8B2A4',
    wallTrim: '#696256',
    keyLightColor: '#DCE3E8',
    keyLightOpacity: 0.16,
    rimLightColor: '#E8EEF2',
    vignetteOpacity: 0.3,
    ambientTint: '#6A7B8A',
    ambientOpacity: 0.14,
  },
  OFFICE_GRAVITY: {
    skyTop: '#AEC1CE',
    skyBottom: '#DCE3E6',
    hazeColor: '#EAE6DC',
    hazeOpacity: 0.12,
    groundMain: '#8E7B66',
    groundShadow: '#544638',
    wallMain: '#DCD3C1',
    wallTrim: '#5C422E',
    keyLightColor: '#F7EFE0',
    keyLightOpacity: 0.2,
    rimLightColor: '#EFE4CE',
    vignetteOpacity: 0.28,
    ambientTint: '#7A6D5D',
    ambientOpacity: 0.09,
  },
  GOLDEN_RESOLUTION: {
    skyTop: '#B9D3E6',
    skyBottom: '#FBE5C2',
    hazeColor: '#FFE8BE',
    hazeOpacity: 0.24,
    groundMain: '#CBB898',
    groundShadow: '#8B795E',
    wallMain: '#EFE5D1',
    wallTrim: '#8A6847',
    keyLightColor: '#FFE3A3',
    keyLightOpacity: 0.3,
    rimLightColor: '#FFF0B8',
    vignetteOpacity: 0.17,
    ambientTint: '#F7C97E',
    ambientOpacity: 0.1,
  },
};
