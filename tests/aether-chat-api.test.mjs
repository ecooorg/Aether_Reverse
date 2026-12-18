// Behaviour of the authenticated chat API Worker (aether-api/worker.js) against an in-memory KV (audit 2026-12-18).
import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../aether-api/worker.js';

const SECRET = 'workflow-secret';
function kv(failing = false) {
  const store = new Map();
  return {
    store,
    writes: 0,
    async list({ prefix }) { if (failing) throw new Error('down'); return { keys: [...store.keys()].filter(k => k.startsWith(prefix)).sort().map(name => ({ name })), list_complete: true }; },
    async get(key) { if (failing) throw new Error('down'); return store.has(key) ? store.get(key) : null; },
    async put(key, value) { this.writes++; store.set(key, value); },
  };
}
const env = (over = {}) => ({ AETHER_CHAT: kv(), SESSION_ENCRYPTION_KEY: 'k'.repeat(32), AETHER_WORKFLOW_SECRET: SECRET, GIT_SHA: 'abc123', ...over });
const result = (e, body, init = {}) => worker.fetch(new Request('https://chat.test/api/result', {
  method: 'POST', headers: { Authorization: 'Bearer ' + SECRET, 'Content-Type': 'application/json' }, body: JSON.stringify(body), ...init,
}), e);

test('health reports the deployed commit without a session', async () => {
  const res = await worker.fetch(new Request('https://chat.test/health'), env());
  assert.deepEqual(await res.json(), { ok: true, service: 'aether-chat-api', commit: 'abc123' });
});

test('a storage failure is a 503, not an empty history', async () => {
  const res = await result(env({ AETHER_CHAT: kv(true) }), { message_id: 'x', reply: 'hi' });
  assert.equal(res.status, 503);
  assert.equal((await res.json()).error, 'storage_unavailable');
});

test('an oversized result body is refused after a bounded read, without Content-Length', async () => {
  let pulled = 0;
  const body = new ReadableStream({ pull(c) { pulled++; if (pulled > 200) return c.close(); c.enqueue(new Uint8Array(4096)); } });
  const res = await worker.fetch(new Request('https://chat.test/api/result', {
    method: 'POST', body, duplex: 'half', headers: { Authorization: 'Bearer ' + SECRET },
  }), env());
  assert.equal(res.status, 413);
  assert.ok(pulled < 20, 'stream cancelled early, pulled ' + pulled);
});

test('a result writes only the answered message and one deterministic reply; a duplicate adds nothing', async () => {
  const e = env();
  // seed one queued user message through the same sealing code: send cannot run here (no session), so use the
  // worker's own result path on a record written by a first result attempt
  const { webcrypto } = await import('node:crypto');
  const key = await webcrypto.subtle.importKey('raw', await webcrypto.subtle.digest('SHA-256', new TextEncoder().encode(e.SESSION_ENCRYPTION_KEY)), { name: 'AES-GCM' }, false, ['encrypt']);
  const seal = async value => {
    const iv = webcrypto.getRandomValues(new Uint8Array(12));
    const data = new Uint8Array(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(value))));
    return Buffer.from([...iv, ...data]).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  };
  const id = 't' + String(Date.now()).padStart(13, '0') + '-u1';
  const other = 't' + String(Date.now() - 5000).padStart(13, '0') + '-u0';
  e.AETHER_CHAT.store.set('message:ecooorg:' + other, await seal({ id: other, role: 'user', content: 'older', created_at: new Date(Date.now() - 5000).toISOString(), status: 'queued' }));
  e.AETHER_CHAT.store.set('message:ecooorg:' + id, await seal({ id, role: 'user', content: 'hello', created_at: new Date().toISOString(), status: 'queued' }));
  e.AETHER_CHAT.store.set('message:ecooorg:corrupt', 'not-a-sealed-record');
  const [a, b] = await Promise.all([result(e, { message_id: id, reply: 'answer' }), result(e, { message_id: id, reply: 'answer' })]);
  assert.deepEqual([a.status, b.status], [200, 200]);
  const replies = [...e.AETHER_CHAT.store.keys()].filter(k => k.includes('-reply-' + id));
  assert.equal(replies.length, 1, 'concurrent duplicate results share one reply key');
  assert.equal(e.AETHER_CHAT.writes, 4, 'each result writes the message and its reply only, never the rest of the history');
  const again = await result(e, { message_id: id, reply: 'answer' });
  assert.equal((await again.json()).duplicate, true);
});
