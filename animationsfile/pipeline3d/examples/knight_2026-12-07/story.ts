import {K, K3, clamp, lerp, lerp3, EASE, PI, V3} from './lib';
import {FLOOR} from './World';
import LINES from './lines_f.json';
import DURJ from './dur.json';

export const FPS = 30;
export const DUR: number = (DURJ as any).frames;
const LF = LINES as unknown as [number, number, string][];
export const s = (i: number) => LF[i][0];
export const e = (i: number) => LF[i][1];

// ---------------- places ----------------
export const DOOR_Z = 2.7;
export const TABLE: V3 = [1.0, FLOOR, -1.4];
export const STOVE: V3 = [-3.1, FLOOR, -2.9];
export const RUG: V3 = [-1.4, FLOOR, 0.7];
export const TIED: V3 = [-1.4, FLOOR + 0.02, 0.7];
export const HORSE0: V3 = [3.6, 0, 5.6];
export const SHERIFF_IN: V3 = [-0.5, FLOOR, 0.1];
export const THIEF_IN: V3 = [1.0, FLOOR, -2.15];
export const WIFE_STOVE: V3 = [-2.4, FLOOR, -2.0];

export const horseRide = (f: number) => clamp((f - (s(21) + (e(21) - s(21)) * 0.45)) / 60);
export const horsePos = (f: number): V3 => {
  const t = horseRide(f);
  return [lerp(HORSE0[0], 0.3, t), 0, lerp(HORSE0[2], 40, EASE.in(t) * 0.6 + t * 0.4)];
};

export const POS: Record<string, (f: number) => V3> = {
  sheriff: (f) => {
    if (f < s(1)) return [-1.0, 0, 5.4];
    if (f < s(16)) return SHERIFF_IN;
    if (f < s(17)) return [SHERIFF_IN[0] - 0.3 * clamp((f - s(16)) / 8), FLOOR, SHERIFF_IN[2] + 0.2 * clamp((f - s(16)) / 8)];
    if (f < s(24)) return [-0.6, FLOOR, 0.3];
    return [1.0, 0, 7.5];
  },
  wife: (f) => {
    if (f < s(4)) return [0.0, FLOOR, 2.1];
    if (f < s(17) + 20) return WIFE_STOVE;
    if (f < s(18)) return [lerp(WIFE_STOVE[0], -1.6, clamp((f - s(17) - 20) / 10)), FLOOR, lerp(WIFE_STOVE[2], -0.9, clamp((f - s(17) - 20) / 10))];
    if (f < s(21) + (e(21) - s(21)) * 0.45) return [-1.6, FLOOR, -0.9];
    return [horsePos(f)[0] - 0.25, 1.0, horsePos(f)[2] - 0.35];
  },
  thief: (f) => {
    if (f < s(16)) return THIEF_IN;
    if (f < s(17)) return lerp3(THIEF_IN, [0.3, FLOOR, -0.6], EASE.out(clamp((f - s(16)) / 8)));
    if (f < s(20)) return [0.3, FLOOR, -0.6];
    if (f < s(21) + (e(21) - s(21)) * 0.45) return [0.9, FLOOR, -0.2];
    return [horsePos(f)[0] + 0.2, 1.05, horsePos(f)[2] + 0.2];
  },
  boy1: (f) => (f < s(6) ? [lerp(-3.5, 0.1, clamp((f - s(5)) / (s(6) - s(5)))), 0, lerp(11.5, 4.2, clamp((f - s(5)) / (s(6) - s(5))))] : [-0.35, 0, 3.6]),
  boy2: (f) => (f < s(6) ? [lerp(-2.7, 0.9, clamp((f - s(5)) / (s(6) - s(5)))), 0, lerp(12.1, 4.6, clamp((f - s(5)) / (s(6) - s(5))))] : [0.45, 0, 3.8]),
  tied: () => TIED,
};
export const VIS: Record<string, [number, number][]> = {
  sheriff: [[0, 0]],
  wife: [[0, 0]],
  thief: [[0, 0]],
  boy1: [[0, 0]],
  boy2: [[0, 0]],
  tied: [[0, 0]],
};
// filled from vis.json (written by gen_vis below) — keeps sprite loads down
import VISJ from './vis.json';
Object.assign(VIS, VISJ as any);
export const visible = (n: string, f: number) => (VIS[n] || []).some(([a, b]) => f >= a && f < b);

