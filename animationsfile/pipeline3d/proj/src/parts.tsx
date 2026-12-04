import React, {createContext, useContext} from 'react';
export const NoRecv = createContext(false);
import * as THREE from 'three';
import {INK, inkGeo, toonMat, flatMat, UNITCYL, SPH, BOX, HEMI, TORUS, CYL, quatFromTo, V3, PI} from './lib';

type TP = {
  g: THREE.BufferGeometry;
  c: string;
  p?: V3;
  r?: V3;
  s?: V3 | number;
  q?: THREE.Quaternion;
  ink?: boolean;
  flat?: boolean;
  cast?: boolean;
  recv?: boolean;
};
// toon mesh + ink hull
export const T: React.FC<TP> = ({g, c, p = [0, 0, 0], r, s = 1, q, ink = true, flat = false, cast = true, recv = true}) => {
  const noRecv = useContext(NoRecv);
  const sc: V3 = typeof s === 'number' ? [s, s, s] : s;
  return (
    <group position={p} rotation={r ? new THREE.Euler(...r) : undefined} quaternion={q} scale={sc}>
      <mesh geometry={g} material={flat ? flatMat(c) : toonMat(c)} castShadow={cast} receiveShadow={recv && !noRecv} />
      {ink && <mesh geometry={inkGeo(g)} material={INK} />}
    </group>
  );
};

export const Limb: React.FC<{a: V3; b: V3; r: number; c: string; joints?: boolean}> = ({a, b, r, c, joints = true}) => {
  const {q, len, mid} = quatFromTo(a, b);
  return (
    <>
      <T g={UNITCYL()} c={c} p={mid} q={q} s={[r, len, r]} />
      {joints && <T g={SPH(1, 12)} c={c} p={b} s={r} ink={false} />}
    </>
  );
};

export type Pose = {
  x: number;
  y: number;
  z: number;
  yaw: number;
  phase: number;
  walk: number;
  headYaw: number;
  headPitch: number;
  surprise: number; // eyes/brows/mouth + arms up
  armsOut: number;
  tuck: number;
  wave: number;
  hold: number; // right arm forward (holding)
  lift: number; // raise held object
  blink: number;
  breathe: number;
  t: number; // frame for small oscillations
  sit?: number;
  reach?: number; // both arms forward (yoke / steering)
  point?: number; // left arm points forward-up
  smile?: number;
  scratch?: number; // right hand to head
  scale?: number;
};

export type Look = {shirt: string; pants: string; skin: string; shoe: string; cap?: string; mustache?: boolean; apron?: boolean; tall?: number; pilot?: string; helmet?: string; vest?: string; hair?: string};

// arm direction from abduction r, forward swing sw
const dir = (s: number, r: number, sw: number): V3 => [s * Math.sin(r), -Math.cos(r) * Math.cos(sw), Math.cos(r) * Math.sin(sw)];
const add = (a: V3, d: V3, L: number): V3 => [a[0] + d[0] * L, a[1] + d[1] * L, a[2] + d[2] * L];

export function handPos(p: Pose, look: Look, side: number): V3 {
  // returns local-space hand pos (for attaching props)
  return armJoints(p, look, side).hand;
}

function armJoints(p: Pose, look: Look, s: number) {
  const k = look.tall ?? 1;
  const legPhase = p.phase + (s > 0 ? PI : 0);
  const bob = -p.walk * 0.035 * (1 - Math.abs(Math.cos(p.phase))) + p.breathe * 0.008;
  const sh: V3 = [s * 0.235, 1.2 * k + bob, 0];
  let r = 0.12 + p.surprise * 2.1 + p.armsOut * 1.25;
  let sw = -p.walk * 0.55 * Math.sin(legPhase) + p.surprise * 0.25 + 0.04 * Math.sin(p.t * 0.07 + s);
  let e = 0.25 + p.walk * 0.3 - p.surprise * 0.2;
  let r2off = p.surprise * 0.3 + p.armsOut * 0.1;
  if (s < 0 && p.hold > 0) {
    // right arm (s=-1) holds forward
    r = r * (1 - p.hold) + 0.18 * p.hold;
    sw = sw * (1 - p.hold) + (0.95 + p.lift * 0.9) * p.hold;
    e = e * (1 - p.hold) + 0.35 * p.hold;
    r2off *= 1 - p.hold;
  }
  if (s < 0 && p.wave > 0) {
    r = r * (1 - p.wave) + 2.55 * p.wave;
    sw = sw * (1 - p.wave) + 0.2 * p.wave;
    r2off = r2off * (1 - p.wave) + (0.35 + 0.45 * Math.sin(p.t * 0.55)) * p.wave;
    e = e * (1 - p.wave);
  }
  const rc = p.reach ?? 0;
  if (rc > 0) {
    r = r * (1 - rc) + 0.25 * rc;
    sw = sw * (1 - rc) + (1.15 + 0.05 * Math.sin(p.t * 0.2 + s)) * rc;
    e = e * (1 - rc) + 0.25 * rc;
  }
  const pt = p.point ?? 0;
  if (s > 0 && pt > 0) {
    r = r * (1 - pt) + 0.35 * pt;
    sw = sw * (1 - pt) + (1.75 + 0.06 * Math.sin(p.t * 0.4)) * pt;
    e = e * (1 - pt);
    r2off *= 1 - pt;
  }
  const scr = p.scratch ?? 0;
  if (s < 0 && scr > 0) {
    r = r * (1 - scr) + 1.9 * scr;
    sw = sw * (1 - scr) + 0.5 * scr;
    r2off = r2off * (1 - scr) + (1.3 + 0.15 * Math.sin(p.t * 0.9)) * scr;
    e = e * (1 - scr) + 0.6 * scr;
  }
  const d1 = dir(s, r, sw);
  const elbow = add(sh, d1, 0.3 * k);
  const d2 = dir(s, r + r2off, sw + e);
  const hand = add(elbow, d2, 0.28 * k);
  return {sh, elbow, hand};
}

