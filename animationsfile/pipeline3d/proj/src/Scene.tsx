import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Sky, Desert, Saloon, Rail, Depot, WaterTower, Canyon, Train, Bear, LawBook, Pistol, Bills, Mug, BX, H} from './World';
import {T} from './parts';
import {SPH, HEMI, V3, clamp, hash} from './lib';
import * as S from './story';
import {Sprite, Picture, gcSprites} from './Sprite';

const CamRig: React.FC<{c: S.Cam}> = ({c}) => {
  const {camera, scene, advance} = useThree();
  (window as any).__adv = () => advance(performance.now());
  const cam = camera as THREE.PerspectiveCamera;
  cam.position.set(...c.pos);
  cam.rotation.order = 'YXZ';
  cam.rotation.set(c.pitch, c.yaw + Math.PI, c.roll);
  cam.fov = c.fov;
  cam.near = 0.08;
  cam.far = 6000;
  cam.updateProjectionMatrix();
  cam.updateMatrixWorld();
  if (!scene.fog) scene.fog = new THREE.Fog('#f2c9a0', 120, 1400);
  return null;
};

// low golden sun from the west, in front of the saloon
const SUN_DIR = new THREE.Vector3(-0.62, 0.42, 0.66).normalize();
const Sun: React.FC<{focus: V3; size: number}> = ({focus, size}) => {
  const light = useMemo(() => {
    const l = new THREE.DirectionalLight('#ffd2a0', 3.0);
    l.castShadow = true;
    l.shadow.mapSize.set(2048, 2048);
    l.shadow.bias = -0.0012;
    l.shadow.normalBias = 0.05;
    return l;
  }, []);
  light.position.set(focus[0] + SUN_DIR.x * size * 3, focus[1] + SUN_DIR.y * size * 3, focus[2] + SUN_DIR.z * size * 3);
  light.target.position.set(...focus);
  light.target.updateMatrixWorld();
  const s = light.shadow.camera as THREE.OrthographicCamera;
  s.left = -size; s.right = size; s.top = size; s.bottom = -size; s.near = 0.5; s.far = size * 8;
  s.updateProjectionMatrix();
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
    if (b < 0) continue;
    const a = amt(b);
    if (a < 0.05) continue;
    const age = f - b, h = hash(b + seed), lf = age / life;
    const r = (0.05 + age * 0.012) * size * a * (lf > 0.7 ? Math.max(0, 1 - (lf - 0.7) / 0.3) : 1);
    if (r <= 0.004) continue;
    out.push(<T key={b} g={SPH(1, 12)} c={color} flat cast={false} p={[o[0] + d[0] * age + (h - 0.5) * 0.4 * lf * size, o[1] + d[1] * age + age * rise * size, o[2] + d[2] * age + (hash(b + 9) - 0.5) * 0.4 * lf * size]} s={r} />);
  }
  return <>{out}</>;
};

