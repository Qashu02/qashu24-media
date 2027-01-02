import * as THREE from 'three';
export { THREE };
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const sm = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
export const eo = k => 1 - Math.pow(1 - clamp(k), 3);
export const vl = (a, b, k) => a.clone().lerp(b, k);
export function rng(s) { let a = s * 7919 + 13; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// ---------- paper
const pc = document.createElement('canvas'); pc.width = pc.height = 512;
{ const g = pc.getContext('2d'), r = rng(5), im = g.createImageData(512, 512); for (let i = 0; i < 512 * 512; i++) { const v = 222 + r() * 33; im.data.set([v, v, v, 255], i * 4); } g.putImageData(im, 0, 0);
  g.globalAlpha = .22; for (let i = 0; i < 1500; i++) { g.strokeStyle = r() > .5 ? '#fff' : '#a89f90'; g.lineWidth = .5 + r(); g.beginPath(); const x = r() * 512, y = r() * 512, a = r() * 6.3, l = 5 + r() * 22; g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5 + r() * 6, y + Math.sin(a) * l * .5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  g.globalAlpha = .10; for (let i = 0; i < 60; i++) { const x = r() * 512, y = r() * 512, R = 20 + r() * 70, q = g.createRadialGradient(x, y, 0, x, y, R); q.addColorStop(0, r() > .5 ? '#8f8674' : '#ffffff'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(x - R, y - R, 2 * R, 2 * R); } }
const PT = new THREE.CanvasTexture(pc); PT.wrapS = PT.wrapT = THREE.RepeatWrapping; PT.colorSpace = THREE.NoColorSpace;
export function card(color, o = {}) {
  const { ps = .25, win = 0, ...rest } = o;
  const m = new THREE.MeshStandardMaterial({ color, roughness: 1, metalness: 0, flatShading: true, side: THREE.DoubleSide, ...rest });
  m.onBeforeCompile = s => {
    s.uniforms.uPT = { value: PT }; s.uniforms.uPS = { value: ps }; s.uniforms.uWin = { value: win };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOb; varying vec3 vWo;').replace('#include <begin_vertex>', `#include <begin_vertex>
      vOb = position; vec4 wq = vec4(position,1.);
      #ifdef USE_INSTANCING
      wq = instanceMatrix * wq; vOb = wq.xyz;
      #endif
      vWo = (modelMatrix * wq).xyz;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vOb; varying vec3 vWo; uniform sampler2D uPT; uniform float uPS, uWin;
      float h21(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }`)
      .replace('#include <map_fragment>', `#include <map_fragment>
      vec3 fn = normalize(cross(dFdx(vOb), dFdy(vOb))); vec3 an = abs(fn);
      vec3 pp = vOb * uPS; float pn = texture2D(uPT, an.y>.6 ? pp.xz : (an.x>an.z ? pp.zy : pp.xy)).r;
      diffuseColor.rgb *= mix(1., pn, .9);`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
      if (uWin > 0. && an.y < .5) { vec2 q = vec2((an.x>an.z ? vOb.z : vOb.x)/3.4, vOb.y/3.3); vec2 id = floor(q), f = fract(q); float h = h21(id + floor(vOb.xz/40.)*7.);
        float w = step(.22,f.x)*step(f.x,.78)*step(.25,f.y)*step(f.y,.8)*step(1.,id.y);
        diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*.34, w);
        totalEmissiveRadiance += w * step(1.-uWin, h) * mix(vec3(1.,.50,.13), vec3(1.,.70,.30), fract(h*37.)) * (.42+.5*fract(h*91.)); }`);
  };
  m.customProgramCacheKey = () => 'card' + (win > 0 ? 1 : 0); return m;
}
export const EDGE = new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: .32 });
export function mesh(geo, mat, edge = true, cast = true) { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = true; if (edge) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 28), EDGE); m.add(e); } return m; }
export const box = (w, h, d, mat, x = 0, y = 0, z = 0, edge = true) => { const m = mesh(new THREE.BoxGeometry(w, h, d), mat, edge); m.position.set(x, y, z); return m; };
export function cyl(r1, r2, h, mat, n = 12, axis = 'y', edge = false) { const g = new THREE.CylinderGeometry(r1, r2, h, n); if (axis == 'z') g.rotateX(Math.PI / 2); if (axis == 'x') g.rotateZ(-Math.PI / 2); return mesh(g, mat, edge); }
/** loft along z: sections [z, w, h, y, squareness] */
export function loft(S, mat, n = 14, edge = true) {
  const P = [], ring = S.map(([z, w, h, y = 0, q = 2.4]) => Array.from({ length: n }, (_, i) => { const a = (i + .5) / n * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), k = Math.pow(Math.pow(Math.abs(c), q) + Math.pow(Math.abs(s), q), -1 / q); return V(c * k * w / 2, y + s * k * h / 2, z); }));
  const tri = (a, b, c) => P.push(a.x, a.y, a.z, b.x, b.y, b.z, c.x, c.y, c.z);
  for (let j = 0; j < ring.length - 1; j++) for (let i = 0; i < n; i++) { const a = ring[j][i], b = ring[j][(i + 1) % n], c = ring[j + 1][i], d = ring[j + 1][(i + 1) % n]; tri(a, c, b); tri(b, c, d); }
  for (const [r, f] of [[ring[0], 1], [ring.at(-1), -1]]) { const c = r.reduce((a, b) => a.add(b), V(0, 0, 0)).multiplyScalar(1 / n); for (let i = 0; i < n; i++) f > 0 ? tri(c, r[i], r[(i + 1) % n]) : tri(c, r[(i + 1) % n], r[i]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); return mesh(g, mat, edge);
}
/** flat panel from (x,z) outline, thickness th; mirrored to the other side too */
export function wing(pts, th, mat, y = 0, tipY = 0) {
  const G = new THREE.Group(), xs = pts.map(p => p[0]), x0 = Math.min(...xs), x1 = Math.max(...xs);
  for (const s of [1, -1]) { const sh = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x * s, z))); const g = new THREE.ExtrudeGeometry(sh, { depth: th, bevelEnabled: false }); g.rotateX(Math.PI / 2); g.translate(0, th / 2, 0); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, p.getY(i) + y + tipY * (Math.abs(p.getX(i)) - x0) / (x1 - x0)); G.add(mesh(g, mat)); } return G;
}
/** upright fin from (z,y) outline */
export function fin(pts, th, mat, x = 0, cant = 0, both = false) { const G = new THREE.Group(); for (const s of both ? [1, -1] : [1]) { const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([z, y]) => new THREE.Vector2(-z, y))), { depth: th, bevelEnabled: false }); g.translate(0, 0, -th / 2); g.rotateY(Math.PI / 2); const m = mesh(g, mat); m.position.x = x * s; m.rotation.z = -cant * s; G.add(m); } return G; }
// ---------- glow / fire
const gc = document.createElement('canvas'); gc.width = gc.height = 128; { const g = gc.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(.18, 'rgba(255,255,255,.62)'); q.addColorStop(.45, 'rgba(255,255,255,.16)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); }
const GT = new THREE.CanvasTexture(gc);
export function glow(color, size, op = 1) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: GT, color, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); s.scale.setScalar(size); return s; }
const fireMat = () => new THREE.ShaderMaterial({ vertexShader: `varying vec3 vP; varying vec3 vC; void main(){ vec4 p = vec4(position,1.); vC = vec3(1.);
  #ifdef USE_INSTANCING
  p = instanceMatrix * p;
  #endif
  #ifdef USE_INSTANCING_COLOR
  vC = instanceColor;
  #endif
  vec4 mv = modelViewMatrix * p; vP = mv.xyz; gl_Position = projectionMatrix * mv; }`, fragmentShader: `varying vec3 vP; varying vec3 vC; void main(){ vec3 n = normalize(cross(dFdx(vP), dFdy(vP))); float d = abs(dot(n, normalize(-vP))); vec3 c = mix(vC*vec3(.62,.22,.12), vC*vec3(1.15,1.08,1.), pow(d,1.9)); gl_FragColor = vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }` });
