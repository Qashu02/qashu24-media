import React, {useMemo} from 'react';
import * as THREE from 'three';
import {T} from './parts';
import {BOX, SPH, CYL, CONE, TORUS, V3, PI, hash} from './lib';

export const B = ({x0, x1, y0, y1, z0, z1, c, ink = true}: {x0: number; x1: number; y0: number; y1: number; z0: number; z1: number; c: string; ink?: boolean}) => (
  <T g={BOX(+(x1 - x0).toFixed(3), +(y1 - y0).toFixed(3), +(z1 - z0).toFixed(3))} c={c} p={[(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]} ink={ink} />
);

// violet winter dusk, warm glow low in the west (-x)
export const Sky: React.FC = () => {
  const sky = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        vertexShader: `varying vec3 vp; void main(){ vp = normalize(position); vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.0); gl_Position = p.xyww; }`,
        fragmentShader: `varying vec3 vp; void main(){
          float h = clamp(vp.y,0.0,1.0);
          vec3 top = vec3(0.22,0.2,0.52); vec3 mid = vec3(0.6,0.42,0.72); vec3 hor = vec3(1.0,0.66,0.52);
          float w = pow(max(dot(normalize(vec3(vp.x,0.0,vp.z)+1e-4), normalize(vec3(-0.5,0.0,-0.86))),0.0), 3.0);
          vec3 c = mix(mix(mid, hor, w), mid, smoothstep(0.0,0.18,h)); c = mix(c, top, smoothstep(0.15,0.7,h));
          float st = step(0.9985, fract(sin(dot(floor(vp*420.0), vec3(12.9898,78.233,37.719)))*43758.5453));
          c += vec3(st)*smoothstep(0.35,0.7,h)*0.8;
          if (vp.y < 0.0) c = mix(hor*0.9, vec3(0.75,0.78,0.92), clamp(-vp.y*4.0,0.0,1.0));
          gl_FragColor = vec4(c,1.0);}`,
      }),
    [],
  );
  return (
    <mesh material={sky} renderOrder={-10} frustumCulled={false}>
      <sphereGeometry args={[1, 32, 16]} />
    </mesh>
  );
};

export const Spruce: React.FC<{p: V3; s?: number; r?: number}> = ({p, s = 1, r = 0}) => (
  <group position={p} scale={s} rotation={[0, r, 0]}>
    <T g={CYL(0.16, 0.22, 1.2, 8)} c="#5a3a26" p={[0, 0.6, 0]} />
    {[0, 1, 2, 3].map((i) => (
      <group key={i}>
        <T g={CONE(1.5 - i * 0.32, 1.6)} c={i % 2 ? '#2f6a4e' : '#2a5e46'} p={[0, 1.4 + i * 1.05, 0]} />
        <T g={CONE(1.2 - i * 0.28, 0.5)} c="#f4f6ff" p={[0, 1.95 + i * 1.05, 0]} ink={false} />
      </group>
    ))}
  </group>
);
const Drift: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <T g={SPH(1, 10)} c="#eef2ff" p={p} s={[s, s * 0.35, s * 0.8]} />;
const Rock: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => (
  <group position={p}>
    <T g={SPH(1, 7)} c="#7d7a8c" s={[s, s * 0.6, s * 0.85]} />
    <T g={SPH(1, 7)} c="#f4f6ff" p={[0, s * 0.42, 0]} s={[s * 0.8, s * 0.25, s * 0.65]} ink={false} />
  </group>
);