// door: closed, ajar for the peek, open while they flee
export const door = (f: number) => {
  if (f < s(1)) return 0;
  if (f < s(4)) return 1.3; // wife stands in the open doorway
  if (f < s(6) - 10) return 0;
  if (f < s(7) + 20) return K(f, [[s(6) - 10, 0], [s(6) + 10, 1.25, 'out'], [s(7) + 20, 1.25]]);
  if (f < s(21)) return 0.12;
  return 1.4;
};
// revolver on the floor: slides from sheriff to the wife's feet
export const gunSlide = (f: number): {on: boolean; p: V3; spin: number} => {
  const a = s(17), b = s(17) + 20;
  if (f < a - 4 || f >= b + 6) return {on: false, p: [0, 0, 0], spin: 0};
  const t = EASE.out(clamp((f - (a - 4)) / (b - a + 4)));
  return {on: true, p: lerp3([SHERIFF_IN[0] - 0.1, FLOOR + 0.05, SHERIFF_IN[2] - 0.1], [-1.55, FLOOR + 0.05, -0.75], t), spin: t * 9};
};
export const chairTip = (f: number) => K(f, [[0, 0], [s(16) + 2, 0], [s(16) + 12, 1.3, 'in'], [s(16) + 16, 1.45, 'out']]);
export const cuffsOn = (f: number) => f < s(19) + 8;
export const steam = (f: number) => 1;

// ---------------- camera ----------------
export type Cam = {pos: V3; yaw: number; pitch: number; fov: number; roll: number};
export const lookYP = (p: V3, l: V3) => {
  const dx = l[0] - p[0], dy = l[1] - p[1], dz = l[2] - p[2];
  return {yaw: Math.atan2(dx, dz), pitch: Math.atan2(dy, Math.hypot(dx, dz))};
};
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({pos, ...lookYP(pos, look), fov, roll});
const kick = (f: number, f0: number, amp: number) => (f < f0 || f > f0 + 8 ? 0 : amp * (1 - (f - f0) / 8) * ((f - f0) % 2 === 0 ? 1 : -1));
const deg = (d: number) => (d * PI) / 180;
const tt = (f: number, a: number, b: number) => clamp((f - a) / (b - a));
const top = (c: V3, h: number, yaw: number, fov: number): Cam => ({pos: [c[0], c[1] + h, c[2]], yaw, pitch: -PI / 2 + 0.001, fov, roll: 0});

// heads (approx, sprite heights ~2 m at s=1)
const HEAD = (p: V3, k = 1): V3 => [p[0], p[1] + 1.72 * k, p[2]];
const SHOTS: string[] = [];

// eye-dive overlay amount (0..1) and centre — handled in Scene
export const pupil = (f: number) => {
  const a = e(3) - 10, b = s(4) + 12;
  if (f >= a && f < s(4)) return EASE.in(tt(f, a, s(4)));
  if (f >= s(4) && f < b) return 1 - EASE.out(tt(f, s(4), b));
  const c = s(22) - 4, d = s(22) + 14;
  if (f >= c && f < d) return f < s(22) + 4 ? EASE.in(tt(f, c, s(22) + 4)) : 1 - EASE.out(tt(f, s(22) + 4, d));
  return 0;
};

