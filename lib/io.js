// Lớp đọc ghi thô: Vercel Blob (bền) và Runtime Cache (nhanh, có thể mất).
import { get, put, list } from '@vercel/blob';
import { getCache } from '@vercel/functions';

const FAKE = process.env.PENTARA_FAKE ? (globalThis.__fake ||= { blob: new Map(), rc: new Map(), puts: 0, gets: 0 }) : null;
export const fake = FAKE;
export class Exists extends Error {}

export async function blobGet(path) {
  if (FAKE) { FAKE.gets++; const x = FAKE.blob.get(path); return x === undefined ? null : JSON.parse(x); }
  const r = await get(path, { access: 'private', useCache: false });
  if (!r || r.statusCode !== 200) return null;
  return JSON.parse(await new Response(r.stream).text());
}

export async function blobPut(path, data, { create = false } = {}) {
  const body = JSON.stringify(data);
  if (FAKE) { FAKE.puts++; if (create && FAKE.blob.has(path)) throw new Exists(); FAKE.blob.set(path, body); return; }
  try {
    await put(path, body, { access: 'private', contentType: 'application/json', addRandomSuffix: false, allowOverwrite: !create, cacheControlMaxAge: 60 });
  } catch (e) {
    if (create && /already exists/i.test(String(e?.message))) throw new Exists();
    throw e;
  }
}

export async function blobList(cursor, limit) {
  if (FAKE) { const K = [...FAKE.blob.keys()].sort(), i = +cursor || 0; return { keys: K.slice(i, i + limit), cursor: String(i + limit), more: i + limit < K.length }; }
  const r = await list({ cursor: cursor || undefined, limit });
  return { keys: r.blobs.map((b) => b.pathname), cursor: r.cursor, more: r.hasMore };
}

const cache = () => { try { return getCache({ namespace: 'pentara' }); } catch { return null; } };
export async function rcGet(key) {
  if (FAKE) { const x = FAKE.rc.get(key); return x === undefined ? null : JSON.parse(x); }
  try { return (await cache()?.get(key)) ?? null; } catch { return null; }
}
export async function rcSet(key, value, ttl = 60 * 86400) {
  if (FAKE) { FAKE.rc.set(key, JSON.stringify(value)); return true; }
  try { const c = cache(); if (!c) return false; await c.set(key, value, { ttl }); return true; } catch { return false; }
}