export const Land: React.FC = () => {
  const deco = useMemo(() => {
    const a: {k: string; p: V3; s: number; r: number}[] = [];
    for (let i = 0; i < 160; i++) {
      const ang = hash(i) * PI * 2, rad = 9 + hash(i + 50) * 70;
      const x = Math.cos(ang) * rad, z = Math.sin(ang) * rad;
      if (z > 1 && z < 30 && Math.abs(x - 2) < 8) continue; // keep the yard + path open
      a.push({k: i % 9 === 0 ? 'r' : i % 7 === 0 ? 'd' : 't', p: [x, 0, z], s: 0.9 + hash(i + 9) * 0.9, r: hash(i + 3) * 6});
    }
    return a;
  }, []);
  return (
    <group>
      <mesh rotation={[-PI / 2, 0, 0]} receiveShadow position={[0, -0.01, 0]}>
        <planeGeometry args={[3000, 3000]} />
        <meshToonMaterial color="#dfe6fb" />
      </mesh>
      {/* trodden path from the forest to the door */}
      <mesh rotation={[-PI / 2, 0, 0]} receiveShadow position={[0.6, 0.03, 13]}>
        <planeGeometry args={[1.6, 20]} />
        <meshToonMaterial color="#c3c9e4" polygonOffset polygonOffsetFactor={-2} />
      </mesh>
      {deco.map((d, i) =>
        d.k === 't' ? <Spruce key={i} p={d.p} s={d.s} r={d.r} /> : d.k === 'r' ? <Rock key={i} p={[d.p[0], 0.1, d.p[2]]} s={d.s * 0.6} /> : <Drift key={i} p={d.p} s={d.s} />,
      )}
      {/* Bear Butte on the horizon + far ridges */}
      <group position={[-60, 0, -520]}>
        <T g={CONE(170, 150)} c="#6b62a0" p={[0, 75, 0]} s={[1, 1, 0.7]} />
        <T g={CONE(60, 36)} c="#eef0ff" p={[0, 132, 0]} s={[1, 1, 0.7]} ink={false} />
      </group>
      {[-400, -200, 160, 380].map((x, i) => (
        <T key={'ri' + i} g={SPH(1, 12)} c={i % 2 ? '#5a5a96' : '#4e5490'} p={[x, 0, -620 + i * 30]} s={[220, 70 + i * 10, 80]} ink={false} />
      ))}
      {[[-300, 200], [320, 120], [0, 600]].map(([x, z], i) => (
        <T key={'r2' + i} g={SPH(1, 12)} c="#5a5a96" p={[x, 0, z]} s={[200, 60, 90]} ink={false} />
      ))}
    </group>
  );
};

// log cabin: interior x -4..4, z -3.5..2.5, floor top FLOOR; door gap in the front wall x -0.55..0.55
export const FLOOR = 0.25;
const logC = ['#8a5a34', '#7a4e2c'];
const LogWallX: React.FC<{x0: number; x1: number; z: number; y0?: number; n?: number; gap?: [number, number, number]}> = ({x0, x1, z, y0 = 0.2, n = 9, gap}) => {
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const y = y0 + i * 0.3 + 0.15;
    const segs: [number, number][] = gap && y < gap[2] ? [[x0, gap[0]], [gap[1], x1]] : [[x0, x1]];
    segs.forEach(([a, b], k) => out.push(<T key={i + '-' + k} g={CYL(0.16, 0.16, +(b - a).toFixed(3), 10)} c={logC[i % 2]} p={[(a + b) / 2, y, z]} r={[0, 0, PI / 2]} />));
  }
  return <>{out}</>;
};
const LogWallZ: React.FC<{z0: number; z1: number; x: number; y0?: number; n?: number}> = ({z0, z1, x, y0 = 0.2, n = 9}) => (
  <>
    {Array.from({length: n}).map((_, i) => (
      <T key={i} g={CYL(0.16, 0.16, +(z1 - z0).toFixed(3), 10)} c={logC[(i + 1) % 2]} p={[x, y0 + i * 0.3, (z0 + z1) / 2]} r={[PI / 2, 0, 0]} />
    ))}
  </>
);

