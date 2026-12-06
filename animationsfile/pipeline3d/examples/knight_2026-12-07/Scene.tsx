import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Sky, Land, Cabin, Stove, Pot, Table, Chair, Rug, Shelf, Lantern, Pistol, MilkCan, RopeCoil, HitchPost, Horse, Snow, FLOOR, CH} from './World';
import {T} from './parts';
import {SPH, TORUS, V3, clamp, hash} from './lib';
import * as S from './story';
import {Sprite, gcSprites} from './Sprite';

const CamRig: React.FC<{c: S.Cam; inside: boolean}> = ({c, inside}) => {
  const {camera, scene, advance} = useThree();
  (window as any).__adv = () => advance(performance.now());
  const cam = camera as THREE.PerspectiveCamera;
  cam.position.set(...c.pos);
  cam.rotation.order = 'YXZ';
  cam.rotation.set(c.pitch, c.yaw + Math.PI, c.roll);
  cam.fov = c.fov;
  cam.near = c.fov < 26 ? 0.02 : 0.05;
  cam.far = 6000;
  cam.updateProjectionMatrix();
  cam.updateMatrixWorld();
  if (!scene.fog) scene.fog = new THREE.Fog('#b8a8d8', 60, 900);
  return null;
};

// low violet-gold dusk light from the west; shadow camera FIXED (no flicker)
const SUN_DIR = new THREE.Vector3(-0.55, 0.5, -0.4).normalize();
const Sun: React.FC = () => {
  const light = useMemo(() => {
    const l = new THREE.DirectionalLight('#ffc8a0', 1.8);
    l.castShadow = true;
    l.shadow.mapSize.set(4096, 4096);
    l.shadow.bias = -0.0008;
    l.shadow.normalBias = 0.04;
    const size = 16, focus: V3 = [0, 0, 3];
    l.position.set(focus[0] + SUN_DIR.x * 60, focus[1] + SUN_DIR.y * 60, focus[2] + SUN_DIR.z * 60);
    l.target.position.set(...focus);
    l.target.updateMatrixWorld();
    const s = l.shadow.camera as THREE.OrthographicCamera;
    s.left = -size; s.right = size; s.top = size; s.bottom = -size; s.near = 1; s.far = 160;
    s.updateProjectionMatrix();
    return l;
  }, []);
  return (
    <>
      <primitive object={light} />
      <primitive object={light.target} />
    </>
  );
};

const Puffs: React.FC<{o: V3; d: V3; f: number; amt: (b: number) => number; size?: number; color?: string; rise?: number; life?: number; seed?: number; every?: number}> = ({o, d, f, amt, size = 1, color = '#ffffff', rise = 0.02, life = 30, seed = 0, every = 3}) => {
  const out = [];
  for (let b = Math.floor((f - life) / every) * every; b <= f; b += every) {
    if (b < -life) continue;
    const a = amt(b);
    if (a < 0.05) continue;
    const age = f - b, h = hash(b + seed), lf = age / life;
    const r = (0.05 + age * 0.012) * size * a * (lf > 0.7 ? Math.max(0, 1 - (lf - 0.7) / 0.3) : 1);
    if (r <= 0.004) continue;
    out.push(<T key={b} g={SPH(1, 12)} c={color} flat cast={false} ink={false} p={[o[0] + d[0] * age + (h - 0.5) * 0.5 * lf * size, o[1] + d[1] * age + age * rise * size, o[2] + d[2] * age + (hash(b + 9) - 0.5) * 0.5 * lf * size]} s={r} />);
  }
  return <>{out}</>;
};

