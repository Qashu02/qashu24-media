import {K, clamp, lerp, lerp3, EASE, PI, V3, hash} from './lib';
import {H} from './World';
import LINES from './lines_f.json';
import DURJ from './dur.json';

export const FPS = 30;
export const DUR: number = (DURJ as any).frames;
const LF = LINES as unknown as [number, number, string][];
export const s = (i: number) => LF[i][0];
export const e = (i: number) => LF[i][1];
const tt = (f: number, a: number, b: number) => clamp((f - a) / (b - a));
const deg = (d: number) => (d * PI) / 180;
const G = (x: number, z: number): V3 => [x, H(x, z), z];

// ---------------- scenes ----------------
export type SceneId = 'battle' | 'camp' | 'gallop' | 'end';
export const scene = (f: number): SceneId => {
  if (f < s(1)) return 'battle';
  if (f < s(3)) return 'camp';
  if (f < s(6)) return 'battle';
  if (f < s(16)) return 'camp';
  if (f < s(17)) return 'gallop';
  return 'end';
};

// ---------------- battle ----------------
export const JEBE_TOP: V3 = G(0, -66);
export const RELEASE = () => s(5) + 4;
export const HIT = () => s(5) + 15;
// Genghis' charge up the hill: 0..1 along the route
export const charge = (f: number) => {
  if (f < s(1)) return lerp(0.35, 0.6, f / s(1));
  return clamp((f - s(3)) / (HIT() - s(3)));
};
export const routeAt = (t: number): V3 => G(0.4, lerp(-26, -54, t));
export const fall = (f: number) => (scene(f) === 'battle' && f >= HIT() ? EASE.out(tt(f, HIT(), HIT() + 12)) : 0);
export const ghorse = (f: number): V3 => {
  const p = routeAt(charge(f));
  if (f >= HIT() && scene(f) === 'battle') {
    const k = EASE.out(tt(f, HIT(), HIT() + 14));
    return G(p[0] + 0.3 * k, p[2] - 1.4 * k);
  }
  return p;
};
export const RIDERS: [number, number][] = [[-3.2, 4.5], [3.4, 5.5], [-6.5, 9], [6, 10.5], [-1, 13], [9, 15], [-9.5, 15]];
export const riderHorse = (f: number, i: number): V3 => {
  const p = routeAt(charge(f));
  const [dx, dz] = RIDERS[i];
  const k = f >= HIT() ? EASE.out(tt(f, HIT(), HIT() + 20)) * 1.5 : 0; // they rein in
  return G(p[0] + dx, p[2] + dz - k);
};
export const ENEMY: V3[] = [G(-2.3, -67.2), G(2.4, -67.6), G(-4.5, -69), G(4.8, -69.5)];
export const arrowAt = (f: number): {on: boolean; p: V3; dir: V3} => {
  if (scene(f) !== 'battle' || f < RELEASE() || f >= HIT()) return {on: false, p: [0, 0, 0], dir: [0, 0, 1]};
  const a: V3 = [JEBE_TOP[0] + 0.3, JEBE_TOP[1] + 1.5, JEBE_TOP[2] + 0.4];
  const hp = ghorse(HIT());
  const b: V3 = [hp[0], hp[1] + 2.0, hp[2] - 0.9];
  const t = tt(f, RELEASE(), HIT());
  const p = lerp3(a, b, t);
  p[1] += 1.2 * 4 * t * (1 - t);
  return {on: true, p, dir: [b[0] - a[0], b[1] - a[1] + 1.2 * 4 * (1 - 2 * t), b[2] - a[2]]};
};