export const Scene: React.FC = () => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  gcSprites(f);
  const cam = S.camAt(f);
  const fwd: V3 = [Math.sin(cam.yaw) * Math.cos(cam.pitch), Math.sin(cam.pitch), Math.cos(cam.yaw) * Math.cos(cam.pitch)];
  const above = cam.pos[1] - (cam.pos[0] < -150 ? -H : 0);
  const dist = clamp(Math.abs(above) * 1.1 + 4, 6, 90);
  const focus: V3 = [cam.pos[0] + fwd[0] * dist, cam.pos[1] + fwd[1] * dist, cam.pos[2] + fwd[2] * dist];
  const shadowSize = clamp(dist * 0.9, 10, 110);
  const inCanyon = cam.pos[0] < -120;
  const sp = (n: string, s = 1) => (S.visible(n, f) ? <Sprite key={n} name={n} f={f} pos={S.POS[n](f)} camPos={cam.pos} s={s} /> : null);
  const pistolOnBar: V3 = [-0.2, 1.62 + (1 - S.pistolSlam(f)) * 0.0, -5.95];
  return (
    <AbsoluteFill style={{backgroundColor: '#f2c9a0'}}>
      <ThreeCanvas width={width} height={height} shadows gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: 44, near: 0.08, far: 6000}}>
        <CamRig c={cam} />
        <group position={cam.pos}>
          <Sky />
        </group>
        <hemisphereLight args={['#bcd0ff', '#7a5aa0', 1.05]} />
        <ambientLight intensity={0.18} color="#c8c0ff" />
        <Sun focus={focus} size={shadowSize} />
        {/* interior practicals */}
        <pointLight position={[-0.5, 2.9, -3.5]} intensity={14} distance={10} decay={1.5} color="#ffc070" />
        <pointLight position={[1.5, 2.6, -6.2]} intensity={8} distance={7} decay={1.5} color="#ffb060" />
        <Desert />
        <Canyon />
        <Rail x0={-60} x1={BX - 40} z={0.9} />
        <Rail x0={BX - 40} x1={BX + 40} z={0.9} />
        <Rail x0={-60} x1={140} z={12} />
        <Saloon doorSwing={S.doorSwing(f)} />
        <Depot />
        <WaterTower p={[-12, 0, 16]} />
        <Train x={S.trainX(f)} z={12} t={f * (f < 1160 ? 1 : 0)} />
        <Bear p={[-4.45, S.FLOOR, -5.4]} yaw={0.5} t={f} drink={S.bearDrink(f)} />
        <Mug p={[-2.95, 1.55, -5.75]} tilt={0} />
        <group position={[-4.45 + 0.55, S.FLOOR + 1.15 + S.bearDrink(f) * 0.45, -5.4 + 0.35]} rotation={[0, 0, S.bearDrink(f) * 1.4]}>
          <Mug p={[0, 0, 0]} />
        </group>
        <Mug p={[1.6, 1.55, -5.8]} />
        <LawBook p={[0.9, 1.55, -5.95]} />
        <Puffs o={[-0.1, 1.75, -6.3]} d={[0.01, 0.002, 0.02]} f={f} amt={S.gunsmoke} size={1.0} color="#d8d0c8" rise={0.02} life={22} seed={4} />
        <Picture file="sprites/portrait/p.png" f={f} p={[-5.06, 2.4, -3.2]} yaw={Math.PI / 2} w={0.95} h={1.3} />
        {/* canyon props: the worker's pistol + $40 on the ground */}
        <group position={[BX + 3.0, -H + 0.03, 10.6]} rotation={[-Math.PI / 2, 0, 0.4]}>
          <Picture file="sprites/prop.png" f={f} p={[0, 0, 0]} yaw={0} w={0.8} h={0.62} />
        </group>
        {/* the falling cap */}
        {f >= 498 && f < 533 && (() => {
          const hp = S.hatFall(f);
          return (
            <group position={hp} rotation={[f * 0.3, f * 0.2, f * 0.25]}>
              <T g={HEMI(1)} c="#3f6fa8" s={[0.55, 0.36, 0.5]} /><T g={HEMI(1)} c="#e9e2d2" p={[0, -0.02, 0.35]} s={[0.4, 0.05, 0.3]} />
            </group>
          );
        })()}
        {/* dust drifting on the street + kicked up by the train */}
        <Puffs o={[S.trainX(f) - 3, 0.4, 12]} d={[0.02, 0, 0.01]} f={f} amt={(b) => (b > 1100 && b < 1165 ? 1 : 0)} size={1.6} color="#e8c89c" rise={0.015} life={30} seed={9} />
        <Puffs o={[S.trainX(f) + 2.7, 4.2, 12]} d={[0.01, 0, 0]} f={f} amt={(b) => (b > 1100 && b < 1170 ? 1 : 0)} size={1.8} color="#eeeeee" rise={0.05} life={36} seed={2} />
        {sp('bean', 1)}
        {sp('jury0')}
        {sp('jury1')}
        {sp('jury2')}
        {sp('jury3')}
        {sp('worker_walk')}
        {S.visible('worker_lie', f) && <Sprite name="worker_lie" f={f} pos={S.WORKER_LIE} camPos={cam.pos} />}
        {sp('lillie')}
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