export const CH = 2.95; // wall height
export const Cabin: React.FC<{door: number; roof?: boolean}> = ({door, roof = true}) => (
  <group>
    {/* floor boards */}
    <B x0={-4.2} x1={4.2} y0={0} y1={FLOOR} z0={-3.7} z1={2.7} c="#6b4426" />
    {Array.from({length: 11}).map((_, i) => (
      <B key={'fb' + i} x0={-4.0} x1={4.0} y0={FLOOR} y1={FLOOR + 0.008} z0={-3.5 + i * 0.58} z1={-3.47 + i * 0.58} c="#4a2e1a" ink={false} />
    ))}
    {/* walls */}
    <LogWallX x0={-4.4} x1={4.4} z={-3.7} />
    <LogWallX x0={-4.4} x1={4.4} z={2.7} gap={[-0.55, 0.55, 2.2]} />
    <LogWallZ z0={-3.9} z1={2.9} x={-4.2} y0={0.35} />
    <LogWallZ z0={-3.9} z1={2.9} x={4.2} y0={0.35} />
    {/* door lintel + door (hinged at x -0.55, opens inward with negative angle) */}
    <B x0={-0.62} x1={0.62} y0={2.2} y1={2.4} z0={2.5} z1={2.9} c="#5a3a22" />
    <group position={[-0.55, FLOOR, 2.62]} rotation={[0, door, 0]}>
      <T g={BOX(1.08, 1.95, 0.08)} c="#a8713f" p={[0.54, 0.98, 0]} />
      {[0.3, 1.0, 1.6].map((y) => <T key={y} g={BOX(1.0, 0.1, 0.1)} c="#7a4e2c" p={[0.54, y, 0.05]} ink={false} />)}
    </group>
    {/* glowing window (front, right) */}
    <T g={BOX(1.0, 0.8, 0.36)} c="#ffcf6a" flat p={[2.3, 1.55, 2.7]} />
    <T g={BOX(1.15, 0.08, 0.42)} c="#5a3a22" p={[2.3, 1.98, 2.7]} />
    <T g={BOX(1.15, 0.08, 0.42)} c="#5a3a22" p={[2.3, 1.13, 2.7]} />
    <T g={BOX(0.06, 0.8, 0.4)} c="#5a3a22" p={[2.3, 1.55, 2.7]} ink={false} />
    {roof && (
      <>
        {[-1, 1].map((s) => (
          <group key={'rf' + s} position={[0, CH + 0.95, -0.5 + s * 1.85]} rotation={[s * 0.48, 0, 0]}>
            <T g={BOX(9.6, 0.16, 4.2)} c="#5a3a22" />
            <T g={BOX(9.7, 0.18, 4.25)} c="#f4f6ff" p={[0, 0.17, 0]} />
          </group>
        ))}
        {[-4.25, 4.25].map((x) => (
          <T key={'gb' + x} g={CONE(3.0, 1.9, )} c="#7a4e2c" p={[x, CH + 0.95, -0.5]} r={[0, PI / 4, 0]} s={[0.05, 1, 1.0]} />
        ))}
      </>
    )}
    {/* stone chimney on the west side */}
    <B x0={-4.95} x1={-4.4} y0={0} y1={5.2} z0={-2.9} z1={-2.2} c="#8f8aa0" />
    <B x0={-5.0} x1={-4.35} y0={5.2} y1={5.4} z0={-2.95} z1={-2.15} c="#6f6a80" />
    {/* ceiling (inside) */}
    <B x0={-4.1} x1={4.1} y0={CH + 0.08} y1={CH + 0.16} z0={-3.6} z1={2.6} c="#4a2e1a" ink={false} />
    {[-3, -1, 1, 3].map((x) => <T key={'bm' + x} g={BOX(0.22, 0.22, 6.2)} c="#5a3a22" p={[x, CH - 0.06, -0.5]} />)}
  </group>
);

