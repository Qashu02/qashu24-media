import {K, K3, clamp, lerp, lerp3, EASE, PI, V3} from './lib';
import {BX, H} from './World';

export const FPS = 30;
export const DUR = 1200;

// ---------------- places ----------------
export const FLOOR = 0.3; // saloon floor top
export const CF = -H; // canyon floor y
export const WORKER_LIE: V3 = [BX + 4, CF, 10];
export const POS: Record<string, (f: number) => V3> = {
  bean: (f) => {
    if (f < 113) return [BX + 5.6, CF, 11.6];
    if (f < 296) return [0.6, FLOOR, 1.5];
    if (f < 533) return [-0.4, FLOOR + 0.5, -6.9];
    if (f < 608) return [BX + 5.4, CF, 11.4];
    return [-0.4, FLOOR + 0.5, -6.9];
  },
  jury0: (f) => (f < 533 || f >= 608 ? [-2.5, FLOOR, -4.75] : [BX + 7.2, CF, 13.6]),
  jury1: (f) => (f >= 872 && f < 900 ? [0.4, FLOOR, -4.4] : f < 533 || f >= 608 ? [-1.3, FLOOR, -4.5] : [BX + 2.0, CF, 13.2]),
  jury2: (f) => [1.1, FLOOR, -4.6],
  jury3: (f) => [2.3, FLOOR, -4.9],
  worker_walk: (f) => [BX - 22 + (f - 430) * 0.06, 0, 0.9],
  worker_lie: () => WORKER_LIE,
  lillie: () => [13.2, 0.5, 14.6],
};
// who is on screen (frame ranges), keeps sprite loads down
export const VIS: Record<string, [number, number][]> = {
  bean: [[0, 1108]],
  jury0: [[296, 1018], [533, 608]],
  jury1: [[296, 1018], [533, 608]],
  jury2: [[296, 533], [608, 1018]],
  jury3: [[296, 533], [608, 1018]],
  worker_walk: [[430, 500]],
  worker_lie: [[0, 113], [533, 608]],
  lillie: [[1108, 1200]],
};
export const visible = (n: string, f: number) => VIS[n].some(([a, b]) => f >= a && f < b);

export const doorSwing = (f: number) => K(f, [[0, 0], [300, 0], [309, 1.1, 'out'], [330, 0.2, 'io'], [345, 0, 'io']]) + (f > 330 && f < 360 ? 0.05 * Math.sin(f) : 0);
export const pistolSlam = (f: number) => K(f, [[0, 0], [338, 0], [346, 1, 'in'], [360, 1], [372, 0, 'io']]);
export const bearDrink = (f: number) => K(f, [[0, 0], [850, 0], [862, 1, 'io'], [890, 1], [900, 0.2, 'io']]);
export const hatFall = (f: number): V3 => {
  if (f < 506) {
    const u = clamp((f - 498) / 8);
    return [lerp(BX - 17.6, BX - 12, u), 1.9 + Math.sin(u * PI) * 0.9, lerp(0.9, 2.6, u)];
  }
  const t = clamp((f - 506) / 27);
  return [BX - 12 + t * 2, 1.9 - 60 * t * t, 2.6 + t * 1.5];
};
export const trainX = (f: number) => K(f, [[0, 120], [1108, 70], [1160, 9, 'out'], [1200, 9]]);
export const gunsmoke = (f: number) => (f >= 640 && f < 660 ? 1 - (f - 640) / 20 : 0) + (f >= 346 && f < 362 ? 0.6 : 0);

// ---------------- camera ----------------
export type Cam = {pos: V3; yaw: number; pitch: number; fov: number; roll: number};
export const lookYP = (p: V3, l: V3) => {
  const dx = l[0] - p[0], dy = l[1] - p[1], dz = l[2] - p[2];
  return {yaw: Math.atan2(dx, dz), pitch: Math.atan2(dy, Math.hypot(dx, dz))};
};
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({pos, ...lookYP(pos, look), fov, roll});
const kick = (f: number, f0: number, amp: number) => (f < f0 || f > f0 + 7 ? 0 : amp * (1 - (f - f0) / 7) * ((f - f0) % 2 === 0 ? 1 : -1));
const deg = (d: number) => (d * PI) / 180;
const tt = (f: number, a: number, b: number) => clamp((f - a) / (b - a));
const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const orbit = (c: V3, r: number, h: number, th: number, lookH: number, fov: number) => C([c[0] + r * Math.sin(th), c[1] + h, c[2] + r * Math.cos(th)], [c[0], c[1] + lookH, c[2]], fov);