const ICO = new THREE.IcosahedronGeometry(1, 1);
const ramp = [[0, [2.6, 2.2, 1.5]], [.07, [2.1, 1.35, .42]], [.22, [1.75, .72, .12]], [.5, [1.05, .28, .06]], [.8, [.42, .13, .07]], [1, [.2, .12, .1]]];
export function fireCol(k, c = new THREE.Color()) { for (let i = 1; i < ramp.length; i++) if (k <= ramp[i][0]) { const a = ramp[i - 1], b = ramp[i], u = (k - a[0]) / (b[0] - a[0]); return c.setRGB(...a[1].map((v, j) => lerp(v, b[1][j], u))); } return c.setRGB(...ramp.at(-1)[1]); }
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E3 = new THREE.Euler(), ZERO = new THREE.Matrix4().makeScale(0, 0, 0), CC = new THREE.Color();
export const setI = (im, i, p, s, rx = 0, ry = 0, rz = 0) => im.setMatrixAt(i, M4.compose(p, Q.setFromEuler(E3.set(rx, ry, rz)), typeof s == 'number' ? V(s, s, s) : s));
export class Boom {
  constructor(t0, pos, size, o = {}) {
    Object.assign(this, { t0, pos, size, air: false, smoke: 1, dur: 1, ring: false, debris: 26, sm: 0x6b625a }, o); this.g = new THREE.Group(); this.g.position.copy(pos); const r = rng(o.seed ?? t0 * 31 + pos.x);
    this.N = 24; this.M = 20; this.D = this.debris;
    const dir = () => { const a = r() * 6.283, u = this.air ? r() * 2 - 1 : Math.pow(r(), .8), c = Math.sqrt(1 - u * u); return V(Math.cos(a) * c, u, Math.sin(a) * c); };
    this.f = Array.from({ length: this.N }, () => ({ d: dir(), k: .25 + .75 * r(), s: .32 + .3 * r(), a: r() * 6, l: .75 + .5 * r() })); this.s = Array.from({ length: this.M }, () => ({ d: dir(), k: .2 + .8 * r(), s: .35 + .4 * r(), a: r() * 6, l: r() })); this.q = Array.from({ length: this.D }, () => ({ d: dir(), v: 1.3 + 2.2 * r(), a: r() * 6, w: 4 + 12 * r(), s: .5 + r(), hot: r() > .45 }));
    this.fm = new THREE.InstancedMesh(ICO, fireMat(), this.N); for (let i = 0; i < this.N; i++) this.fm.setColorAt(i, CC.set(1, 1, 1)); this.sm_ = new THREE.InstancedMesh(ICO, card(this.sm, { ps: .25 / Math.max(1, size * .2), emissive: 0x3a2f28, emissiveIntensity: .5 }), this.M); this.sm_.castShadow = true;
    this.dm = new THREE.InstancedMesh(new THREE.BoxGeometry(1, .08, .7), new THREE.MeshBasicMaterial({ color: 0xffffff }), this.D); for (let i = 0; i < this.D; i++) this.dm.setColorAt(i, CC.set(1, 1, 1)); this.gl = glow(0xffb060, size * 7); this.gl.position.y = this.air ? 0 : size * .4;
    this.g.add(this.fm, this.sm_, this.dm, this.gl); for (const m of [this.fm, this.sm_, this.dm]) m.frustumCulled = false;
    if (this.ring) { this.rm = new THREE.Mesh(new THREE.RingGeometry(.86, 1, 72), new THREE.MeshBasicMaterial({ color: 0xffe6c0, transparent: true, side: THREE.DoubleSide, depthWrite: false, fog: false })); this.rm.rotation.x = -Math.PI / 2; this.rm.position.y = .6; this.g.add(this.rm); }
  }
  at(t) {
    const a = (t - this.t0) / this.dur; this.g.visible = a >= 0; this.L = 0; if (a < 0) return; const S = this.size;
    this.f.forEach((f, i) => { const k = clamp(a / (1.05 * f.l)), R = S * .8 * f.k * eo(a * 2.6), s = S * f.s * eo(a * 6) * (k > .5 ? Math.max(0, 1 - Math.pow((k - .5) * 2, 2)) : 1); const p = f.d.clone().multiplyScalar(R); p.y += S * .55 * a * a + (this.air ? 0 : S * .15); if (s <= 0.001) this.fm.setMatrixAt(i, ZERO); else setI(this.fm, i, p, s, f.a + a, f.a, a * .6); this.fm.setColorAt(i, fireCol(clamp(k * 1.05), CC)); });
    this.s.forEach((f, i) => { const b = a - .16 - f.l * .18; if (b <= 0 || !this.smoke) return this.sm_.setMatrixAt(i, ZERO); const R = S * (.55 + .55 * eo(b)) * f.k, s = S * f.s * this.smoke * eo(b * 1.5) * (1 + .22 * b) * Math.max(0, 1 - Math.max(0, b - 2.6) / 2.5), p = f.d.clone().multiplyScalar(R); p.y = this.air ? p.y + b * S * .1 : p.y * .8 + S * (.2 + 1.5 * eo(b * .35) * f.l * 1.6); setI(this.sm_, i, p, s, f.a + b * .3, f.a, 0); });
    this.q.forEach((f, i) => { const p = f.d.clone().multiplyScalar(S * f.v * 1.15 * eo(a * .9)); p.y += S * (f.v * .45 * a - 1.5 * a * a); const s = S * .075 * f.s * clamp(1.8 - a); if (s <= 0 || (!this.air && p.y < 0)) return this.dm.setMatrixAt(i, ZERO); setI(this.dm, i, p, s, a * f.w, f.a, a * f.w * .7); this.dm.setColorAt(i, f.hot ? fireCol(clamp(a * .55 + .08), CC) : CC.setRGB(.62, .56, .48)); });
    for (const m of [this.fm, this.sm_, this.dm]) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
    this.L = a < .05 ? a / .05 : Math.exp(-(a - .05) * 3.4); this.gl.material.opacity = clamp(this.L * .62); this.gl.scale.setScalar(S * (4 + 5 * eo(a * 3)));
    if (this.rm) { const k = a / 1.5; this.rm.scale.setScalar(S * (.4 + 6.5 * eo(k * .9))); this.rm.material.opacity = .6 * clamp(1 - k); }
  }
}
/** smoke + flame trail along path p(s), s = time; from ta */
export class Trail {
  constructor(p, ta, o = {}) { Object.assign(this, { p, ta, n: 70, life: 1.6, r0: .35, r1: 1.5, col: 0xcfc6ba, tb: 1e9, em: .12, jit: .35 }, o); this.m = new THREE.InstancedMesh(ICO, card(this.col, { emissive: this.col, emissiveIntensity: this.em }), this.n); this.m.frustumCulled = false; const r = rng(ta * 17 + 3); this.j = Array.from({ length: 97 }, () => V(r() - .5, r() - .5, r() - .5)); this.h = new THREE.InstancedMesh(ICO, fireMat(), 12); for (let i = 0; i < 12; i++) this.h.setColorAt(i, CC.set(1, 1, 1)); this.h.frustumCulled = false; this.g = new THREE.Group(); this.g.add(this.m, this.h); this.flame = o.flame ?? 1; }
  at(t) {
    const end = Math.min(t, this.tb), dt = this.life / this.n, k0 = Math.ceil(end / dt); this.g.visible = t > this.ta;
    for (let i = 0; i < this.n; i++) { const id = k0 - i, s = id * dt, age = t - s; if (s < this.ta || s > end || age < .03 || age > this.life) { this.m.setMatrixAt(i, ZERO); continue; } const q = this.p(s), j = this.j[((id % 97) + 97) % 97], r = lerp(this.r0, this.r1, eo(age / this.life)) * (1 - Math.pow(age / this.life, 4)); q.addScaledVector(j, r * this.jit * 2); setI(this.m, i, q, r, id, id * 1.7, 0); }
    for (let i = 0; i < 12; i++) { const s = t - i * .0065 * this.flame, k = i / 12; if (s < this.ta || t > this.tb) { this.h.setMatrixAt(i, ZERO); continue; } setI(this.h, i, this.p(s), this.r0 * (1.15 - k * .75) * 1.1, i, i * 2 + t * 30, 0); this.h.setColorAt(i, fireCol(.05 + k * .5, CC)); }
    this.m.instanceMatrix.needsUpdate = this.h.instanceMatrix.needsUpdate = true; this.h.instanceColor.needsUpdate = true;
  }
}
/** anti-aircraft tracers */
export class Tracers { constructor(src, dir, o = {}) { this.o = { n: 46, v: 260, rate: 9, col: [3, 1.1, .35], sp: .05, len: 7, w: .5, ...o }; this.s = src; this.d = dir.normalize(); const c = this.o.col; this.m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: new THREE.Color(...c), fog: false }), this.o.n); this.m.frustumCulled = false; this.g = this.m; }
  at(t) { const o = this.o; for (let i = 0; i < o.n; i++) { const id = Math.floor(t * o.rate) - i, age = t - id / o.rate, burst = Math.sin(id * .55) > -.25; if (!burst) { this.m.setMatrixAt(i, ZERO); continue; } const r = rng(id * 3 + Math.round(this.s.x)), d = this.d.clone().add(V((r() - .5) * o.sp, (r() - .5) * o.sp, (r() - .5) * o.sp)).add(V(Math.sin(t * .8 - age) * .08, 0, 0)).normalize(), p = this.s.clone().addScaledVector(d, age * o.v); p.y -= 4.9 * age * age * 2; const q = new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), d); this.m.setMatrixAt(i, M4.compose(p, q, V(o.w, o.w, o.len * clamp(2.6 - age * .5)))); } this.m.instanceMatrix.needsUpdate = true; } }