// interior props
export const Stove: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={BOX(1.0, 0.75, 0.7)} c="#2d2d33" p={[0, 0.55, 0]} />
    <T g={BOX(1.1, 0.06, 0.8)} c="#3a3a44" p={[0, 0.95, 0]} />
    {[-0.3, 0.3].map((x) => <T key={x} g={CYL(0.05, 0.06, 0.2)} c="#2d2d33" p={[x, 0.1, 0]} />)}
    <T g={BOX(0.4, 0.28, 0.04)} c="#ff8a2a" flat p={[0, 0.5, 0.36]} />
    <T g={CYL(0.09, 0.09, 2.2, 10)} c="#2d2d33" p={[-0.25, 2.0, -0.2]} />
  </group>
);
export const Pot: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={CYL(0.24, 0.2, 0.3, 16)} c="#4a4a56" p={[0, 0.15, 0]} />
    <T g={CYL(0.22, 0.22, 0.02, 16)} c="#b8662e" p={[0, 0.28, 0]} ink={false} />
    {[0, 1, 2, 3, 4].map((i) => <T key={i} g={SPH(1, 8)} c={['#d9a441', '#e26a3a', '#6b9c4f'][i % 3]} p={[Math.cos(i * 1.3) * 0.1, 0.29, Math.sin(i * 1.3) * 0.1]} s={0.04} ink={false} />)}
    <T g={TORUS(0.26, 0.015, PI)} c="#2d2d33" p={[0, 0.3, 0]} />
  </group>
);
export const Table: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={BOX(1.7, 0.08, 1.0)} c="#a8713f" p={[0, 0.78, 0]} />
    {[[-0.75, -0.42], [0.75, -0.42], [-0.75, 0.42], [0.75, 0.42]].map(([x, z], i) => <T key={i} g={BOX(0.08, 0.78, 0.08)} c="#7a4e2c" p={[x, 0.39, z]} />)}
    <T g={CYL(0.16, 0.12, 0.05, 14)} c="#e9e2d2" p={[-0.3, 0.845, 0.15]} />
    <T g={CYL(0.05, 0.05, 0.16, 10)} c="#c9a24e" p={[0.5, 0.9, -0.2]} />
    <T g={SPH(1, 8)} c="#ffe28a" flat p={[0.5, 1.02, -0.2]} s={[0.03, 0.06, 0.03]} ink={false} />
  </group>
);
export const Chair: React.FC<{p: V3; yaw?: number; tip?: number}> = ({p, yaw = 0, tip = 0}) => (
  <group position={p} rotation={[0, yaw, 0]}>
    <group position={[0, 0, -0.24]} rotation={[-tip, 0, 0]}>
      <group position={[0, 0, 0.24]}>
        <T g={BOX(0.48, 0.06, 0.48)} c="#8a5a34" p={[0, 0.48, 0]} />
        {[-0.19, 0.19].map((a) => [-0.19, 0.19].map((b) => <T key={a + ',' + b} g={BOX(0.05, 0.48, 0.05)} c="#5a3a22" p={[a, 0.24, b]} ink={false} />))}
        <T g={BOX(0.48, 0.55, 0.05)} c="#8a5a34" p={[0, 0.8, -0.22]} />
      </group>
    </group>
  </group>
);
export const Rug: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    {['#e2b23a', '#c23a2e', '#4f8a4a', '#e2b23a', '#c23a2e', '#4f8a4a'].map((c, i) => (
      <mesh key={i} rotation={[-PI / 2, 0, 0]} position={[0, 0.02 + i * 0.003, 0]} receiveShadow scale={[1, 0.7, 1]}>
        <ringGeometry args={[i === 0 ? 0 : 0.1 + i * 0.3, 0.4 + i * 0.3, 40]} />
        <meshToonMaterial color={c} polygonOffset polygonOffsetFactor={-1 - i} polygonOffsetUnits={-2} />
      </mesh>
    ))}
  </group>
);
export const Shelf: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={BOX(1.6, 0.06, 0.35)} c="#7a4e2c" p={[0, 0, 0]} />
    {['#c9a24e', '#3f7a4a', '#e9e2d2', '#8a3a2a', '#3a4a7a'].map((c, i) => <T key={i} g={CYL(0.08, 0.09, 0.26 + (i % 2) * 0.1, 10)} c={c} p={[-0.6 + i * 0.3, 0.16 + (i % 2) * 0.05, 0]} />)}
  </group>
);
export const Lantern: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={CYL(0.1, 0.12, 0.26, 10)} c="#ffd27a" flat p={[0, 0, 0]} />
    <T g={CONE(0.14, 0.12)} c="#3a3a44" p={[0, 0.19, 0]} />
    <T g={CYL(0.01, 0.01, 0.4)} c="#333333" p={[0, 0.45, 0]} ink={false} />
  </group>
);
export const Pistol: React.FC<{p: V3; r: V3; s?: number}> = ({p, r, s = 1}) => (
  <group position={p} rotation={r} scale={s}>
    <T g={CYL(0.035, 0.035, 0.42, 10)} c="#8f969e" p={[0, 0, 0.18]} r={[PI / 2, 0, 0]} />
    <T g={CYL(0.08, 0.08, 0.12, 10)} c="#6b7078" p={[0, 0, -0.02]} r={[PI / 2, 0, 0]} />
    <T g={BOX(0.07, 0.24, 0.1)} c="#7a4e2c" p={[0, -0.13, -0.12]} r={[-0.35, 0, 0]} />
  </group>
);
export const MilkCan: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={CYL(0.14, 0.16, 0.38, 14)} c="#b8c2cc" p={[0, 0.19, 0]} />
    <T g={CYL(0.08, 0.13, 0.12, 14)} c="#b8c2cc" p={[0, 0.44, 0]} />
    <T g={CYL(0.09, 0.09, 0.06, 14)} c="#8a949e" p={[0, 0.52, 0]} />
  </group>
);
export const RopeCoil: React.FC<{p: V3; n?: number; r?: V3; rad?: number}> = ({p, n = 4, r = [0, 0, 0], rad = 0.2}) => (
  <group position={p} rotation={r}>
    {Array.from({length: n}).map((_, i) => <T key={i} g={TORUS(+(rad - i * 0.01).toFixed(3), 0.025)} c="#e6d6a8" p={[0, 0, i * 0.05]} r={[0, 0, i]} />)}
  </group>
);
export const HitchPost: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <B x0={-1.3} x1={1.3} y0={1.0} y1={1.12} z0={-0.06} z1={0.06} c="#6b4426" />
    {[-1.2, 1.2].map((x) => <B key={x} x0={x - 0.07} x1={x + 0.07} y0={0} y1={1.12} z0={-0.07} z1={0.07} c="#6b4426" />)}
    <T g={BOX(2.6, 0.05, 0.16)} c="#f4f6ff" p={[0, 1.15, 0]} ink={false} />
  </group>
);