// shot list (start frames). Cuts land on these.
export const SHOTS: [number, string][] = [
  [0, 'S1 ground-level low angle past the boots up at Bean (hook)'],
  [55, 'S2 snap push-in on the $40'],
  [113, "S3 bird's-eye pull-back over Langtry"],
  [165, 'S4 low-angle tracking along the porch to Bean (full body)'],
  [213, 'S5 crane rise over the roof to the west, sunset'],
  [296, 'S6 whip through the swinging doors (ext->int)'],
  [335, 'S7 bar-top insert, pistol gavel slam'],
  [371, 'S8 top-down insert: the one law book'],
  [430, 'S9 canyon floor up at the high bridge (scale)'],
  [482, 'S10 POV straight down from the bridge, hat falls'],
  [533, 'S11 over-the-shoulder behind Bean at the body'],
  [570, 'S12 ground insert: pistol + $40'],
  [608, 'S13 dutch low angle: Bean bangs the gun'],
  [650, 'S14 orbit on the jury'],
  [695, 'S15 punchy push-in: Bean fans the bills'],
  [741, 'S16 high angle over the courtroom'],
  [795, 'S17 bar-top tracking reveal: the bear'],
  [845, 'S18 orbit match-cut bear -> cowboy, both drinking'],
  [900, 'S19 tilt up the false front to the painted lily'],
  [950, "S20 over-the-shoulder push to Lillie's portrait"],
  [1018, 'S21 dutch push-in: Bean writes, smug'],
  [1065, "S22 whip to a bird's-eye of the railroad depot"],
  [1108, 'S23 rail-level low angle, train rolls in'],
  [1155, 'S24 Lillie on the platform, rise to sunset wide'],
];
export const SMEAR: [number, number][] = [[298, 312], [1063, 1072]];

