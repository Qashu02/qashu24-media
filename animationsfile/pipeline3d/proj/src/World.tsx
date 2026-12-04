import React, {useMemo} from 'react';
import * as THREE from 'three';
import {T} from './parts';
import {BOX, SPH, CYL, CONE, TORUS, V3, PI, hash, geo} from './lib';

export const B = ({x0, x1, y0, y1, z0, z1, c, ink = true}: {x0: number; x1: number; y0: number; y1: number; z0: number; z1: number; c: string; ink?: boolean}) => (
  <T g={BOX(+(x1 - x0).toFixed(3), +(y1 - y0).toFixed(3), +(z1 - z0).toFixed(3))} c={c} p={[(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]} ink={ink} />
);

// golden-hour western sky
export const Sky: React.FC = () => {
  const sky = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        vertexShader: `varying vec3 vp; void main(){ vp = normalize(position); vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.0); gl_Position = p.xyww; }`,
        fragmentShader: `varying vec3 vp; void main(){
          float h = clamp(vp.y,0.0,1.0);
          vec3 top = vec3(0.36,0.52,0.86); vec3 mid = vec3(0.98,0.72,0.55); vec3 hor = vec3(1.0,0.86,0.62);
          vec3 c = mix(hor, mid, smoothstep(0.0,0.12,h)); c = mix(c, top, smoothstep(0.1,0.6,h));
          float sun = pow(max(dot(vp, normalize(vec3(-0.55,0.12,-0.83))),0.0), 220.0);
          c += vec3(1.0,0.9,0.6)*sun*1.2;
          if (vp.y < 0.0) c = mix(hor, vec3(0.85,0.6,0.45), clamp(-vp.y*4.0,0.0,1.0));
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

const Cactus: React.FC<{p: V3; s?: number; r?: number}> = ({p, s = 1, r = 0}) => (
  <group position={p} scale={s} rotation={[0, r, 0]}>
    <T g={CYL(0.22, 0.26, 2.4, 12)} c="#4f8a4a" p={[0, 1.2, 0]} />
    <T g={SPH(1, 12)} c="#4f8a4a" p={[0, 2.4, 0]} s={0.22} ink={false} />
    <T g={CYL(0.14, 0.15, 0.7, 10)} c="#4f8a4a" p={[0.42, 1.2, 0]} r={[0, 0, PI / 2]} />
    <T g={CYL(0.14, 0.14, 0.8, 10)} c="#4f8a4a" p={[0.75, 1.55, 0]} />
    <T g={CYL(0.13, 0.13, 0.5, 10)} c="#4f8a4a" p={[-0.36, 1.6, 0]} r={[0, 0, PI / 2]} />
    <T g={CYL(0.13, 0.13, 0.6, 10)} c="#4f8a4a" p={[-0.6, 1.9, 0]} />
  </group>
);
const Pear: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => (
  <group position={p} scale={s}>
    {[[0, 0.35, 0, 0], [0.3, 0.75, 0.05, 0.5], [-0.28, 0.7, -0.05, -0.4], [0.1, 1.1, 0, 0.2]].map(([x, y, z, rz], i) => (
      <T key={i} g={SPH(1, 12)} c={i % 2 ? '#6b9c4f' : '#5c8e45'} p={[x, y, z]} r={[0, 0, rz]} s={[0.3, 0.36, 0.08]} />
    ))}
    <T g={SPH(1, 8)} c="#e2463b" p={[0.1, 1.46, 0]} s={0.06} ink={false} />
  </group>
);
const Bush: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => (
  <group position={p} scale={s}>
    <T g={SPH(1, 12)} c="#8a9a52" p={[0, 0.3, 0]} s={[0.6, 0.4, 0.55]} />
    <T g={SPH(1, 12)} c="#7a8a48" p={[0.4, 0.25, 0.1]} s={[0.4, 0.3, 0.4]} />
  </group>
);
const Rock: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <T g={SPH(1, 7)} c="#b8805a" p={p} s={[s, s * 0.6, s * 0.85]} />;

const Mesa: React.FC<{p: V3; w: number; h: number; d: number; c?: string}> = ({p, w, h, d, c = '#c9764e'}) => (
  <group position={p}>
    <T g={CYL(w * 0.42, w * 0.55, h, 9)} c={c} p={[0, h / 2, 0]} s={[1, 1, d / w]} />
    <T g={CYL(w * 0.43, w * 0.43, h * 0.08, 9)} c="#d8906a" p={[0, h * 0.97, 0]} s={[1, 1, d / w]} ink={false} />
  </group>
);

export const Desert: React.FC = () => {
  const deco = useMemo(() => {
    const a: {k: string; p: V3; s: number; r: number}[] = [];
    for (let i = 0; i < 70; i++) {
      const x = (hash(i) - 0.5) * 160, z = (hash(i + 50) - 0.5) * 160 - 10;
      if (Math.abs(x) < 9 && z > -12 && z < 16) continue;
      if (Math.abs(z - 12) < 3) continue;
      a.push({k: ['c', 'p', 'b', 'r'][i % 4], p: [x, 0, z], s: 0.8 + hash(i + 9) * 0.8, r: hash(i + 3) * 6});
    }
    return a;
  }, []);
  return (
    <group>
      <mesh rotation={[-PI / 2, 0, 0]} receiveShadow position={[(BX + 35 + 2000) / 2, -0.01, 0]}>
        <planeGeometry args={[2000 - (BX + 35), 4000]} />
        <meshToonMaterial color="#e2b07c" />
      </mesh>
      {/* dirt street */}
      <B x0={-60} x1={60} y0={-0.05} y1={0.01} z0={2.5} z1={9} c="#d39c68" ink={false} />
      {deco.map((d, i) =>
        d.k === 'c' ? <Cactus key={i} p={d.p} s={d.s} r={d.r} /> : d.k === 'p' ? <Pear key={i} p={d.p} s={d.s} /> : d.k === 'b' ? <Bush key={i} p={d.p} s={d.s} /> : <Rock key={i} p={[d.p[0], 0.1, d.p[2]]} s={d.s * 0.5} />,
      )}
      <Mesa p={[-160, 0, -420]} w={140} h={70} d={70} />
      <Mesa p={[40, 0, -520]} w={200} h={95} d={90} c="#b96a46" />
      <Mesa p={[260, 0, -380]} w={120} h={60} d={60} />
      <Mesa p={[-380, 0, 120]} w={150} h={70} d={80} c="#b96a46" />
      <Mesa p={[300, 0, 300]} w={160} h={75} d={70} />
    </group>
  );
};

export const Rail: React.FC<{x0: number; x1: number; z: number; y?: number}> = ({x0, x1, z, y = 0}) => {
  const n = Math.floor((x1 - x0) / 1.2);
  return (
    <group position={[0, y, 0]}>
      <B x0={x0} x1={x1} y0={-0.05} y1={0.12} z0={z - 1.6} z1={z + 1.6} c="#b48a62" ink={false} />
      {Array.from({length: n}).map((_, i) => (
        <B key={i} x0={x0 + i * 1.2} x1={x0 + i * 1.2 + 0.35} y0={0.12} y1={0.22} z0={z - 1.3} z1={z + 1.3} c="#6b4a32" ink={false} />
      ))}
      <B x0={x0} x1={x1} y0={0.22} y1={0.34} z0={z - 0.78} z1={z - 0.68} c="#5a5f6b" ink={false} />
      <B x0={x0} x1={x1} y0={0.22} y1={0.34} z0={z + 0.68} z1={z + 0.78} c="#5a5f6b" ink={false} />
    </group>
  );
};

// The Jersey Lilly: saloon + courtroom (front faces +z, door at x 0)
export const Saloon: React.FC<{doorSwing: number}> = ({doorSwing}) => {
  const plank = '#a8713f', dark = '#7a4e2c', trim = '#e9d7b0';
  return (
    <group>
      {/* floor + porch */}
      <B x0={-5.2} x1={5.2} y0={0} y1={0.3} z0={-8.2} z1={2.6} c="#6b4226" />
      {Array.from({length: 9}).map((_, i) => (
        <B key={'pk' + i} x0={-5.2} x1={5.2} y0={0.3} y1={0.305} z0={-8 + i * 1.18} z1={-7.97 + i * 1.18} c="#6b4426" ink={false} />
      ))}
      {/* back + side walls (interior visible) */}
      <B x0={-5.2} x1={5.2} y0={0.3} y1={4.0} z0={-8.4} z1={-8.2} c="#3f6a5a" />
      <B x0={-5.4} x1={-5.2} y0={0.3} y1={4.0} z0={-8.4} z1={0} c="#3f6a5a" />
      <B x0={5.2} x1={5.4} y0={0.3} y1={4.0} z0={-8.4} z1={0} c="#3f6a5a" />
      <B x0={-5.19} x1={5.19} y0={0.3} y1={1.2} z0={-8.2} z1={-8.15} c="#6b4426" ink={false} />
      <B x0={-5.19} x1={-5.14} y0={0.3} y1={1.2} z0={-8.2} z1={0} c="#6b4426" ink={false} />
      <B x0={5.14} x1={5.19} y0={0.3} y1={1.2} z0={-8.2} z1={0} c="#6b4426" ink={false} />
      {/* front wall with door + 2 windows; false front above */}
      <B x0={-5.4} x1={-3.9} y0={0.3} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={-2.1} x1={-0.75} y0={0.3} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={0.75} x1={2.1} y0={0.3} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={3.9} x1={5.4} y0={0.3} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={-3.9} x1={-2.1} y0={0.3} y1={1.2} z0={-0.2} z1={0} c={plank} />
      <B x0={-3.9} x1={-2.1} y0={2.8} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={2.1} x1={3.9} y0={0.3} y1={1.2} z0={-0.2} z1={0} c={plank} />
      <B x0={2.1} x1={3.9} y0={2.8} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={-0.75} x1={0.75} y0={2.9} y1={4.0} z0={-0.2} z1={0} c={plank} />
      <B x0={-5.6} x1={5.6} y0={4.0} y1={6.4} z0={-0.15} z1={0.05} c="#b8804a" />
      {/* painted lily on the false front (no lettering) */}
      <T g={BOX(4.6, 1.4, 0.05)} c={trim} p={[0, 5.15, 0.08]} />
      {[-0.35, 0, 0.35].map((x, i) => (
        <T key={'lil' + i} g={SPH(1, 10)} c="#ffffff" p={[x * 1.2, 5.25 + (i === 1 ? 0.12 : 0), 0.13]} r={[0, 0, x * 2]} s={[0.12, 0.34, 0.04]} />
      ))}
      <T g={CYL(0.03, 0.03, 0.6)} c="#4f8a4a" p={[0, 4.85, 0.12]} />
      {/* window frames + glass */}
      {[-3, 3].map((x) => (
        <group key={'w' + x}>
          <T g={BOX(1.9, 0.1, 0.1)} c={trim} p={[x, 2.8, 0.02]} />
          <T g={BOX(1.9, 0.1, 0.1)} c={trim} p={[x, 1.2, 0.02]} />
          <T g={BOX(0.08, 1.6, 0.08)} c={trim} p={[x, 2.0, 0.02]} />
        </group>
      ))}
      {/* roof */}
      <B x0={-5.6} x1={5.6} y0={4.0} y1={4.2} z0={-8.6} z1={0} c="#6b4426" />
      {/* porch roof + posts */}
      <T g={BOX(11.2, 0.12, 2.8)} c="#8a5a34" p={[0, 3.5, 1.3]} r={[-0.08, 0, 0]} />
      {[-5.2, -1.6, 1.6, 5.2].map((x) => (
        <T key={'po' + x} g={CYL(0.09, 0.1, 3.2, 8)} c="#7a4e2c" p={[x, 1.9, 2.5]} />
      ))}
      <B x0={-5.4} x1={-1.6} y0={1.0} y1={1.1} z0={2.45} z1={2.55} c="#7a4e2c" />
      <B x0={1.6} x1={5.4} y0={1.0} y1={1.1} z0={2.45} z1={2.55} c="#7a4e2c" />
      {/* swinging doors */}
      {[-1, 1].map((s) => (
        <group key={'d' + s} position={[s * 0.72, 0, -0.1]} rotation={[0, -s * doorSwing, 0]}>
          <T g={BOX(0.7, 1.1, 0.06)} c="#c48a52" p={[-s * 0.36, 1.45, 0]} />
        </group>
      ))}
      {/* barrels + trough + hitching rail */}
      {[[-4.4, 1.8], [-3.7, 2.1], [4.5, 1.9]].map(([x, z], i) => (
        <T key={'bar' + i} g={CYL(0.38, 0.38, 0.95, 14)} c="#8a5a34" p={[x, 0.78, z]} />
      ))}
      <B x0={-4.5} x1={-2.2} y0={0} y1={0.7} z0={4.2} z1={4.9} c="#7a4e2c" />
      <B x0={2.2} x1={5.0} y0={1.0} y1={1.1} z0={4.4} z1={4.5} c="#6b4426" />
      {[2.3, 4.9].map((x) => <B key={'hr' + x} x0={x - 0.06} x1={x + 0.06} y0={0} y1={1.1} z0={4.39} z1={4.51} c="#6b4426" />)}
      {/* interior: bar counter, back shelves, bottles, table, stove, lamp */}
      <B x0={-1.4} x1={0.6} y0={0.3} y1={0.8} z0={-7.6} z1={-6.4} c="#5a3a22" />
      <B x0={-3.8} x1={2.8} y0={0.3} y1={1.45} z0={-6.2} z1={-5.6} c={dark} />
      <B x0={-3.9} x1={2.9} y0={1.45} y1={1.55} z0={-6.3} z1={-5.5} c="#c48a52" />
      <B x0={-4.6} x1={4.6} y0={1.7} y1={1.78} z0={-8.2} z1={-7.8} c={dark} />
      <B x0={-4.6} x1={4.6} y0={2.5} y1={2.58} z0={-8.2} z1={-7.8} c={dark} />
      {Array.from({length: 16}).map((_, i) => (
        <T key={'bt' + i} g={CYL(0.06, 0.07, 0.36, 8)} c={['#3f7a4a', '#8a3a2a', '#c9a24e', '#3a4a7a'][i % 4]} p={[-4.2 + (i % 8) * 1.1, i < 8 ? 1.96 : 2.76, -8.0]} />
      ))}
      <T g={CYL(0.7, 0.7, 0.07, 20)} c="#5c8e45" p={[3.0, 1.1, -2.8]} />
      <T g={CYL(0.08, 0.12, 0.8)} c={dark} p={[3.0, 0.7, -2.8]} />
      {[[2.1, -2.8], [3.9, -2.8], [3.0, -1.9]].map(([x, z], i) => (
        <group key={'ch' + i} position={[x, 0.3, z]}>
          <T g={BOX(0.45, 0.06, 0.45)} c="#8a5a34" p={[0, 0.48, 0]} />
          {[-0.18, 0.18].map((a) => [-0.18, 0.18].map((b) => <T key={a + ',' + b} g={CYL(0.025, 0.025, 0.48)} c={dark} p={[a, 0.24, b]} ink={false} />))}
        </group>
      ))}
      <T g={CYL(0.4, 0.45, 1.0, 12)} c="#2d2d33" p={[4.4, 0.8, -6.8]} />
      <T g={CYL(0.08, 0.08, 3.0, 8)} c="#2d2d33" p={[4.4, 2.8, -6.8]} />
      <T g={CYL(0.01, 0.01, 0.8)} c="#333333" p={[-0.5, 3.6, -3.5]} ink={false} />
      <T g={CONE(0.3, 0.3)} c="#c9a24e" p={[-0.5, 3.1, -3.5]} />
      <T g={SPH(1, 10)} c="#fff2b0" p={[-0.5, 2.95, -3.5]} s={0.12} flat ink={false} />
      {/* portrait frame on the left wall (Lillie's picture is a sprite placed in the scene) */}
      <T g={BOX(0.08, 1.5, 1.15)} c="#c9a24e" p={[-5.14, 2.4, -3.2]} />
      <T g={BOX(0.04, 1.32, 0.97)} c="#3a2a22" p={[-5.09, 2.4, -3.2]} ink={false} />
    </group>
  );
};

export const LawBook: React.FC<{p: V3; r?: number}> = ({p, r = 0.3}) => (
  <group position={p} rotation={[0, r, 0]}>
    <T g={BOX(0.42, 0.12, 0.56)} c="#7a2a22" p={[0, 0.06, 0]} />
    <T g={BOX(0.38, 0.1, 0.52)} c="#f3ead6" p={[0.03, 0.06, 0]} ink={false} />
    <T g={BOX(0.06, 0.125, 0.56)} c="#5a1a14" p={[-0.19, 0.062, 0]} ink={false} />
  </group>
);

export const Pistol: React.FC<{p: V3; r: V3; s?: number}> = ({p, r, s = 1}) => (
  <group position={p} rotation={r} scale={s}>
    <T g={CYL(0.035, 0.035, 0.42, 10)} c="#8f969e" p={[0, 0, 0.18]} r={[PI / 2, 0, 0]} />
    <T g={CYL(0.08, 0.08, 0.12, 10)} c="#6b7078" p={[0, 0, -0.02]} r={[PI / 2, 0, 0]} />
    <T g={BOX(0.07, 0.24, 0.1)} c="#7a4e2c" p={[0, -0.13, -0.12]} r={[-0.35, 0, 0]} />
  </group>
);

export const Bills: React.FC<{p: V3; fan: number; r?: V3}> = ({p, fan, r = [0, 0, 0]}) => (
  <group position={p} rotation={r}>
    {[0, 1, 2, 3].map((i) => (
      <group key={i} rotation={[0, 0, (i - 1.5) * 0.22 * fan]}>
        <T g={BOX(0.3, 0.14, 0.005)} c="#7fb07a" p={[0, 0.07, i * 0.004]} />
        <T g={SPH(1, 8)} c="#4f7a4a" p={[0, 0.07, i * 0.004 + 0.004]} s={[0.035, 0.035, 0.002]} ink={false} />
      </group>
    ))}
  </group>
);

export const Mug: React.FC<{p: V3; tilt?: number}> = ({p, tilt = 0}) => (
  <group position={p} rotation={[0, 0, tilt]}>
    <T g={CYL(0.09, 0.09, 0.22, 12)} c="#f2c14e" p={[0, 0.11, 0]} />
    <T g={CYL(0.095, 0.095, 0.05, 12)} c="#ffffff" p={[0, 0.235, 0]} />
    <T g={TORUS(0.06, 0.015, PI)} c="#e9d7b0" p={[0.1, 0.11, 0]} r={[0, 0, -PI / 2]} />
  </group>
);

// friendly black bear, sitting
export const Bear: React.FC<{p: V3; yaw: number; t: number; drink: number}> = ({p, yaw, t, drink}) => {
  const br = 1 + 0.02 * Math.sin(t * 0.12);
  const col = '#3a2c26', snout = '#c99a6a';
  return (
    <group position={p} rotation={[0, yaw, 0]}>
      <T g={SPH(1, 20)} c={col} p={[0, 0.75, 0]} s={[0.62, 0.72 * br, 0.55]} />
      <T g={SPH(1, 16)} c="#4a3a32" p={[0, 0.7, 0.32]} s={[0.36, 0.45, 0.25]} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <T g={SPH(1, 12)} c={col} p={[s * 0.32, 0.2, 0.35]} s={[0.2, 0.18, 0.32]} />
          <T g={SPH(1, 12)} c={col} p={[s * 0.48, 0.9 - (s > 0 ? drink * 0.0 : 0), 0.25 + (s > 0 ? drink * 0.15 : 0)]} s={[0.15, 0.36, 0.15]} r={[s > 0 ? -drink * 1.2 : 0.3, 0, s * 0.3]} />
        </group>
      ))}
      <group position={[0, 1.55, 0.05]} rotation={[-0.15 - drink * 0.45, 0.15 * Math.sin(t * 0.05), 0]}>
        <T g={SPH(1, 20)} c={col} s={[0.4, 0.37, 0.37]} />
        <T g={SPH(1, 12)} c={col} p={[0.27, 0.3, 0]} s={0.13} />
        <T g={SPH(1, 12)} c={col} p={[-0.27, 0.3, 0]} s={0.13} />
        <T g={SPH(1, 16)} c={snout} p={[0, -0.08, 0.3]} s={[0.2, 0.16, 0.18]} />
        <T g={SPH(1, 10)} c="#111111" p={[0, -0.02, 0.47]} s={[0.07, 0.05, 0.04]} ink={false} />
        <T g={SPH(1, 10)} c="#ffffff" p={[0.13, 0.08, 0.31]} s={0.055} ink={false} flat />
        <T g={SPH(1, 10)} c="#ffffff" p={[-0.13, 0.08, 0.31]} s={0.055} ink={false} flat />
        <T g={SPH(1, 8)} c="#111111" p={[0.13, 0.08, 0.355]} s={0.03} ink={false} flat />
        <T g={SPH(1, 8)} c="#111111" p={[-0.13, 0.08, 0.355]} s={0.03} ink={false} flat />
      </group>
    </group>
  );
};

// steel trestle high bridge over a canyon running along z, at x = BX; deck height H above canyon floor
export const BX = -220, CANYON_W = 70, H = 60;
export const Canyon: React.FC = () => (
  <group>
    {/* canyon cut: hide desert floor by raised plateaus on both sides */}
    <B x0={-2000} x1={BX - CANYON_W / 2} y0={-H} y1={0} z0={-2000} z1={2000} c="#d39a66" ink={false} />
    <B x0={BX + CANYON_W / 2} x1={-60} y0={-H} y1={0} z0={-2000} z1={2000} c="#d39a66" ink={false} />
    <B x0={BX - CANYON_W / 2} x1={BX + CANYON_W / 2} y0={-H - 1} y1={-H} z0={-2000} z1={2000} c="#c48a5a" ink={false} />
    {/* river */}
    <B x0={BX - 30} x1={BX - 18} y0={-H} y1={-H + 0.12} z0={-2000} z1={2000} c="#4a9bc8" ink={false} />
    {/* rock strata on the walls */}
    {Array.from({length: 6}).map((_, i) => (
      <group key={i}>
        <B x0={BX - CANYON_W / 2 - 0.2} x1={BX - CANYON_W / 2 + 0.05} y0={-H + i * 10} y1={-H + i * 10 + 2.5} z0={-400} z1={400} c={i % 2 ? '#b9704a' : '#e0a874'} ink={false} />
        <B x0={BX + CANYON_W / 2 - 0.05} x1={BX + CANYON_W / 2 + 0.2} y0={-H + i * 10 + 4} y1={-H + i * 10 + 6} z0={-400} z1={400} c={i % 2 ? '#b9704a' : '#e0a874'} ink={false} />
      </group>
    ))}
    {[[-14, -20], [-12, 22], [-4, 48], [12, -45]].map(([dx, dz], i) => (
      <T key={'cr' + i} g={SPH(1, 7)} c="#a8704a" p={[BX + dx, -H + 1, dz]} s={[4, 2.2, 3]} />
    ))}
    {/* trestle towers */}
    {[-24, -8, 8, 24].map((dx) => (
      <group key={dx} position={[BX + dx, -H, 0]}>
        {[-1.6, 1.6].map((dz) => <T key={dz} g={BOX(0.5, H, 0.5)} c="#5a5f6b" p={[0, H / 2, dz]} />)}
        {Array.from({length: 6}).map((_, k) => (
          <T key={k} g={BOX(0.25, 0.25, 3.6)} c="#5a5f6b" p={[0, 5 + k * 10, 0]} ink={false} />
        ))}
        {Array.from({length: 6}).map((_, k) => (
          <T key={'x' + k} g={BOX(0.18, 11.5, 0.18)} c="#6b7078" p={[0, 5 + k * 10, 0]} r={[0.3, 0, 0]} ink={false} />
        ))}
      </group>
    ))}
    {/* deck girder */}
    <B x0={BX - CANYON_W / 2 - 2} x1={BX + CANYON_W / 2 + 2} y0={-1.6} y1={0} z0={-1.9} z1={1.9} c="#4a4f5a" />
  </group>
);

export const Train: React.FC<{x: number; z: number; t: number; smoke?: boolean}> = ({x, z, t}) => (
  <group position={[x, 0.34, z]} rotation={[0, -PI / 2, 0]}>
    {/* locomotive points to -x */}
    <T g={CYL(0.9, 0.9, 5.2, 18)} c="#2d2d33" p={[0, 1.9, 1.0]} r={[PI / 2, 0, 0]} />
    <T g={CYL(0.92, 0.92, 0.3, 18)} c="#c9a24e" p={[0, 1.9, 3.5]} r={[PI / 2, 0, 0]} />
    <T g={CYL(0.28, 0.5, 1.3, 12)} c="#2d2d33" p={[0, 3.3, 2.7]} />
    <T g={CYL(0.6, 0.35, 0.4, 12)} c="#2d2d33" p={[0, 4.1, 2.7]} />
    <T g={SPH(1, 12)} c="#c9a24e" p={[0, 2.95, 1.0]} s={[0.3, 0.3, 0.3]} />
    <B x0={-1.2} x1={1.2} y0={0.9} y1={3.6} z0={-2.6} z1={-1.0} c="#8a2a22" />
    <B x0={-1.35} x1={1.35} y0={3.6} y1={3.8} z0={-2.8} z1={-0.8} c="#2d2d33" />
    <T g={BOX(1.4, 0.8, 0.5)} c="#e0c46a" p={[0, 3.3, 3.75]} />
    <T g={CONE(1.0, 1.0)} c="#8a2a22" p={[0, 0.6, 4.2]} r={[PI / 2.6, 0, 0]} s={[1.2, 1, 0.5]} />
    {[-1, 1].map((s) => [3.0, 1.4, -0.2].map((zz, i) => (
      <group key={s + ',' + zz} position={[s * 0.95, 0.75 + (i === 2 ? 0 : 0), zz]} rotation={[t * 0.5, 0, 0]}>
        <T g={CYL(i === 2 ? 0.75 : 0.55, i === 2 ? 0.75 : 0.55, 0.15, 16)} c="#8a2a22" r={[0, 0, PI / 2]} />
        <T g={BOX(0.16, 0.12, i === 2 ? 1.3 : 0.9)} c="#e0c46a" ink={false} />
      </group>
    )))}
    {/* passenger car */}
    <group position={[0, 0, -9]}>
      <B x0={-1.3} x1={1.3} y0={0.9} y1={3.4} z0={-5} z1={5} c="#2f6b4a" />
      <B x0={-1.45} x1={1.45} y0={3.4} y1={3.7} z0={-5.2} z1={5.2} c="#2d2d33" />
      {[-3.5, -1.5, 0.5, 2.5].map((zz) => [-1, 1].map((s) => <T key={zz + ',' + s} g={BOX(0.05, 0.8, 1.2)} c="#f7e3a0" p={[s * 1.31, 2.4, zz]} ink={false} flat />))}
      {[-3.4, 3.4].map((zz) => [-1, 1].map((s) => <T key={'w' + zz + s} g={CYL(0.48, 0.48, 0.15, 14)} c="#2d2d33" p={[s * 1.0, 0.5, zz]} r={[0, 0, PI / 2]} />))}
    </group>
  </group>
);

export const Depot: React.FC = () => (
  <group position={[16, 0, 16]}>
    <B x0={-4} x1={4} y0={0} y1={0.5} z0={-1.6} z1={2.5} c="#9a6a44" />
    <B x0={-3} x1={3} y0={0.5} y1={3.2} z0={0.6} z1={2.5} c="#c9a070" />
    <T g={BOX(7.4, 0.15, 3.4)} c="#8a2a22" p={[0, 3.4, 1.0]} r={[0.12, 0, 0]} />
    <T g={BOX(1.0, 1.8, 0.05)} c="#6b4426" p={[0, 1.4, 0.57]} />
    <T g={BOX(1.0, 0.9, 0.05)} c="#f7e3a0" p={[-1.9, 2.0, 0.57]} ink={false} />
  </group>
);

export const WaterTower: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    {[-1, 1].map((a) => [-1, 1].map((b) => <T key={a + ',' + b} g={CYL(0.12, 0.12, 5)} c="#6b4426" p={[a * 1.1, 2.5, b * 1.1]} />))}
    <T g={CYL(1.7, 1.7, 2.6, 16)} c="#a8713f" p={[0, 6.3, 0]} />
    <T g={CONE(1.9, 0.9)} c="#6b4426" p={[0, 8.05, 0]} />
  </group>
);