// ---------------- camp ----------------
export const PRIS: V3[] = [G(-2.7, -1.0), G(-1.35, -1.1), G(1.35, -1.05), G(2.7, -0.95)];
export const GUARDS: V3[] = [G(-4.1, -1.7), G(4.1, -1.6)];
export const JEBE_LINE: V3 = G(0, -1.0);
export const JEBE_OUT: V3 = G(0, 0.35);
export const G_STAND: V3 = G(-0.45, 2.1);
export const G_CLOSE: V3 = G(-0.35, 1.55);
export const G_END: V3 = G(4.2, 3.2);
const jebeCamp = (f: number): V3 => {
  if (f < s(3)) return JEBE_OUT;
  if (f < s(9) + 6) return JEBE_LINE;
  return lerp3(JEBE_LINE, JEBE_OUT, EASE.io(tt(f, s(9) + 6, s(9) + 30)));
};
const genghisCamp = (f: number): V3 => {
  if (f < s(3)) return G_CLOSE;
  if (f < s(14)) return lerp3(G(-4.6, 2.5), G_STAND, EASE.out(tt(f, s(6), s(7) - 4)));
  return lerp3(G_STAND, G_CLOSE, EASE.io(tt(f, s(14), s(14) + 16)));
};

// ---------------- gallop (Jebe the general) ----------------
export const gallopX = (f: number) => lerp(-18, -70, tt(f, s(16), s(17)));
export const GALLOP_Z = 40;
export const RIDERS2: [number, number][] = [[3.5, -2.4], [3.8, 2.6], [7.5, -4.5], [7.2, 0.4], [7.8, 4.8], [11.5, -2], [11.5, 2.8], [15, 0]];

// ---------------- end: the herd ----------------
export const HERD_N = 22;
export const herdHorse = (f: number, i: number): {p: V3; walk: number} => {
  const row = Math.floor(i / 5), col = i % 5;
  const ox = row * 3.2 + hash(i) * 1.2, oz = (col - 2) * 2.3 + hash(i + 9) * 0.8;
  const t = EASE.out(tt(f, s(18) - 20, s(20) + 10));
  const x = lerp(44, 9.5, t) + ox, z = 5 + oz;
  return {p: G(x, z), walk: lerp(1.6, 0.35, t)};
};
export const HERDER = (f: number): V3 => {
  const t = EASE.out(tt(f, s(18) - 20, s(20) + 10));
  return G(lerp(40, 7.5, t), 1.2);
};

export const POS: Record<string, (f: number) => V3> = {
  genghis: (f) => {
    const sc = scene(f);
    if (sc === 'battle') {
      if (f < HIT()) {
        const p = ghorse(f);
        return [p[0], p[1] + 0.85, p[2]];
      }
      const p = ghorse(HIT());
      const k = EASE.out(tt(f, HIT(), HIT() + 10));
      const land = G(p[0] + 1.3 * k, p[2] - 2.2 * k);
      return [land[0], lerp(p[1] + 0.85, land[1], k) + 1.2 * 4 * k * (1 - k), land[2]];
    }
    if (sc === 'end') return G_END;
    return genghisCamp(f);
  },
  jebe: (f) => {
    const sc = scene(f);
    if (sc === 'battle') return JEBE_TOP;
    if (sc === 'gallop') return [gallopX(f), 0.85, GALLOP_Z];
    return jebeCamp(f);
  },
};

// ---------------- camera ----------------
export type Cam = {pos: V3; yaw: number; pitch: number; fov: number; roll: number};
export const lookYP = (p: V3, l: V3) => {
  const dx = l[0] - p[0], dy = l[1] - p[1], dz = l[2] - p[2];
  return {yaw: Math.atan2(dx, dz), pitch: Math.atan2(dy, Math.hypot(dx, dz))};
};
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({pos, ...lookYP(pos, look), fov, roll});
const kick = (f: number, f0: number, amp: number, len = 10) => (f < f0 || f > f0 + len ? 0 : amp * (1 - (f - f0) / len) * ((f - f0) % 2 === 0 ? 1 : -1));
const HEAD = (p: V3, k = 1): V3 => [p[0], p[1] + 1.72 * k, p[2]];
const above = (p: V3, h: number): V3 => [p[0], Math.max(p[1], H(p[0], p[2]) + h), p[2]];
// whip: blend two cameras with a fast ease (motion smear added in post)
const whip = (f: number, a: number, b: number, c1: Cam, c2: Cam): Cam => {
  const t = EASE.io(tt(f, a, b));
  let dy = c2.yaw - c1.yaw;
  while (dy > PI) dy -= 2 * PI;
  while (dy < -PI) dy += 2 * PI;
  return {pos: lerp3(c1.pos, c2.pos, t), yaw: c1.yaw + dy * t, pitch: lerp(c1.pitch, c2.pitch, t), fov: lerp(c1.fov, c2.fov, t), roll: lerp(c1.roll, c2.roll, t)};
};