export const Character: React.FC<{p: Pose; look: Look; children?: React.ReactNode}> = ({p, look, children}) => {
  const k = look.tall ?? 1;
  const bob = -p.walk * 0.035 * (1 - Math.abs(Math.cos(p.phase))) + p.breathe * 0.008;
  const L1 = 0.38 * k,
    L2 = 0.37 * k;
  const hipY = 0.75 * k + bob;
  const legs = [1, -1].map((s) => {
    const lp = p.phase + (s > 0 ? 0 : PI);
    let a = p.walk * 0.5 * Math.sin(lp);
    let b = p.walk * 0.95 * Math.max(0, Math.cos(lp));
    a = a * (1 - p.tuck) + (s > 0 ? 0.7 : -0.2) * p.tuck;
    b = b * (1 - p.tuck) + 1.3 * p.tuck;
    const st = p.sit ?? 0;
    a = a * (1 - st) + 1.5 * st;
    b = b * (1 - st) + 1.5 * st;
    const hip: V3 = [s * 0.095, hipY, 0];
    const knee: V3 = [hip[0], hip[1] - L1 * Math.cos(a), L1 * Math.sin(a)];
    const foot: V3 = [hip[0], knee[1] - L2 * Math.cos(a - b), knee[2] + L2 * Math.sin(a - b)];
    return {hip, knee, foot, s};
  });
  const arms = [1, -1].map((s) => ({s, ...armJoints(p, look, s)}));
  const bl = p.blink;
  const eyeS = 1 + p.surprise * 0.3;
  const sway = 0.02 * Math.sin(p.t * 0.06);
  return (
    <NoRecv.Provider value={true}><group position={[p.x, p.y - (p.sit ?? 0) * 0.3 * k * (p.scale ?? 1), p.z]} rotation={[0, p.yaw, 0]} scale={p.scale ?? 1}>
      {/* legs */}
      {legs.map((l) => (
        <group key={l.s}>
          <Limb a={l.hip} b={l.knee} r={0.042} c={look.pants} />
          <Limb a={l.knee} b={l.foot} r={0.042} c={look.pants} joints={false} />
          <T g={SPH(1, 16)} c={look.shoe} p={[l.foot[0], l.foot[1] + 0.03, l.foot[2] + 0.05]} s={[0.065, 0.045, 0.11]} />
        </group>
      ))}
      {/* torso */}
      <group position={[0, 0, 0]} rotation={[0.04 * p.walk + sway * 0.5, 0, sway]}>
        <T g={SPH(1, 24)} c={look.shirt} p={[0, 1.0 * k + bob, 0]} s={[0.22, 0.31 * k * (1 + p.breathe * 0.012), 0.18]} />
        {look.vest && <T g={SPH(1, 20)} c={look.vest} p={[0, 1.02 * k + bob, 0]} s={[0.226, 0.25 * k, 0.186]} />}
        {look.apron && <T g={SPH(1, 20)} c="#fbf7ef" p={[0, 0.95 * k + bob, 0.05]} s={[0.17, 0.25 * k, 0.15]} />}
        <T g={SPH(1, 16)} c={look.pants} p={[0, 0.78 * k + bob, 0]} s={[0.17, 0.08, 0.14]} />
      </group>
      {/* arms */}
      {arms.map((a) => (
        <group key={a.s}>
          <Limb a={a.sh} b={a.elbow} r={0.034} c={look.shirt} />
          <Limb a={a.elbow} b={a.hand} r={0.03} c={look.skin} joints={false} />
          <T g={SPH(1, 12)} c={look.skin} p={a.hand} s={0.05} />
        </group>
      ))}
      {/* head */}
      <group position={[0, 1.48 * k + bob, 0]} rotation={[p.headPitch, p.headYaw, sway * 0.6]}>
        <group position={[0, 0.02, 0]}>
          <T g={SPH(1, 32)} c={look.skin} s={[0.27, 0.26, 0.25]} />
          <T g={SPH(1, 12)} c={look.skin} p={[0.265, 0, 0]} s={0.055} />
          <T g={SPH(1, 12)} c={look.skin} p={[-0.265, 0, 0]} s={0.055} />
          {[1, -1].map((s) => (
            <group key={s}>
              <T g={SPH(1, 16)} c="#ffffff" p={[s * 0.095, 0.05, 0.205]} s={[0.07 * eyeS, 0.088 * eyeS * (1 - bl * 0.9), 0.05]} flat />
              <T g={SPH(1, 12)} c="#111111" p={[s * 0.09, 0.05, 0.25]} s={[0.034 * (1 - p.surprise * 0.3), 0.04 * (1 - bl), 0.02]} ink={false} flat />
              {!look.cap && <T g={BOX(1, 1, 1)} c="#1b1412" p={[s * 0.1, 0.17 + p.surprise * 0.045, 0.21]} r={[0, 0, s * (0.12 - p.surprise * 0.3)]} s={[0.1, 0.02, 0.03]} ink={false} flat />}
            </group>
          ))}
          <T g={SPH(1, 12)} c={look.skin} p={[0, -0.03, 0.255]} s={[0.04, 0.045, 0.04]} />
          {(p.smile ?? 0) > 0.5 && p.surprise < 0.3 ? (
            <T g={TORUS(0.06, 0.014, PI)} c="#5a1f1a" p={[0, -0.1, 0.225]} r={[0, 0, PI]} ink={false} flat />
          ) : (
            <T g={SPH(1, 12)} c="#5a1f1a" p={[0, -0.13, 0.215]} s={[0.065 - p.surprise * 0.02, 0.018 + p.surprise * 0.05, 0.03]} ink={false} flat />
          )}
          {look.mustache && (
            <>
              <T g={SPH(1, 12)} c="#3a2a22" p={[0.05, -0.085, 0.235]} r={[0, 0, -0.3]} s={[0.065, 0.025, 0.03]} />
              <T g={SPH(1, 12)} c="#3a2a22" p={[-0.05, -0.085, 0.235]} r={[0, 0, 0.3]} s={[0.065, 0.025, 0.03]} />
            </>
          )}
          {look.pilot && (
            <>
              <T g={CYL(0.25, 0.27, 0.12, 24)} c={look.pilot} p={[0, 0.2, -0.01]} />
              <T g={CYL(0.31, 0.31, 0.03, 24)} c={look.pilot} p={[0, 0.27, -0.01]} r={[-0.1, 0, 0]} />
              <T g={BOX(1, 1, 1)} c="#1d1d24" p={[0, 0.16, 0.23]} r={[-0.35, 0, 0]} s={[0.3, 0.02, 0.12]} />
              <T g={BOX(1, 1, 1)} c="#e7c24a" p={[0, 0.22, 0.25]} s={[0.07, 0.04, 0.02]} ink={false} />
            </>
          )}
          {look.helmet && (
            <>
              <T g={SPH(1, 20)} c={look.helmet} p={[0, 0.04, -0.01]} s={[0.3, 0.29, 0.29]} />
              <T g={BOX(1, 1, 1)} c="#222831" p={[0, 0.06, 0.22]} r={[0.2, 0, 0]} s={[0.36, 0.12, 0.1]} />
            </>
          )}
          {look.hair && (
            <T g={HEMI(1)} c={look.hair} p={[0, 0.05, -0.02]} s={[0.28, 0.24, 0.265]} />
          )}
          {look.cap && (
            <>
              <T g={HEMI(1)} c={look.cap} p={[0, 0.115, 0]} s={[0.278, 0.2, 0.262]} />
              <T g={BOX(1, 1, 1)} c={look.cap} p={[0, 0.13, 0.27]} r={[-0.18, 0, 0]} s={[0.3, 0.025, 0.18]} />
            </>
          )}
        </group>
      </group>
      {children}
    </group></NoRecv.Provider>
  );
};
