import React, {useMemo} from 'react';
import * as THREE from 'three';
import {T} from './parts';
import {BOX, SPH, CYL, CONE, TORUS, V3, PI, hash} from './lib';

// ---------- terrain: flat steppe + the battle hill + the herd's ridge ----------
export const HILL: V3 = [0, 0, -70];
export const RIDGE: V3 = [34, 0, 6];
export const H = (x: number, z: number) =>
  6.5 * Math.exp(-((x - HILL[0]) ** 2 + (z - HILL[2]) ** 2) / 200) +
  3.2 * Math.exp(-((x - RIDGE[0]) ** 2 + (z - RIDGE[2]) ** 2) / 160) +
  2.0 * Math.exp(-((x + 10) ** 2 + (z + 95) ** 2) / 300);

// golden-hour steppe sky, warm sun low in the west (-x, -z)
export const Sky: React.FC = () => {
  const sky = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        vertexShader: `varying vec3 vp; void main(){ vp = normalize(position); vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.0); gl_Position = p.xyww; }`,
        fragmentShader: `varying vec3 vp; void main(){
          float h = clamp(vp.y,0.0,1.0);
          vec3 top = vec3(0.24,0.45,0.82); vec3 mid = vec3(0.55,0.72,0.95); vec3 hor = vec3(1.0,0.78,0.48);
          float w = pow(max(dot(normalize(vec3(vp.x,0.0,vp.z)+1e-4), normalize(vec3(-0.7,0.0,-0.7))),0.0), 2.0);
          vec3 c = mix(mid, hor, w*0.9+0.1); c = mix(c, mid, smoothstep(0.02,0.22,h)); c = mix(c, top, smoothstep(0.2,0.8,h));
          float cl = smoothstep(0.55,0.8, sin(vp.x*9.0+sin(vp.z*7.0)*2.0)*0.5+0.5) * smoothstep(0.08,0.2,h) * (1.0-smoothstep(0.3,0.5,h));
          c = mix(c, mix(vec3(1.0,0.93,0.85), vec3(1.0,0.75,0.6), w), cl*0.7);
          if (vp.y < 0.0) c = hor*0.95;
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

const Ground: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.PlaneGeometry(400, 400, 200, 200);
    g.rotateX(-PI / 2);
    const p = g.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < p.count; i++) p.setY(i, H(p.getX(i), p.getZ(i)));
    g.computeVertexNormals();
    return g;
  }, []);
  return (
    <group>
      <mesh geometry={geo} receiveShadow>
        <meshToonMaterial color="#8cc152" />
      </mesh>
      <mesh rotation={[-PI / 2, 0, 0]} position={[0, -0.08, 0]}>
        <planeGeometry args={[6000, 6000]} />
        <meshToonMaterial color="#9cc860" />
      </mesh>
    </group>
  );
};

const Tuft: React.FC<{p: V3; s?: number; c?: string}> = ({p, s = 1, c = '#5f9a3a'}) => (
  <group position={p} scale={s}>
    {[-0.12, 0, 0.12].map((x, i) => (
      <T key={i} g={CONE(0.06, 0.45)} c={c} p={[x, 0.2, (i - 1) * 0.04]} r={[0, 0, -x * 2.2]} ink={false} cast={false} />
    ))}
  </group>
);
const Flower: React.FC<{p: V3; c: string}> = ({p, c}) => <T g={SPH(1, 6)} c={c} p={[p[0], p[1] + 0.12, p[2]]} s={0.07} flat ink={false} cast={false} />;
const Rock: React.FC<{p: V3; s?: number}> = ({p, s = 1}) => <T g={SPH(1, 7)} c="#9a8f86" p={p} s={[s, s * 0.6, s * 0.85]} />;

// ger (yurt): white felt drum, red door, conical roof with blue band
export const Ger: React.FC<{p: V3; s?: number; yaw?: number; door?: string}> = ({p, s = 1, yaw = 0, door = '#d0342c'}) => (
  <group position={p} scale={s} rotation={[0, yaw, 0]}>
    <T g={CYL(2.2, 2.2, 1.7, 24)} c="#f4ede0" p={[0, 0.85, 0]} />
    <T g={CYL(2.23, 2.23, 0.22, 24)} c="#2c5cc0" p={[0, 1.35, 0]} ink={false} />
    <T g={CONE(2.5, 1.2)} c="#ece2d0" p={[0, 2.3, 0]} />
    <T g={CYL(0.35, 0.35, 0.25, 12)} c="#7a4e2c" p={[0, 2.95, 0]} />
    <T g={BOX(0.9, 1.3, 0.12)} c={door} p={[0, 0.65, 2.18]} />
    <T g={BOX(0.5, 0.5, 0.05)} c="#f2c14e" p={[0, 0.75, 2.26]} ink={false} />
  </group>
);
// tug: the white horse-hair war standard
export const Tug: React.FC<{p: V3; t: number; c?: string}> = ({p, t, c = '#f4f2ec'}) => (
  <group position={p}>
    <T g={CYL(0.06, 0.07, 5.2, 8)} c="#5a3a22" p={[0, 2.6, 0]} />
    <T g={CONE(0.12, 0.5)} c="#f2c14e" p={[0, 5.45, 0]} />
    <T g={CYL(0.25, 0.5, 0.2, 10)} c="#d0342c" p={[0, 5.05, 0]} />
    {Array.from({length: 9}).map((_, i) => {
      const a = (i / 9) * PI * 2;
      return <T key={i} g={CYL(0.09, 0.03, 1.3, 6)} c={c} p={[Math.cos(a) * 0.2, 4.35, Math.sin(a) * 0.2]} r={[0.15 * Math.sin(a), 0, 0.15 * Math.cos(a) + 0.08 * Math.sin(t * 0.12 + i)]} />;
    })}
  </group>
);
let penGeo: THREE.BufferGeometry | null = null;
export const Pennant: React.FC<{p: V3; t: number; c: string; h?: number}> = ({p, t, c, h = 3.6}) => {
  if (!penGeo) {
    penGeo = new THREE.BufferGeometry();
    penGeo.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0, 1.6, -0.35, 0, 0, -0.7, 0], 3));
    penGeo.computeVertexNormals();
  }
  return (
    <group position={p}>
      <T g={CYL(0.04, 0.05, h, 6)} c="#5a3a22" p={[0, h / 2, 0]} />
      <group position={[0, h - 0.05, 0]} rotation={[0, 0.3 * Math.sin(t * 0.13 + p[0]), 0.05 * Math.sin(t * 0.2)]}>
        <mesh geometry={penGeo}>
          <meshToonMaterial color={c} side={THREE.DoubleSide} />
        </mesh>
      </group>
    </group>
  );
};

// distant Persian city: walls, blue domes, minarets (the Shah's land)
export const City: React.FC<{p: V3}> = ({p}) => (
  <group position={p}>
    <T g={BOX(70, 6, 4)} c="#e0b878" p={[0, 3, 12]} />
    {Array.from({length: 8}).map((_, i) => <T key={'tw' + i} g={CYL(2.2, 2.4, 9, 10)} c="#d8ae6c" p={[-35 + i * 10, 4.5, 12]} />)}
    {[[-14, 0, 9], [8, -6, 12], [24, 4, 7], [-28, -4, 6]].map(([x, z, r], i) => (
      <group key={'d' + i} position={[x, 0, z]}>
        <T g={CYL(r * 0.8, r * 0.8, r * 1.1, 16)} c="#f0d8a8" p={[0, r * 0.55, 0]} />
        <T g={SPH(1, 18)} c={i % 2 ? '#2a9ad0' : '#1f6fc0'} p={[0, r * 1.1, 0]} s={[r * 0.8, r * 0.95, r * 0.8]} />
        <T g={CONE(0.5, 2.5)} c="#f2c14e" p={[0, r * 2.15, 0]} />
      </group>
    ))}
    {[[-4, -2], [18, -8], [-22, 2], [32, 0]].map(([x, z], i) => (
      <group key={'m' + i} position={[x, 0, z]}>
        <T g={CYL(0.9, 1.1, 22, 10)} c="#f0d8a8" p={[0, 11, 0]} />
        <T g={CYL(1.4, 1.4, 1.0, 10)} c="#1f6fc0" p={[0, 18, 0]} />
        <T g={CONE(1.0, 3)} c="#2a9ad0" p={[0, 23.5, 0]} />
      </group>
    ))}
  </group>
);

export const Land: React.FC<{t: number; city?: boolean}> = ({t, city = false}) => {
  const deco = useMemo(() => {
    const a: {k: string; p: V3; s: number; c: string}[] = [];
    const cols = ['#f2c14e', '#e2463b', '#f4f2ec', '#b46ad8'];
    for (let i = 0; i < 900; i++) {
      const x = (hash(i) - 0.5) * 170, z = (hash(i + 77) - 0.5) * 220 - 20;
      if (Math.abs(x) < 4.5 && z > -2.2 && z < 3.5) continue; // keep the prisoner line clear
      a.push({k: i % 11 === 0 ? 'r' : i % 3 === 0 ? 'f' : 't', p: [x, H(x, z), z], s: 0.7 + hash(i + 5) * 0.9, c: cols[i % 4]});
    }
    return a;
  }, []);
  return (
    <group>
      <Ground />
      {deco.map((d, i) => (d.k === 't' ? <Tuft key={i} p={d.p} s={d.s} /> : d.k === 'f' ? <Flower key={i} p={d.p} c={d.c} /> : <Rock key={i} p={d.p} s={d.s * 0.4} />))}
      {Array.from({length: 14}).map((_, i) => {
        const a = (i / 14) * PI * 2, r = 520 + hash(i + 3) * 120, h = 90 + hash(i + 9) * 90;
        return (
          <group key={'mt' + i} position={[Math.cos(a) * r, 0, Math.sin(a) * r]}>
            <T g={CONE(150 + hash(i) * 60, h)} c={i % 2 ? '#7d8fc4' : '#6f82bb'} p={[0, h / 2, 0]} ink={false} />
            <T g={CONE(40, h * 0.27)} c="#f4f6ff" p={[0, h * 0.87, 0]} ink={false} />
          </group>
        );
      })}
      {[[-9, -9, 1.1, 0.5], [-2, -13, 1.2, 0], [6, -11, 1.0, -0.4], [-15, -2, 1.0, 1.3], [12, -4, 0.9, -1.2], [-18, -15, 1.3, 0.6], [16, -16, 1.2, -0.6], [-5, -24, 1.4, 0]].map(([x, z, s, y], i) => (
        <Ger key={'g' + i} p={[x, 0, z]} s={s} yaw={y} door={i % 3 === 0 ? '#2c5cc0' : '#d0342c'} />
      ))}
      <Tug p={[-3.2, 0, -3.4]} t={t} />
      {[[-6, -4, '#d0342c'], [5.5, -4.5, '#2c5cc0'], [-11, 3, '#f2c14e'], [9, 2, '#d0342c']].map(([x, z, c], i) => (
        <Pennant key={'p' + i} p={[x as number, 0, z as number]} t={t} c={c as string} />
      ))}
      <Tug p={[HILL[0] + 2.5, H(HILL[0] + 2.5, HILL[2] - 1), HILL[2] - 1]} t={t} c="#2a2a2a" />
      {[[-5, -64, '#6b4a8a'], [5, -66, '#6b4a8a'], [-4, -40, '#d0342c'], [4, -42, '#2c5cc0']].map(([x, z, c], i) => (
        <Pennant key={'bp' + i} p={[x as number, H(x as number, z as number), z as number]} t={t} c={c as string} />
      ))}
      {city && <City p={[-160, 0, 40]} />}
    </group>
  );
};

// chestnut horse with a WHITE MUZZLE (the kind Jebe shot)
export const Horse: React.FC<{p: V3; yaw: number; t: number; walk?: number; fall?: number; col?: string; saddle?: boolean; ph0?: number}> = ({p, yaw, t, walk = 0, fall = 0, col = '#a0521e', saddle = true, ph0 = 0}) => {
  const mane = '#3a1a0c';
  const ph = t * 0.55 + ph0;
  const gal = walk > 0 ? Math.abs(Math.sin(ph)) * 0.08 * walk : 0;
  return (
    <group position={[p[0], p[1] + 0.45 * fall + gal, p[2]]} rotation={[0, yaw, 0]}>
      <group rotation={[0, 0, (fall * PI) / 2]}>
        <T g={SPH(1, 18)} c={col} p={[0, 1.35, 0]} s={[0.42, 0.45, 1.0]} />
        {[[-0.22, 0.65], [0.22, 0.65], [-0.22, -0.65], [0.22, -0.65]].map(([x, z], i) => (
          <group key={i} position={[x, 1.2, z]} rotation={[Math.sin(ph + (i < 2 ? 0 : PI) + (i % 2) * 0.5) * 0.55 * walk + fall * (i < 2 ? -0.6 : 0.5), 0, 0]}>
            <T g={CYL(0.08, 0.06, 1.2, 8)} c={col} p={[0, -0.6, 0]} />
            <T g={CYL(0.08, 0.09, 0.12, 8)} c={i % 2 ? '#f4f2ec' : '#2a1a10'} p={[0, -1.15, 0]} ink={false} />
          </group>
        ))}
        <group position={[0, 1.6, 0.85]} rotation={[0.75 + 0.05 * Math.sin(t * 0.08) - 0.15 * walk * Math.sin(ph) + fall * 0.4, 0, 0]}>
          <T g={CYL(0.2, 0.26, 0.9, 12)} c={col} p={[0, 0.4, 0]} />
          <T g={BOX(0.06, 0.8, 0.14)} c={mane} p={[0, 0.42, -0.2]} />
          <group position={[0, 0.85, 0.05]} rotation={[0.9, 0, 0]}>
            <T g={CYL(0.13, 0.18, 0.62, 12)} c={col} p={[0, 0.25, 0]} />
            <T g={SPH(1, 12)} c="#f6f2ea" p={[0, 0.5, 0.0]} s={[0.15, 0.14, 0.15]} />
            <T g={BOX(0.06, 0.4, 0.02)} c="#f6f2ea" p={[0, 0.22, 0.15]} ink={false} />
            <T g={SPH(1, 10)} c="#1a0a06" p={[0.15, 0.02, 0.0]} s={0.04} flat ink={false} />
            <T g={SPH(1, 10)} c="#1a0a06" p={[-0.15, 0.02, 0.0]} s={0.04} flat ink={false} />
            <T g={CONE(0.06, 0.18)} c={col} p={[0.08, -0.1, -0.1]} r={[-2.4, 0, 0]} />
            <T g={CONE(0.06, 0.18)} c={col} p={[-0.08, -0.1, -0.1]} r={[-2.4, 0, 0]} />
          </group>
        </group>
        <T g={CYL(0.05, 0.12, 0.9, 8)} c={mane} p={[0, 1.2, -1.05]} r={[0.5 + 0.2 * Math.sin(t * 0.3) * (walk > 0 ? 1 : 0.3), 0, 0]} />
        {saddle && (
          <>
            <T g={BOX(0.86, 0.12, 0.6)} c="#d0342c" p={[0, 1.8, -0.05]} />
            <T g={BOX(0.9, 0.06, 0.64)} c="#f2c14e" p={[0, 1.74, -0.05]} ink={false} />
          </>
        )}
      </group>
    </group>
  );
};

export const Arrow: React.FC<{p: V3; dir: V3; s?: number}> = ({p, dir, s = 1}) => {
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(...dir).normalize());
  return (
    <group position={p} quaternion={q} scale={s}>
      <T g={CYL(0.02, 0.02, 1.0, 6)} c="#c98a4a" />
      <T g={CONE(0.05, 0.16)} c="#9aa4ae" p={[0, 0.56, 0]} />
      {[0, 1, 2].map((i) => <T key={i} g={BOX(0.012, 0.2, 0.1)} c="#f4f2ec" p={[0, -0.42, 0]} r={[0, (i * PI * 2) / 3, 0]} ink={false} />)}
    </group>
  );
};

export const Dust: React.FC<{o: V3; f: number; seed?: number; amt?: number}> = ({o, f, seed = 0, amt = 1}) => {
  const out = [];
  for (let k = 0; k < 6; k++) {
    const age = (f + k * 4 + seed) % 24;
    const r = (0.2 + age * 0.04) * amt;
    out.push(<T key={k} g={SPH(1, 8)} c="#e8d6b0" flat ink={false} cast={false} p={[o[0] + (hash(k + seed) - 0.5) * 1.2, o[1] + 0.2 + age * 0.02, o[2] + (hash(k + seed + 3) - 0.5) * 1.2]} s={r * Math.max(0, 1 - age / 24)} />);
  }
  return <>{out}</>;
};