export function camAt(f: number): Cam {
  // 0 HOOK: low angle under the hilltop, slow push up on Jebe drawing his bow ... then a FAST whip down to Genghis charging
  if (f < s(1)) {
    const t = EASE.io(tt(f, 0, s(1) - 8));
    const c1 = C(lerp3([3.2, JEBE_TOP[1] - 1.6, -56.5], [1.9, JEBE_TOP[1] - 0.9, -60.2], t), [JEBE_TOP[0], JEBE_TOP[1] + 1.15, JEBE_TOP[2]], lerp(46, 40, t), deg(-4));
    if (f < s(1) - 8) return c1;
    const gp = POS.genghis(f);
    const c2 = C([gp[0] + 4.5, gp[1] + 0.6, gp[2] - 7.5], [gp[0], gp[1] + 0.9, gp[2]], 40);
    return whip(f, s(1) - 8, s(1), c1, c2);
  }
  // 1 camp: SLOW lateral dolly from Genghis (holding up an arrow) across to Jebe
  if (f < s(2)) {
    const t = EASE.io(tt(f, s(1), s(2)));
    const g = POS.genghis(f), j = POS.jebe(f);
    return C(lerp3([-2.4, 1.7, 4.4], [1.3, 1.75, 3.6], t), lerp3(HEAD(g, 0.95), HEAD(j, 0.95), t), 40);
  }
  // 2 "Wait. What?": FAST snap push-in on Jebe, dutch
  if (f < s(3)) {
    const p = K(f, [[s(2), 0], [s(2) + 7, 1, 'outBack'], [s(3), 1.05, 'lin']]);
    const j = POS.jebe(f);
    return C(lerp3([2.6, 1.5, 6.6], [1.5, 1.35, 3.9], p), [j[0], j[1] + 1.05, j[2]], 40, deg(-10 * p));
  }
  // 3 SLOW crane down over the battlefield: hill, banners, two armies
  if (f < s(4)) {
    const t = EASE.io(tt(f, s(3), s(4)));
    return C(lerp3([9, 15, -10], [5.5, 4.5, -17], t), lerp3([0, 3, -55], [0, 2.4, -40], t), lerp(50, 44, t));
  }
  // 4 FAST low tracking alongside Genghis galloping uphill
  if (f < s(5)) {
    const g = POS.genghis(f);
    const t = tt(f, s(4), s(5));
    const pos = above([g[0] - 2.6, g[1] - 0.2, g[2] - lerp(7.5, 5.5, t)], 0.5);
    const c = C(pos, [g[0], g[1] + 0.9, g[2]], 46, deg(3));
    c.pitch += 0.012 * Math.sin(f * 1.7);
    return c;
  }
  // 5 the shot: OTS behind Jebe on the hilltop, aimed at Genghis -> follow the arrow down -> the horse drops (shake)
  if (f < s(6)) {
    const g = POS.genghis(f);
    if (f < RELEASE() + 1) {
      const t = EASE.io(tt(f, s(5), RELEASE()));
      return C(lerp3([-0.9, JEBE_TOP[1] + 2.1, -68.2], [-0.7, JEBE_TOP[1] + 2.0, -67.5], t), [g[0], g[1] + 0.8, g[2]], 34);
    }
    if (f < HIT()) {
      const a = arrowAt(f);
      const d = a.dir, n = Math.hypot(d[0], d[1], d[2]);
      const back: V3 = [a.p[0] - (d[0] / n) * 1.6 + 0.35, a.p[1] - (d[1] / n) * 1.6 + 0.25, a.p[2] - (d[2] / n) * 1.6];
      return C(back, [a.p[0] + d[0] / n, a.p[1] + d[1] / n, a.p[2] + d[2] / n], 44);
    }
    const hp = ghorse(HIT());
    const c = C(above([hp[0] + 0.9, hp[1] + 0.2, hp[2] - 8.0], 0.5), [hp[0] + 0.6, hp[1] + 1.7, hp[2] - 1.3], 42, deg(-5));
    c.pitch += kick(f, HIT(), 0.05); c.roll += kick(f, HIT(), 0.06);
    return c;
  }
  // 6 SLOW lateral dolly along the prisoner line; Genghis strides in from the left
  if (f < s(7)) {
    const t = EASE.io(tt(f, s(6), s(7)));
    return C(lerp3([-4.4, 1.6, 6.0], [1.6, 1.55, 5.6], t), lerp3([-3.6, 1.15, 0.8], [1.2, 1.15, -1.0], t), 44);
  }
  // 7 "Who shot my horse?": hero low angle on Genghis, slow push
  if (f < s(8)) {
    const t = EASE.io(tt(f, s(7), s(8)));
    const g = POS.genghis(f);
    return C(lerp3([1.0, 0.75, -0.3], [0.75, 0.8, 0.1], t), [g[0], g[1] + 1.35, g[2]], lerp(48, 44, t), deg(4));
  }
  // 8 FAST whip from Genghis to the line, then SLOW drift across nervous faces
  if (f < s(9)) {
    const g = POS.genghis(f);
    const cg = C([0.75, 0.8, 0.1], [g[0], g[1] + 1.35, g[2]], 44, deg(4));
    const t = EASE.io(tt(f, s(8) + 8, s(9)));
    const cl = C(lerp3([-3.2, 1.6, 3.4], [-1.9, 1.6, 3.4], t), lerp3([PRIS[0][0], 1.2, PRIS[0][2]], [PRIS[1][0], 1.2, PRIS[1][2]], t), 40);
    if (f < s(8) + 8) return whip(f, s(8), s(8) + 8, cg, cl);
    return cl;
  }
  // 9 OTS behind Genghis: one archer steps out of the line (slow push)
  if (f < s(10)) {
    const t = EASE.io(tt(f, s(9), s(10)));
    const j = POS.jebe(f);
    return C(lerp3([-2.9, 2.0, 4.7], [-2.6, 1.95, 4.3], t), [j[0], j[1] + 1.2, j[2]], lerp(42, 38, t));
  }
  // 10 "what he says next? Saves his life.": SLOW creeping push into Jebe's face, low angle (suspense)
  if (f < s(11)) {
    const t = EASE.io(tt(f, s(10), s(11)));
    const j = POS.jebe(f);
    return C(lerp3([0.6, 1.1, 3.6], [0.3, 1.35, 2.2], t), [j[0], j[1] + 1.45, j[2]], lerp(40, 34, t), deg(3));
  }
  // 11-12 Jebe speaks: frontal medium, slow side drift (on him the whole time)
  if (f < s(13)) {
    const t = EASE.io(tt(f, s(11), s(13)));
    const j = POS.jebe(f);
    return C(lerp3([1.5, 1.45, 3.7], [0.95, 1.5, 3.05], t), [j[0], j[1] + 1.3, j[2]], 38);
  }
  // 13 "Genghis just stares": SLOW pan from Jebe to Genghis, then creeping push
  if (f < s(14)) {
    const t = EASE.io(tt(f, s(13), s(13) + 26));
    const j = POS.jebe(f), g = POS.genghis(f);
    const z = EASE.io(tt(f, s(13) + 20, s(14)));
    return C(lerp3([2.6, 1.75, 1.6], [2.2, 1.78, 1.9], z), lerp3(HEAD(j, 0.95), HEAD(g, 0.95), t), lerp(36, 28, z));
  }
  // 14 Genghis speaks: 90-degree profile two-shot, slow push toward him
  if (f < s(15)) {
    const t = EASE.io(tt(f, s(14), s(15)));
    const g = POS.genghis(f), j = POS.jebe(f);
    const mid = lerp3(HEAD(g, 0.92), HEAD(j, 0.92), 0.5);
    return C(lerp3([5.2, 1.5, 0.95], [4.4, 1.55, 1.0], t), [mid[0], mid[1] - 0.45, mid[2]], 42);
  }
  // 15 "He names him Jebe": low insert on the raised arrow ... "arrow" -> FAST tilt to Jebe's grin
  if (f < s(16)) {
    const g = POS.genghis(f), j = POS.jebe(f);
    const mid = s(15) + Math.round((e(15) - s(15)) * 0.55);
    const ca = C([g[0] - 1.2, 1.05, g[2] - 2.2], [g[0] + 0.12, 2.0, g[2]], 46, deg(6));
    const cj = C([j[0] + 1.4, 1.5, j[2] + 2.5], [j[0], j[1] + 1.35, j[2]], 38, deg(3));
    if (f < mid) return ca;
    return whip(f, mid, mid + 7, ca, cj);
  }
  // 16a FAST low tracking beside Jebe galloping with his army; 16b SLOW crane up: the Shah's blue-domed city ahead
  if (f < s(17)) {
    const x = gallopX(f);
    const half = s(16) + Math.round((e(16) - s(16)) * 0.42);
    if (f < half) {
      const c = C([x - 6.8, 0.9, GALLOP_Z + 2.4], [x, 1.9, GALLOP_Z], 46, deg(-4));
      c.pitch += 0.015 * Math.sin(f * 1.9);
      return c;
    }
    const t = EASE.io(tt(f, half, s(17)));
    return C([x + lerp(20, 24, t), lerp(3.6, 10, t), GALLOP_Z + lerp(2, 4, t)], lerp3([x - 3, 1.6, GALLOP_Z], [x - 45, 0, GALLOP_Z], t), lerp(46, 50, t));
  }
  // 17 years later: SLOW push on Genghis gazing at the horizon
  if (f < s(18)) {
    const t = EASE.io(tt(f, s(17), s(18)));
    return C(lerp3([G_END[0] + 2.4, 1.4, G_END[2] + 2.6], [G_END[0] + 1.6, 1.55, G_END[2] + 1.5], t), HEAD(G_END, 0.95), lerp(40, 34, t));
  }
  // 18 "A hundred horses.": FAST whip from Genghis to the ridge as the herd pours over it
  if (f < s(19)) {
    const cg = C([G_END[0] + 1.6, 1.55, G_END[2] + 1.5], HEAD(G_END, 0.95), 34);
    const t = EASE.io(tt(f, s(18) + 8, s(19)));
    const cw = C(lerp3([G_END[0] + 0.5, 0.7, G_END[2] + 2.0], [G_END[0] + 0.8, 0.8, G_END[2] + 1.5], t), [26, 3.0, 5], 46, deg(2));
    if (f < s(18) + 8) return whip(f, s(18), s(18) + 8, cg, cw);
    return cw;
  }
  // 19 "The exact kind he shot.": macro tracking a horse's white muzzle (slow)
  if (f < s(20)) {
    const h = herdHorse(f, 2).p;
    const head: V3 = [h[0] - 1.6, h[1] + 2.0, h[2]];
    const t = EASE.io(tt(f, s(19), s(20)));
    return C([head[0] - lerp(3.2, 2.6, t), head[1] - 0.1, head[2] + lerp(3.2, 2.6, t)], head, lerp(38, 32, t));
  }
  // 20 "Best apology ever.": slow pan from the herd to Genghis' smirk, then crane up over the camp + herd
  {
    const a = s(20), b = Math.min(DUR - 1, e(20) + 6);
    const t = EASE.io(tt(f, a, a + 20));
    const h = herdHorse(f, 2).p;
    const c1 = C([G_END[0] - 1.6, 1.6, G_END[2] + 6.2], lerp3([h[0] - 1.6, h[1] + 2.0, h[2]], [G_END[0], 1.45, G_END[2]], t), 36);
    if (f < b) return c1;
    const u = EASE.io(tt(f, b, DUR));
    return C(lerp3(c1.pos, [G_END[0] - 6, 16, G_END[2] + 16], u), lerp3([G_END[0], 1.45, G_END[2]], [14, 0, 2], u), lerp(36, 52, u));
  }
}

// shadow camera focus FIXED per scene (no flicker)
export const shadowFocus = (f: number): {c: V3; size: number} => {
  const sc = scene(f);
  if (sc === 'battle') return {c: [0, 3, -58], size: 22};
  if (sc === 'gallop') return {c: [-44, 0, 40], size: 34};
  if (sc === 'end') return {c: [14, 0, 4], size: 22};
  return {c: [0, 0, 0], size: 14};
};