// ---------- world
export function sky(top = 0x1d3a52, mid = 0x3f6076, hor = 0xc98f63, R = 3000, moon = V(-.5, .55, -.7)) { const g = new THREE.Group(); const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color(top) }, b: { value: new THREE.Color(mid) }, c: { value: new THREE.Color(hor) }, uT: { value: PT } }, vertexShader: 'varying vec3 d; void main(){ d = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: `varying vec3 d; uniform vec3 a,b,c; uniform sampler2D uT; void main(){ vec3 n = normalize(d); float h = n.y; vec3 k = mix(c,b,smoothstep(-.02,.20,h)); k = mix(k,a,smoothstep(.15,.75,h)); vec2 uv = vec2(atan(n.x,n.z)*2.,h*3.); k *= mix(.86,1.02,texture2D(uT,uv*2.).r); gl_FragColor = vec4(k,1.);
  #include <colorspace_fragment>
  }` }); g.add(new THREE.Mesh(new THREE.SphereGeometry(R, 40, 24), m));
  const r = rng(9), n = 260, st = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1), new THREE.MeshBasicMaterial({ color: 0xfff3d8, fog: false }), n); for (let i = 0; i < n; i++) { const a = r() * 6.283, h = .12 + .85 * r(), c = Math.sqrt(1 - h * h); setI(st, i, V(Math.cos(a) * c, h, Math.sin(a) * c).multiplyScalar(R * .95), R * (.0009 + .0016 * r() * r())); } st.frustumCulled = false; g.add(st);
  if (moon) { const p = moon.clone().normalize().multiplyScalar(R * .9), mo = new THREE.Mesh(new THREE.CircleGeometry(R * .05, 40), new THREE.MeshBasicMaterial({ color: 0xfff2d2, fog: false })); mo.position.copy(p); mo.lookAt(0, 0, 0); const gl = glow(0xffe2b0, R * .42, .4); gl.position.copy(p).multiplyScalar(1.06); g.add(mo, gl); } g.traverse(o => { o.renderOrder = -5; }); return g; }
export const noise2 = (() => { const r = rng(77), p = Array.from({ length: 4096 }, () => r()); const h = (x, y) => p[((x * 73 + y * 179) % 4096 + 4096) % 4096]; const n = (x, y) => { const i = Math.floor(x), j = Math.floor(y); let u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return lerp(lerp(h(i, j), h(i + 1, j), u), lerp(h(i, j + 1), h(i + 1, j + 1), u), v); }; return (x, y, o = 4) => { let s = 0, a = .5, f = 1; for (let i = 0; i < o; i++) { s += a * n(x * f, y * f); a *= .5; f *= 2.03; } return s; }; })();
export function terrain(w, d, sx, sz, fh, col, fcol) { const g = new THREE.PlaneGeometry(w, d, sx, sz); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, fh(p.getX(i), p.getZ(i))); let q = g; const mat = card(0xffffff, { ps: 8 / w, vertexColors: true }); q = g.toNonIndexed(); const P = q.attributes.position, C = new Float32Array(P.count * 3); for (let i = 0; i < P.count; i += 3) { const x = (P.getX(i) + P.getX(i + 1) + P.getX(i + 2)) / 3, y = (P.getY(i) + P.getY(i + 1) + P.getY(i + 2)) / 3, z = (P.getZ(i) + P.getZ(i + 1) + P.getZ(i + 2)) / 3, c = new THREE.Color(fcol ? fcol(x, y, z) : col); for (let k = 0; k < 3; k++) C.set([c.r, c.g, c.b], (i + k) * 3); } q.setAttribute('color', new THREE.BufferAttribute(C, 3)); q.computeVertexNormals(); return mesh(q, mat, false, false); }
export class Sea { constructor(w, seg, col = 0x3f7385, amp = .8, wl = 26) { this.g0 = new THREE.PlaneGeometry(w, w, seg, seg); this.g0.rotateX(-Math.PI / 2); this.amp = amp; this.wl = wl; this.m = mesh(this.g0, card(col, { ps: .02, roughness: .55 }), false, false); this.g = this.m; this.b = this.g0.attributes.position.array.slice(); }
  h(x, z, t) { const k = 6.283 / this.wl; return this.amp * (Math.sin((x * .8 + z * .5) * k + t * 1.6) * .5 + Math.sin((x * -.45 + z * .95) * k * 1.7 + t * 2.1) * .3 + Math.sin((x * .9 - z * .7) * k * 2.9 + t * 2.9) * .2); }
  at(t) { const p = this.g0.attributes.position, b = this.b, X = this.m.position.x, Z = this.m.position.z; for (let i = 0; i < p.count; i++) p.array[i * 3 + 1] = this.h(b[i * 3] + X, b[i * 3 + 2] + Z, t); p.needsUpdate = true; } }
export function clouds(n, spread, y, sc, seed = 3, col = 0x8fa6b2) { const r = rng(seed), g = new THREE.Group(), m = new THREE.InstancedMesh(ICO, card(col, { ps: .02, emissive: col, emissiveIntensity: .3 }), n * 6); let k = 0; for (let i = 0; i < n; i++) { const c = V((r() - .5) * spread, y + (r() - .5) * sc, (r() - .5) * spread); for (let j = 0; j < 6; j++) setI(m, k++, c.clone().add(V((r() - .5) * sc * 4, (r() - .5) * sc * .5, (r() - .5) * sc * 2)), V(sc * (1.2 + r()), sc * (.26 + .2 * r()), sc * (.9 + .6 * r())), r(), r() * 6, r()); } m.frustumCulled = false; g.add(m); return g; }