export function camAt(f: number): Cam {
  // L0 hook: low-angle frontal push-in on the sheriff outside at dusk
  if (f < s(1)) {
    const t = EASE.io(tt(f, 0, s(1)));
    return C(lerp3([-0.3, 0.3, 10.8], [-0.8, 0.45, 8.1], t), [-1.0, 1.45, 5.4], 48, deg(-3));
  }
  // L1 top-down rotating over the hogtied sheriff on the rug
  if (f < s(2)) {
    const t = tt(f, s(1), s(2));
    return top([TIED[0], FLOOR, TIED[2]], 2.5 - t * 0.25, deg(lerp(-20, 25, t)), 56);
  }
  // L2 whip-pan from the floor up to the doorway: the wife with his revolver
  if (f < s(3)) {
    const w = EASE.in(tt(f, s(2), s(2) + 7)), t = EASE.out(tt(f, s(2) + 7, s(3)));
    if (f < s(2) + 7) {
      const c = top([TIED[0], FLOOR, TIED[2]], 2.3, deg(25), 48);
      c.pitch += w * 1.3; c.yaw += w * 0.6;
      return c;
    }
    return C(lerp3([-0.4, 1.1, -0.2], [-0.25, 1.25, 0.25], t), [0.0, 1.7, 2.1], 40, deg(lerp(6, 2, t)));
  }
  // L3 "how does that even happen?" push into the tied sheriff's eye (memory dive)
  if (f < s(4)) {
    const t = EASE.in(tt(f, s(3), s(4)));
    const eye: V3 = [TIED[0] - 0.4, FLOOR + 0.08, TIED[2]];
    return C(lerp3([eye[0] + 0.15, eye[1] + 1.7, eye[2] + 0.3], [eye[0] + 0.02, eye[1] + 0.22, eye[2] + 0.035], t), eye, lerp(44, 22, t));
  }
  // L4 out of the pupil: crane down from over the spruce tops to the cabin, Bear Butte behind
  if (f < s(5)) {
    const t = EASE.io(tt(f, s(4), s(5)));
    return C(lerp3([6, 22, 30], [3.2, 3.2, 14], t), lerp3([0, 4, -40], [0, 2.4, 0], t), lerp(50, 44, t));
  }
  // L5 low side tracking at boot level beside the two boys, rising to their faces
  if (f < s(6)) {
    const t = tt(f, s(5), s(6));
    const b = POS.boy1(f);
    return C([b[0] - 2.3, lerp(0.25, 0.95, EASE.io(t)), b[2] - 0.6], [b[0] + 0.5, lerp(0.5, 1.15, EASE.io(t)), b[2] + 0.3], 48);
  }
  // L6 over-the-shoulder behind both boys at the door crack, accelerate through the gap
  if (f < s(7)) {
    const t = EASE.in(tt(f, s(6), s(7)));
    return C(lerp3([0.05, 2.1, 6.6], [0.05, 1.45, 1.6], t), [0.1, 1.0, -2], lerp(48, 54, t));
  }
  // L7 inside: high 3/4 wide easing out over the room (sheriff, thief at table, wife by stove)
  if (f < s(8)) {
    const t = EASE.out(tt(f, s(7), s(8)));
    return C(lerp3([0.3, 1.5, 1.7], [2.9, 2.5, 2.1], t), [0.25, 1.0, -1.6], lerp(60, 64, t));
  }
  // L8 low angle from beside the thief, pan up from thief's face to the barking sheriff
  if (f < s(9)) {
    const t = EASE.io(tt(f, s(8), s(8) + 22));
    const pos: V3 = [2.15, 1.2, -1.15];
    return C(pos, lerp3(HEAD(THIEF_IN, 0.95), HEAD(SHERIFF_IN), t), 42, deg(-4));
  }
  // L9 over-the-shoulder past the sheriff, travelling + pushing in on the wife's tearful close-up
  if (f < s(10)) {
    const t = EASE.io(tt(f, s(9), s(10)));
    return C(lerp3([0.5, 1.8, 0.3], [-1.25, 1.75, -0.85], t), HEAD(WIFE_STOVE, 0.93), lerp(44, 34, t));
  }
  // L10 3/4 front close-up: sheriff shakes his head
  if (f < s(11)) {
    const t = tt(f, s(10), s(11));
    return C([SHERIFF_IN[0] + 0.9 - t * 0.1, 1.8, SHERIFF_IN[2] - 1.9], [SHERIFF_IN[0], 1.75, SHERIFF_IN[2]], 40, deg(3));
  }
  // L11 macro on the bubbling stew, then the steam drifts to the sheriff's nose
  if (f < s(12)) {
    const half = s(11) + Math.round((s(12) - s(11)) * 0.45);
    if (f < half) {
      const t = EASE.out(tt(f, s(11), half));
      return C(lerp3([STOVE[0] + 0.5, 1.75, STOVE[2] + 1.0], [STOVE[0] + 0.3, 1.55, STOVE[2] + 0.75], t), [STOVE[0], 1.3, STOVE[2]], 40);
    }
    const t = EASE.io(tt(f, half, s(12)));
    return C(lerp3([SHERIFF_IN[0] - 1.3, 1.85, SHERIFF_IN[2] - 1.3], [SHERIFF_IN[0] - 1.1, 1.85, SHERIFF_IN[2] - 1.1], t), [SHERIFF_IN[0], 1.75, SHERIFF_IN[2]], 38);
  }
  // L12 eye-level medium, slow orbit on the sheriff: "Fine. But make it quick."
  if (f < s(13)) {
    const th = deg(lerp(-35, 10, tt(f, s(12), s(13))));
    const r = 2.0;
    return C([SHERIFF_IN[0] + r * Math.sin(th), 1.5, SHERIFF_IN[2] - r * Math.cos(th)], [SHERIFF_IN[0], 1.35, SHERIFF_IN[2]], 42);
  }
  // L13 snap push-in, dutch, on the thief's shifty eyes
  if (f < s(14)) {
    const p = K(f, [[s(13), 0], [s(13) + 8, 1, 'outBack'], [s(14), 1.08, 'lin']]);
    return C(lerp3([1.4, 1.6, 0.6], [1.15, 1.62, -0.8], p), [THIEF_IN[0], 1.62, THIEF_IN[2]], 38, deg(-12));
  }
  // L14 low-angle macro on the knee: the gun lowers and rests
  if (f < s(15)) {
    const t = EASE.io(tt(f, s(14), s(15)));
    return C(lerp3([SHERIFF_IN[0] + 1.9, 0.6, SHERIFF_IN[2] - 1.3], [SHERIFF_IN[0] + 1.6, 0.65, SHERIFF_IN[2] - 1.1], t), [SHERIFF_IN[0] + 0.15, 1.15, SHERIFF_IN[2]], 46);
  }
  // L15 "Big mistake": whip from the gun to the thief's grin
  if (f < s(16)) {
    const t = EASE.io(tt(f, s(15), s(15) + 10));
    const pos: V3 = [SHERIFF_IN[0] + 1.3, 1.2, SHERIFF_IN[2] + 0.4];
    return C(pos, lerp3([SHERIFF_IN[0] + 0.25, 1.0, SHERIFF_IN[2]], HEAD(THIEF_IN, 0.95), t), lerp(36, 30, t), deg(8) * t);
  }
  // L16 90° side-profile two-shot: thief crashes into the sheriff, camera shake
  if (f < s(17)) {
    const c = C([2.0, 1.3, 2.0], [-0.3, 1.0, -0.25], 60);
    c.pitch += kick(f, s(16) + 6, 0.04); c.roll = kick(f, s(16) + 6, 0.05);
    return c;
  }
  // L17 floor-level tracking with the sliding revolver to the wife's feet
  if (f < s(18)) {
    const g = gunSlide(f);
    const gp = g.on ? g.p : ([-1.55, FLOOR, -0.75] as V3);
    const up = EASE.io(tt(f, s(17) + 20, s(17) + 40));
    const p0: V3 = [gp[0] - 0.9, FLOOR + 0.5, gp[2] + 1.0];
    return C(lerp3(p0, [-2.7, 1.2, 0.6], up), lerp3([gp[0] - 0.1, FLOOR + 0.05, gp[2] - 0.2], [-1.6, 1.45, -0.9], up), 46);
  }
  // L18 counting: alternate hero low angle on the wife (tighter each count) and the sheriff fumbling keys
  if (f < s(19)) {
    const n = Math.min(3, Math.floor(tt(f, s(18), e(18)) * 4));
    const wifeP: V3 = [-1.6, FLOOR, -0.9];
    if (n === 0 || n === 2 || n === 3) {
      const k = n === 0 ? 0 : n === 2 ? 1 : 2;
      return C([wifeP[0] + 0.9 - k * 0.22, 0.75 + k * 0.1, wifeP[2] + 1.7 - k * 0.4], HEAD(wifeP, 0.9), 40 - k * 5, deg(-5 - k * 3));
    }
    return C([1.1, 1.6, 2.1], [-0.6, 1.3, 0.3], 42, deg(4));
  }
  // L19 click: cuffs come off (insert on the thief's hands, push)
  if (f < s(20)) {
    const t = EASE.out(tt(f, s(19), s(20)));
    return C(lerp3([1.5, 1.6, -0.2], [1.3, 1.45, -0.45], t), [0.5, 1.05, -1.15], 40);
  }
  // L20 the wife: "Honey? Grab the clothes line." -> pan from her to the thief grabbing the rope
  if (f < s(21)) {
    const t = EASE.io(tt(f, s(20) + 15, s(21)));
    const pos: V3 = [0.0, 1.7, -3.0];
    return C(pos, lerp3([-1.6, 1.75, -0.9], [0.9, 1.4, -0.2], t), 44);
  }
  // L21 tie him up (top-down) ... ride away on his own horse (floor-level POV through the open door)
  if (f < s(22)) {
    const half = s(21) + Math.round((e(21) - s(21)) * 0.45);
    if (f < half) return top([TIED[0], FLOOR, TIED[2]], 2.5, deg(lerp(40, 10, tt(f, s(21), half))), 46);
    const hp = horsePos(f);
    return C([0.0, FLOOR + 0.45, 0.5], [hp[0] * 0.3, 1.1, Math.max(hp[2], 8)], 46, deg(-6));
  }
  // L22 back to the present: top-down over the tied sheriff (out of the eye), slow rotate
  if (f < s(23)) {
    const t = tt(f, s(22), s(23));
    if (f < s(22) + 4) {
      const eye: V3 = [TIED[0] - 0.4, FLOOR + 0.08, TIED[2]];
      return C([eye[0] + 0.02, eye[1] + 0.22, eye[2] + 0.035], eye, 22);
    }
    return top([TIED[0], FLOOR, TIED[2]], lerp(1.6, 2.7, EASE.out(t)), deg(lerp(70, 40, t)), 48);
  }
  // L23 reverse from the floor beside his head: the two milk boys peeking in the door
  if (f < s(24)) {
    const t = EASE.out(tt(f, s(23), s(24)));
    return C(lerp3([0.35, FLOOR + 0.35, 0.7], [0.3, FLOOR + 0.5, 1.0], t), [0.05, 1.0, 3.7], lerp(48, 42, t), deg(4));
  }
  // L24 the sheriff alone in the snow; crane up into the dusk sky with Bear Butte
  const t = EASE.io(tt(f, s(24), DUR));
  return C(lerp3([1.4, 1.5, 11.0], [3, 9, 18], t), lerp3([1.0, 1.3, 7.5], [0, 3, -40], EASE.io(tt(f, s(24) + 30, DUR))), lerp(40, 48, t));
}
