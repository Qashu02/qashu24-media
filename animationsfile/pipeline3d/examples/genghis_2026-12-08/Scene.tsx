import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Sky, Land, Horse, Arrow, Dust, H} from './World';
import {V3} from './lib';
import * as S from './story';
import {Sprite, gcSprites} from './Sprite';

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
  if (!scene.fog) scene.fog = new THREE.Fog('#f2d6b0', 90, 1200);
  return null;
};

// low warm sun from the west; shadow camera FIXED per scene, snapped to texels
const SUN_DIR = new THREE.Vector3(-0.6, 0.55, -0.45).normalize();
const Sun: React.FC<{focus: V3; size: number}> = ({focus, size}) => {
  const light = useMemo(() => {
    const l = new THREE.DirectionalLight('#ffe0b0', 2.0);
    l.castShadow = true;
    l.shadow.mapSize.set(4096, 4096);
    l.shadow.bias = -0.0008;
    l.shadow.normalBias = 0.04;
    return l;
  }, []);
  l_set(light, focus, size);
  return (
    <>
      <primitive object={light} />
      <primitive object={light.target} />
    </>
  );
};
function l_set(l: THREE.DirectionalLight, focus: V3, size: number) {
  l.position.set(focus[0] + SUN_DIR.x * 80, focus[1] + SUN_DIR.y * 80, focus[2] + SUN_DIR.z * 80);
  l.target.position.set(...focus);
  l.target.updateMatrixWorld();
  const s = l.shadow.camera as THREE.OrthographicCamera;
  if (s.right !== size) {
    s.left = -size; s.right = size; s.top = size; s.bottom = -size; s.near = 1; s.far = 220;
    s.updateProjectionMatrix();
  }
}

export const Scene: React.FC = () => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  gcSprites(f);
  const cam = S.camAt(f);
  const sc = S.scene(f);
  const sh = S.shadowFocus(f);
  const sp = (key: string, name: string, pos: V3, s = 1) => <Sprite key={key} name={name} f={f} pos={pos} camPos={cam.pos} s={s} />;
  const out: React.ReactNode[] = [];

  if (sc === 'battle') {
    // Genghis + his horse
    const hp = S.ghorse(f);
    out.push(<Horse key="gh" p={hp} yaw={Math.PI} t={f} walk={f < S.HIT() ? 1.6 : 0} fall={S.fall(f)} />);
    out.push(sp('g', 'genghis', S.POS.genghis(f)));
    if (f < S.HIT() + 10) out.push(<Dust key="gd" o={[hp[0], hp[1], hp[2] + 1]} f={f} amt={f < S.HIT() ? 1 : 1.8} />);
    S.RIDERS.forEach((_, i) => {
      const p = S.riderHorse(f, i);
      out.push(<Horse key={'rh' + i} p={p} yaw={Math.PI} t={f} walk={f < S.HIT() ? 1.6 : 0.4} ph0={i * 1.3} col={i % 2 ? '#5a3a26' : '#7a4a2a'} />);
      out.push(sp('r' + i, 'warrior', [p[0], p[1] + 0.85, p[2]]));
      out.push(<Dust key={'rd' + i} o={[p[0], p[1], p[2] + 1]} f={f} seed={i * 5} />);
    });
    out.push(sp('j', 'jebe', S.POS.jebe(f)));
    S.ENEMY.forEach((p, i) => out.push(sp('e' + i, 'prisoner', p)));
    const a = S.arrowAt(f);
    if (a.on) out.push(<Arrow key="ar" p={a.p} dir={a.dir} s={1.3} />);
    if (f >= S.HIT()) {
      const h = S.ghorse(f);
      out.push(<Arrow key="ar2" p={[h[0] + 0.25 * S.fall(f), h[1] + 1.9 - 0.9 * S.fall(f), h[2] + 0.9]} dir={[0, -0.4, -1]} s={1.3} />);
    }
  }
  if (sc === 'camp') {
    S.PRIS.forEach((p, i) => out.push(sp('p' + i, 'prisoner', p)));
    S.GUARDS.forEach((p, i) => out.push(sp('gu' + i, 'warrior', p)));
    out.push(sp('j', 'jebe', S.POS.jebe(f)));
    out.push(sp('g', 'genghis', S.POS.genghis(f)));
    out.push(<Horse key="ch1" p={[-7.5, 0, 1.0]} yaw={-0.6} t={f} />);
    out.push(<Horse key="ch2" p={[7.2, 0, 0.2]} yaw={0.4} t={f + 30} col="#5a3a26" />);
  }
  if (sc === 'gallop') {
    const x = S.gallopX(f);
    out.push(<Horse key="jh" p={[x, 0, S.GALLOP_Z]} yaw={-Math.PI / 2} t={f} walk={1.7} />);
    out.push(sp('j', 'jebe', S.POS.jebe(f)));
    out.push(<Dust key="jd" o={[x + 1, 0, S.GALLOP_Z]} f={f} />);
    S.RIDERS2.forEach(([dx, dz], i) => {
      const p: V3 = [x + dx, 0, S.GALLOP_Z + dz];
      out.push(<Horse key={'r2' + i} p={p} yaw={-Math.PI / 2} t={f} walk={1.7} ph0={i * 1.1} col={i % 2 ? '#5a3a26' : '#7a4a2a'} />);
      out.push(sp('w' + i, 'warrior', [p[0], 0.85, p[2]]));
      out.push(<Dust key={'d2' + i} o={[p[0] + 1, 0, p[2]]} f={f} seed={i * 7} />);
    });
  }
  if (sc === 'end') {
    out.push(sp('g', 'genghis', S.G_END));
    for (let i = 0; i < S.HERD_N; i++) {
      const {p, walk} = S.herdHorse(f, i);
      out.push(<Horse key={'hh' + i} p={p} yaw={-Math.PI / 2} t={f} walk={walk} ph0={i * 0.9} saddle={false} />);
      if (i % 3 === 0) out.push(<Dust key={'hd' + i} o={[p[0] + 1, p[1], p[2]]} f={f} seed={i * 3} amt={walk} />);
    }
    const hp = S.HERDER(f);
    out.push(<Horse key="herder" p={hp} yaw={-Math.PI / 2} t={f} walk={1.2} col="#5a3a26" />);
    out.push(sp('hr', 'warrior', [hp[0], hp[1] + 0.85, hp[2]]));
    S.GUARDS.forEach((p, i) => out.push(sp('gu' + i, 'warrior', [p[0] + 1.5, p[1], p[2] - 1.2])));
  }

  return (
    <AbsoluteFill style={{backgroundColor: '#9cc8f0'}}>
      <ThreeCanvas width={width} height={height} shadows gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: 44, near: 0.08, far: 6000}}>
        <CamRig c={cam} />
        <group position={cam.pos}>
          <Sky />
        </group>
        <hemisphereLight args={['#cfe4ff', '#8a7a4a', 1.0]} />
        <ambientLight intensity={0.25} color="#fff0d8" />
        <Sun focus={sh.c} size={sh.size} />
        <Land t={f} city={sc === 'gallop'} />
        {out}
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
