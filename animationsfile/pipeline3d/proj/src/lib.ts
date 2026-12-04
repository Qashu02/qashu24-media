import * as THREE from 'three';
import {mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';

export type V3 = [number, number, number];
export const PI = Math.PI;
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

export const EASE: Record<string, (t: number) => number> = {
  lin: (t) => t,
  io: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  in: (t) => t * t * t,
  out: (t) => 1 - Math.pow(1 - t, 3),
  outQuad: (t) => 1 - (1 - t) * (1 - t),
  sine: (t) => -(Math.cos(PI * t) - 1) / 2,
  outExpo: (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t)),
  outBack: (t) => {
    const c1 = 1.9, c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  },
  smoother: (t) => t * t * t * (t * (t * 6 - 15) + 10),
};

type Key<T> = [number, T, string?];
export function K(f: number, keys: Key<number>[]): number {
  if (f <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [f0, v0] = keys[i];
    const [f1, v1, e] = keys[i + 1];
    if (f <= f1) {
      const t = f1 === f0 ? 1 : (f - f0) / (f1 - f0);
      return v0 + (v1 - v0) * EASE[e ?? 'io'](t);
    }
  }
  return keys[keys.length - 1][1];
}
export function K3(f: number, keys: Key<V3>[]): V3 {
  return [0, 1, 2].map((c) => K(f, keys.map(([a, v, e]) => [a, v[c], e] as Key<number>))) as V3;
}
export const arc = (f: number, f0: number, f1: number, h: number) => {
  if (f <= f0 || f >= f1) return 0;
  const t = (f - f0) / (f1 - f0);
  return 4 * h * t * (1 - t);
};
export const pulse = (f: number, f0: number, up: number, hold: number, down: number) =>
  K(f, [[f0, 0], [f0 + up, 1, 'out'], [f0 + up + hold, 1, 'lin'], [f0 + up + hold + down, 0, 'io']]);

// ---------- materials ----------
let gradTex: THREE.DataTexture | null = null;
function grad() {
  if (gradTex) return gradTex;
  const d = new Uint8Array([95, 175, 255]);
  gradTex = new THREE.DataTexture(d, 3, 1, THREE.RedFormat);
  gradTex.minFilter = THREE.NearestFilter;
  gradTex.magFilter = THREE.NearestFilter;
  gradTex.needsUpdate = true;
  return gradTex;
}
const matCache = new Map<string, THREE.Material>();
export function toonMat(color: string) {
  let m = matCache.get(color);
  if (!m) {
    m = new THREE.MeshToonMaterial({color, gradientMap: grad()});
    matCache.set(color, m);
  }
  return m;
}
export function flatMat(color: string) {
  const k = 'flat' + color;
  let m = matCache.get(k);
  if (!m) {
    m = new THREE.MeshBasicMaterial({color});
    matCache.set(k, m);
  }
  return m;
}

// Inverted-hull ink: constant-ish screen width, capped in world units
export const INK = new THREE.ShaderMaterial({
  uniforms: {k: {value: 0.0021}, maxW: {value: 0.05}, col: {value: new THREE.Color('#14100f')}},
  vertexShader: `uniform float k; uniform float maxW;
  void main(){
    vec4 mv = modelViewMatrix*vec4(position,1.0);
    vec3 n = normalize(normalMatrix*normal);
    float w = min(k*max(-mv.z,0.3), maxW);
    mv.xyz += n*w;
    gl_Position = projectionMatrix*mv;
  }`,
  fragmentShader: `uniform vec3 col; void main(){ gl_FragColor = vec4(col,1.0); }`,
  side: THREE.BackSide,
});

// ---------- geometry cache ----------
const geoCache = new Map<string, THREE.BufferGeometry>();
const inkCache = new Map<THREE.BufferGeometry, THREE.BufferGeometry>();
export function geo(key: string, make: () => THREE.BufferGeometry) {
  let g = geoCache.get(key);
  if (!g) {
    g = make();
    geoCache.set(key, g);
  }
  return g;
}
export function inkGeo(g: THREE.BufferGeometry) {
  let o = inkCache.get(g);
  if (!o) {
    const c = g.clone();
    c.deleteAttribute('normal');
    if (c.getAttribute('uv')) c.deleteAttribute('uv');
    if (c.getAttribute('uv1')) c.deleteAttribute('uv1');
    const m = mergeVertices(c, 1e-3);
    m.computeVertexNormals();
    o = m;
    inkCache.set(g, o);
  }
  return o;
}
export const BOX = (w: number, h: number, d: number) => geo(`b${w},${h},${d}`, () => new THREE.BoxGeometry(w, h, d));
export const SPH = (r = 1, seg = 24) => geo(`s${r},${seg}`, () => new THREE.SphereGeometry(r, seg, Math.round(seg * 0.75)));
export const CYL = (rt: number, rb: number, h: number, seg = 20) =>
  geo(`c${rt},${rb},${h},${seg}`, () => new THREE.CylinderGeometry(rt, rb, h, seg));
export const UNITCYL = () => geo('ucyl', () => new THREE.CylinderGeometry(1, 1, 1, 14));
export const CONE = (r: number, h: number) => geo(`cone${r},${h}`, () => new THREE.ConeGeometry(r, h, 20));
export const TORUS = (r: number, t: number, arcA = PI * 2) =>
  geo(`t${r},${t},${arcA}`, () => new THREE.TorusGeometry(r, t, 10, 24, arcA));
export const HEMI = (r: number) => geo(`hemi${r}`, () => new THREE.SphereGeometry(r, 24, 12, 0, PI * 2, 0, PI / 2));

// direction helpers
export function quatFromTo(a: V3, b: V3) {
  const d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
  const len = d.length();
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
  return {q, len, mid: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2] as V3};
}
// deterministic hash
export const hash = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};
