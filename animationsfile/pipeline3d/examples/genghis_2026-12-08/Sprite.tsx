import React, {useState} from 'react';
import * as THREE from 'three';
import {continueRender, delayRender, cancelRender, staticFile} from 'remotion';
import MAN from './sprites.json';
import {V3} from './lib';

export const U = 0.00152; // metres per kit unit
type G = {x0: number; x1: number; y0: number; y1: number};
const man = MAN as unknown as Record<string, {frames: Record<string, string>; kind: 'stand' | 'lie'; g: G}>;
const texCache = new Map<string, THREE.Texture>();
const pending = new Map<string, number>();
const subs = new Map<string, Set<() => void>>();
const usedAt = new Map<string, number>();
const geo = new THREE.PlaneGeometry(1, 1);
const matCache = new Map<string, THREE.MeshBasicMaterial>();

export function tex(url: string, f: number, bump: () => void): THREE.Texture | null {
  usedAt.set(url, f);
  const t = texCache.get(url);
  if (t) return t;
  if (!subs.has(url)) subs.set(url, new Set());
  subs.get(url)!.add(bump);
  if (!pending.has(url)) {
    const h = delayRender('sprite ' + url, {timeoutInMilliseconds: 60000});
    pending.set(url, h);
    new THREE.TextureLoader().load(
      url,
      (tx) => {
        tx.colorSpace = THREE.SRGBColorSpace;
        tx.minFilter = THREE.LinearMipmapLinearFilter;
        tx.anisotropy = 4;
        texCache.set(url, tx);
        const hh = pending.get(url)!;
        pending.delete(url);
        subs.get(url)?.forEach((b) => b());
        subs.delete(url);
        // force the r3f canvas to redraw with the new texture before the frame is captured
        setTimeout(() => {
          (window as any).__adv?.();
          requestAnimationFrame(() => {
            (window as any).__adv?.();
            requestAnimationFrame(() => continueRender(hh));
          });
        }, 40);
      },
      undefined,
      (e) => cancelRender(e),
    );
  }
  return null;
}
export function gcSprites(f: number) {
  for (const [url, at] of usedAt) {
    if (Math.abs(f - at) > 2) {
      const t = texCache.get(url);
      if (t) { t.dispose(); texCache.delete(url); matCache.get(url)?.dispose(); matCache.delete(url); }
      usedAt.delete(url);
    }
  }
}
const mat = (url: string, t: THREE.Texture) => {
  let m = matCache.get(url);
  if (!m) { m = new THREE.MeshBasicMaterial({map: t, alphaTest: 0.5, side: THREE.DoubleSide, toneMapped: false}); matCache.set(url, m); }
  return m;
};

export const Sprite: React.FC<{name: string; f: number; pos: V3; camPos: V3; s?: number; fixedYaw?: number}> = ({name, f, pos, camPos, s = 1, fixedYaw}) => {
  const [, setN] = useState(0);
  const m = man[name];
  const file = m?.frames[String(f)];
  if (!file) return null;
  const url = staticFile(`sprites/${name}/${file}`);
  const t = tex(url, f, () => setN((n) => n + 1));
  if (!t) return null;
  const g = m.g;
  const yaw = fixedYaw ?? Math.atan2(camPos[0] - pos[0], camPos[2] - pos[2]);
  if (m.kind === 'lie') {
    // rotated card: width = body length, height = body width; rest the back on the ground
    const w = (g.y1 - g.y0) * U * s, h = (g.x1 - g.x0) * U * s;
    return (
      <group position={[pos[0], 0, pos[2]]} rotation={[0, yaw, 0]}>
        <mesh geometry={geo} material={mat(url, t)} position={[0, pos[1] + h / 2 - 0.12, 0]} scale={[w, h, 1]} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, pos[1] + 0.04, 0]} scale={[w * 0.55, 0.35, 1]}>
          <circleGeometry args={[1, 20]} />
          <meshBasicMaterial color="#000000" transparent opacity={0.2} depthWrite={false} />
        </mesh>
      </group>
    );
  }
  const w = (g.x1 - g.x0) * U * s, h = (g.y1 - g.y0) * U * s;
  const cy = pos[1] - g.y1 * U * s + h / 2;
  return (
    <group position={[pos[0], 0, pos[2]]} rotation={[0, yaw, 0]}>
      <mesh geometry={geo} material={mat(url, t)} position={[0, cy, 0]} scale={[w, h, 1]} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, pos[1] + 0.03, 0.05]} scale={[0.45 * s, 0.24 * s, 1]}>
        <circleGeometry args={[1, 20]} />
        <meshBasicMaterial color="#3a1a10" transparent opacity={0.25} depthWrite={false} />
      </mesh>
    </group>
  );
};

// fixed picture on a plane (portrait), w x h metres
export const Picture: React.FC<{file: string; f: number; p: V3; yaw: number; w: number; h: number}> = ({file, f, p, yaw, w, h}) => {
  const [, setN] = useState(0);
  const url = staticFile(file);
  const t = tex(url, f, () => setN((n) => n + 1));
  if (!t) return null;
  return <mesh geometry={geo} material={mat(url, t)} position={p} rotation={[0, yaw, 0]} scale={[w, h, 1]} />;
};