// dark horse, toon-built; t = frame, walk = gait amount
export const Horse: React.FC<{p: V3; yaw: number; t: number; walk?: number}> = ({p, yaw, t, walk = 0}) => {
  const col = '#3a2620', mane = '#14100f';
  const ph = t * 0.35;
  return (
    <group position={p} rotation={[0, yaw, 0]}>
      <T g={SPH(1, 18)} c={col} p={[0, 1.35, 0]} s={[0.42, 0.45, 1.0]} />
      {[[-0.22, 0.65], [0.22, 0.65], [-0.22, -0.65], [0.22, -0.65]].map(([x, z], i) => (
        <group key={i} position={[x, 1.2, z]} rotation={[Math.sin(ph + (i % 3) * PI) * 0.4 * walk, 0, 0]}>
          <T g={CYL(0.08, 0.06, 1.2, 8)} c={col} p={[0, -0.6, 0]} />
          <T g={CYL(0.08, 0.09, 0.1, 8)} c="#14100f" p={[0, -1.18, 0]} ink={false} />
        </group>
      ))}
      <group position={[0, 1.6, 0.85]} rotation={[0.75 + 0.05 * Math.sin(t * 0.08), 0, 0]}>
        <T g={CYL(0.2, 0.26, 0.9, 12)} c={col} p={[0, 0.4, 0]} />
        <T g={BOX(0.06, 0.8, 0.14)} c={mane} p={[0, 0.42, -0.2]} />
        <group position={[0, 0.85, 0.05]} rotation={[0.9, 0, 0]}>
          <T g={CYL(0.13, 0.18, 0.62, 12)} c={col} p={[0, 0.25, 0]} />
          <T g={SPH(1, 10)} c="#ffffff" p={[0.15, 0.02, 0.0]} s={0.035} flat ink={false} />
          <T g={SPH(1, 10)} c="#ffffff" p={[-0.15, 0.02, 0.0]} s={0.035} flat ink={false} />
          <T g={CONE(0.06, 0.18)} c={col} p={[0.08, -0.1, -0.1]} r={[-2.4, 0, 0]} />
          <T g={CONE(0.06, 0.18)} c={col} p={[-0.08, -0.1, -0.1]} r={[-2.4, 0, 0]} />
        </group>
      </group>
      <T g={CYL(0.05, 0.1, 0.8, 8)} c={mane} p={[0, 1.15, -1.05]} r={[0.5 + 0.1 * Math.sin(t * 0.1), 0, 0]} />
      <T g={BOX(0.86, 0.12, 0.6)} c="#8a3a2a" p={[0, 1.8, -0.05]} />
    </group>
  );
};

// falling snow around a centre point (deterministic), one instanced mesh
let snowMesh: THREE.InstancedMesh | null = null;
export const Snow: React.FC<{c: V3; f: number; n?: number; r?: number}> = ({c, f, n = 600, r = 8}) => {
  if (!snowMesh) {
    snowMesh = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 6, 4), new THREE.MeshBasicMaterial({color: '#ffffff'}), n);
    snowMesh.frustumCulled = false;
  }
  const o = new THREE.Object3D();
  const span = r * 2;
  const wrap = (v: number, base: number) => base - r + ((((v - base + r) % span) + span) % span);
  for (let i = 0; i < n; i++) {
    const sp = 0.012 + hash(i + 7) * 0.012;
    o.position.set(wrap(hash(i) * span + Math.sin(f * 0.03 + i) * 0.3, c[0]), wrap(hash(i + 5) * span - f * sp * 2, c[1]), wrap(hash(i + 3) * span, c[2]));
    o.scale.setScalar(0.012 + hash(i + 11) * 0.02);
    o.updateMatrix();
    snowMesh.setMatrixAt(i, o.matrix);
  }
  snowMesh.instanceMatrix.needsUpdate = true;
  return <primitive object={snowMesh} />;
};
