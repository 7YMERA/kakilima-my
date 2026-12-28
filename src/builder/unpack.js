import * as THREE from 'three';

/** Packed models store whole numbers with padding. toNonIndexed() and applyMatrix4() get both wrong, so make a copy in plain floats first. */
export function unpack(packed) {
  const g = packed.clone();
  for (const [k, a] of Object.entries(g.attributes)) {
    const src = a.isInterleavedBufferAttribute ? a.data.array : a.array; if (src instanceof Float32Array && !a.isInterleavedBufferAttribute) continue;
    const top = a.normalized ? { Int8Array: 127, Uint8Array: 255, Int16Array: 32767, Uint16Array: 65535 }[src.constructor.name] ?? 1 : 1, out = new Float32Array(a.count * a.itemSize), get = ['getX', 'getY', 'getZ', 'getW'];
    for (let i = 0; i < a.count; i++) for (let j = 0; j < a.itemSize; j++) out[i * a.itemSize + j] = a[get[j]](i) / top;
    g.setAttribute(k, new THREE.BufferAttribute(out, a.itemSize));
  }
  return g;
}