export function camAt(f: number): Cam {
  // S1 hook: lens on the canyon floor past the worker's boots, up at Bean + bridge
  if (f < 55) {
    const t = EASE.io(tt(f, 0, 55));
    const c = C([BX + 1.6 + t * 0.4, CF + 0.3, 7.6 - t * 0.3], [BX + 5.2, CF + 1.6 + t * 0.4, 11.4], 46);
    c.roll = deg(-6);
    return c;
  }
  if (f < 113) {
    const p = K(f, [[55, 0], [65, 1, 'outBack'], [113, 1.08, 'lin']]);
    const tgt: V3 = [BX + 5.6, CF + 1.35, 11.6];
    return C(lerp3([BX + 8.6, CF + 1.5, 16.6], [BX + 7.0, CF + 1.4, 14.0], p), tgt, 42, deg(3) + kick(f, 95, 0.02));
  }
  // S3 bird's-eye pull-back over town (street runs up the frame: yaw = -PI/2 -> screen-up = -x)
  if (f < 165) {
    const t = EASE.out(tt(f, 113, 165));
    return C(lerp3([22, 16, 34], [30, 26, 46], t), [-2, 1.5, -2], 46);
  }
  // S4 low tracking along the porch to Bean
  if (f < 213) {
    const t = EASE.io(tt(f, 165, 213));
    const x = lerp(-4.6, -1.0, t);
    return C([x, 0.55, 3.3], [0.6, lerp(0.9, 2.3, t), 1.5], 44);
  }
  // S5 crane rise behind Bean, over the roof to the west (bridge on the horizon)
  if (f < 296) {
    const t = EASE.io(tt(f, 213, 296));
    const pos = lerp3([2.2, 1.6, 4.5], [6, 13, 9], t);
    const look = lerp3([0.6, 2.0, 1.5], [BX, -6, 0], EASE.io(tt(f, 222, 290)));
    return C(pos, look, lerp(44, 40, t));
  }
  // S6 whip through the swinging doors
  if (f < 335) {
    const pos = K3(f, [[296, [0, 1.6, 6.0]], [306, [0, 1.6, 0.6], 'in'], [314, [0, 1.6, -1.4], 'lin'], [335, [0.3, 1.7, -2.2], 'out']]);
    const yaw = K(f, [[296, PI], [306, PI], [313, PI - 0.55, 'in'], [318, PI - 0.4, 'io'], [335, PI - 0.36, 'lin']]);
    return {pos, yaw, pitch: -0.05, fov: 50, roll: -0.08 * Math.sin(PI * tt(f, 305, 318))};
  }
  // S7 bar-top insert: pistol slam
  if (f < 371) {
    const c = C([1.0, 2.2, -4.0], [-0.35, 2.6, -6.9], 42, deg(-6));
    c.pitch += kick(f, 346, 0.03); c.roll = kick(f, 346, 0.04);
    return c;
  }
  // S8 top-down law book
  if (f < 430) {
    const t = EASE.out(tt(f, 371, 430));
    return C(lerp3([2.4, 2.3, -4.0], [2.0, 2.15, -4.4], t), [0.8, 1.62, -5.95], lerp(36, 32, t));
  }
  // S9 canyon floor up at the bridge
  if (f < 482) {
    const t = EASE.io(tt(f, 430, 482));
    return C([BX + 14, CF + 1.2, 38 - t * 4], [BX - 4, -2 + t * 1.5, 0], 50, deg(4));
  }
  // S10 POV straight down from the deck, hat tumbles away
  if (f < 533) {
    const pos: V3 = [BX - 8, 1.7, 4.6];
    const base = lookYP(pos, [BX - 18.5, 1.5, 0.9]);
    const hp = hatFall(f);
    const hy = lookYP(pos, hp);
    const k = EASE.io(tt(f, 499, 512));
    return {pos, yaw: lerp(base.yaw, hy.yaw, k), pitch: lerp(base.pitch, Math.max(hy.pitch, -1.35), k), fov: 46, roll: 0.06 * Math.sin(f * 0.12)};
  }
  // S11 OTS behind Bean at the body
  if (f < 570) {
    const t = EASE.io(tt(f, 533, 570));
    return C([BX + 8.9 - t * 0.4, CF + 1.4, 6.4 + t * 0.3], [BX + 5.4, CF + 1.0, 10.9], 48);
  }
  // S12 ground insert on pistol + bills
  if (f < 608) {
    const t = EASE.out(tt(f, 570, 608));
    return C([BX + 3.4, CF + lerp(2.3, 1.8, t), 11.9 - t * 0.3], [BX + 3.0, CF + 0.02, 10.6], 40);
  }
  // S13 dutch low angle, Bean bangs the gun
  if (f < 650) {
    const c = C([0.9, 1.5, -4.2], [-0.4, 2.6, -6.9], 46, deg(-9));
    c.pitch += kick(f, 640, 0.03); c.roll += kick(f, 640, 0.05);
    return c;
  }
  // S14 orbit on the jury (centre between jury0 and jury1)
  if (f < 695) {
    const t = tt(f, 650, 695);
    return orbit([-1.9, FLOOR, -4.6], 3.2, 1.3, deg(lerp(-25, 35, t)), 1.15, 46);
  }
  // S15 punchy push-in on Bean fanning the bills
  if (f < 741) {
    const p = K(f, [[695, 0], [705, 1, 'outBack'], [741, 1.06, 'lin']]);
    return C(lerp3([0.8, 1.6, -3.4], [0.1, 1.95, -5.2], p), [-0.25, 2.0, -6.9], 42);
  }
  // S16 high angle over the courtroom
  if (f < 795) {
    const t = EASE.io(tt(f, 741, 795));
    return C(lerp3([3.8, 3.7, -1.2], [3.4, 3.8, -0.6], t), [-0.8, 0.3, -5.5], 50);
  }
  // S17 bar-top tracking to the bear
  if (f < 845) {
    const t = EASE.io(tt(f, 795, 845));
    return C(lerp3([-4.4, 1.9, -1.4], [-4.4, 1.85, -2.9], t), [-4.45, 1.65, -5.4], 46);
  }
  // S18 orbit match-cut bear -> jury0 (both drinking)
  if (f < 900) {
    if (f < 872) return orbit([-4.45, FLOOR, -5.4], 2.6, 1.4, deg(lerp(20, 60, tt(f, 845, 872))), 1.5, 46);
    return orbit([-2.5, FLOOR, -4.75], 2.6, 1.4, deg(lerp(60, 100, tt(f, 872, 900))), 1.6, 46);
  }
  // S19 tilt up the false front to the painted lily
  if (f < 950) {
    const t = EASE.io(tt(f, 900, 950));
    return C([1.2, 0.6, 7.5], [0, lerp(1.0, 5.3, t), 0], lerp(44, 36, t));
  }
  // S20 OTS behind Bean to the portrait
  if (f < 1018) {
    const t = EASE.io(tt(f, 950, 1018));
    return C(lerp3([-1.6, 2.2, -1.0], [-3.4, 2.35, -2.6], t), [-5.1, 2.4, -3.2], 42);
  }
  // S21 dutch push-in: Bean smug
  if (f < 1065) {
    const p = K(f, [[1018, 0], [1028, 1, 'outBack'], [1065, 1.05, 'lin']]);
    return C(lerp3([1.5, 1.4, -3.6], [0.3, 1.9, -5.3], p), [-0.4, 2.1, -6.9], 44, deg(8));
  }
  // S22 whip to a bird's-eye of the depot
  if (f < 1108) {
    if (f < 1070) {
      const c = C([0.3, 1.9, -5.3], [-0.4, 2.1, -6.9], 44, deg(8));
      c.yaw += EASE.in(tt(f, 1063, 1070)) * 1.6;
      return c;
    }
    const t = EASE.out(tt(f, 1070, 1108));
    return C(lerp3([30, 18, 26], [36, 24, 30], t), [12, 0, 12], 44);
  }
  // S23 rail-level low angle, train rolls in
  if (f < 1155) {
    return C([4.5, 0.55, 10.2], [trainX(f) + 2, 2.2, 12], 48, deg(-4));
  }
  // S24 Lillie on the platform, rise to the sunset wide
  const t = EASE.io(tt(f, 1155, 1200));
  const pos = lerp3([17.5, 1.3, 14.0], [26, 11, 20], t);
  return C(pos, lerp3([13.2, 1.5, 14.6], [10, 1.5, 11], t), lerp(42, 46, t));
}