export const Scene: React.FC = () => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  gcSprites(f);
  const cam = S.camAt(f);
  const inside = cam.pos[2] < 2.55 && Math.abs(cam.pos[0]) < 4.1 && cam.pos[1] < CH;
  const sp = (n: string, s = 1) => (S.visible(n, f) ? <Sprite key={n} name={n} f={f} pos={S.POS[n](f)} camPos={cam.pos} s={s} /> : null);
  const g = S.gunSlide(f);
  const topDown = cam.pitch < -1.3;
  const pu = S.pupil(f);
  const hp = S.horsePos(f);
  return (
    <AbsoluteFill style={{backgroundColor: '#3a3060'}}>
      <ThreeCanvas width={width} height={height} shadows gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: 44, near: 0.05, far: 6000}}>
        <CamRig c={cam} inside={inside} />
        <group position={cam.pos}>
          <Sky />
        </group>
        <hemisphereLight args={['#b8b0ff', '#6a5a9a', inside ? 0.55 : 0.95]} />
        <ambientLight intensity={inside ? 0.25 : 0.2} color="#d8c8ff" />
        <Sun />
        {/* interior practicals: stove glow + table candle + lantern */}
        <pointLight position={[-2.9, 1.0, -2.2]} intensity={10} distance={7} decay={1.4} color="#ff9a40" />
        <pointLight position={[0.6, 2.3, -0.6]} intensity={14} distance={9} decay={1.3} color="#ffc878" />
        <pointLight position={[2.3, 1.6, 3.4]} intensity={5} distance={5} decay={1.5} color="#ffc060" />
        <Land />
        <Cabin door={S.door(f)} />
        <Stove p={S.STOVE} />
        <Pot p={[S.STOVE[0], S.STOVE[1] + 0.98, S.STOVE[2]]} />
        <Table p={S.TABLE} />
        <Chair p={[S.TABLE[0], FLOOR, S.TABLE[2] - 0.85]} yaw={0} />
        <Chair p={[S.SHERIFF_IN[0] + 0.1, FLOOR, S.SHERIFF_IN[2] - 0.45]} yaw={0.3} tip={S.chairTip(f)} />
        <Rug p={S.RUG} />
        <Shelf p={[2.6, 1.7, -3.45]} />
        <Shelf p={[-1.4, 1.9, -3.45]} />
        <Lantern p={[0.6, 2.35, -0.6]} />
        <RopeCoil p={[3.9, 1.4, -1.0]} r={[0, Math.PI / 2, 0]} />
        <HitchPost p={[3.6, 0, 4.95]} />
        
        {/* the horse: tied at the post, later gallops off with the couple */}
        <Horse p={hp} yaw={S.horseRide(f) > 0 ? Math.PI + 0.08 : -Math.PI / 2} t={f} walk={S.horseRide(f) > 0 ? 1.6 : 0} />
        {/* chimney smoke */}
        <Puffs o={[-4.68, 5.5, -2.55]} d={[0.012, 0.0, 0.006]} f={f} amt={() => 1} size={1.1} color="#d8d0e8" rise={0.035} life={60} seed={3} every={4} />
        {/* stew steam */}
        <Puffs o={[S.STOVE[0], S.STOVE[1] + 1.3, S.STOVE[2]]} d={[0.004, 0.0, 0.006]} f={f} amt={() => 1} size={0.45} color="#ffffff" rise={0.04} life={34} seed={7} every={3} />
        {f >= S.s(11) + 10 && f < S.s(12) && (
          <Puffs o={[S.SHERIFF_IN[0] - 0.45, 1.55, S.SHERIFF_IN[2] - 0.45]} d={[0.008, 0.0005, 0.01]} f={f} amt={(b) => (b > S.s(11) ? 0.8 : 0)} size={0.13} color="#ffffff" rise={0.01} life={20} seed={11} every={3} />
        )}
        {/* sliding revolver */}
        {g.on && <Pistol p={[g.p[0], g.p[1] + 0.06, g.p[2]]} r={[0, g.spin, Math.PI / 2]} s={1.4} />}
        {/* handcuffs drop on the table at the click */}
        {f >= S.s(19) + 8 && f < S.s(22) && (
          <group position={[S.TABLE[0] - 0.5, FLOOR + 0.84 + 0.45 * Math.max(0, 1 - (f - S.s(19) - 8) / 6) ** 2, S.TABLE[2] + 0.25]}>
            <T g={TORUS(0.07, 0.015)} c="#9aa4ae" r={[Math.PI / 2, 0, 0]} />
            <T g={TORUS(0.07, 0.015)} c="#9aa4ae" p={[0.2, 0, 0.05]} r={[Math.PI / 2, 0, 0]} />
          </group>
        )}
        {/* ropes over the tied sheriff */}
        {S.visible('tied', f) &&
          [0.05, 0.32, 0.7].map((x, i) => (
            <T key={'rp' + i} g={TORUS(0.17, 0.022)} c="#e6d6a8" p={[S.TIED[0] + x, FLOOR + 0.16, S.TIED[2]]} r={[0, Math.PI / 2, 0]} s={[1, 0.8, 1.2]} />
          ))}
        <Snow c={inside ? [0, 4, 9] : cam.pos} f={f} n={inside ? 300 : 700} r={inside ? 6 : 8} />
        {sp('sheriff')}
        {sp('wife')}
        {sp('thief')}
        {sp('boy1', 1)}
        {sp('boy2', 1)}
        {S.visible('tied', f) && <Sprite name="tied" f={f} pos={S.TIED} camPos={cam.pos} flat={topDown} />}
      </ThreeCanvas>
      {pu > 0 && (
        <AbsoluteFill
          style={{
            background: `radial-gradient(circle at 50% 50%, #0a0608 ${Math.round(pu * 80)}%, rgba(40,25,15,${(0.9 * pu).toFixed(2)}) ${Math.round(pu * 80 + 8)}%, rgba(0,0,0,0) ${Math.round(pu * 80 + 22)}%)`,
          }}
        />
      )}
    </AbsoluteFill>
  );
};
