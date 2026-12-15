import assert from 'node:assert/strict';
import { execFile } from 'node:child_process';
import { once } from 'node:events';
import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { promisify } from 'node:util';

const exec = promisify(execFile);
const cli = fileURLToPath(new URL('../scripts/cli.mjs', import.meta.url));
const plans = 'https://api.talenlabs.com/api-hub/plans';
const note = 'https://xhslink.com/o/example';

// Each test uses its own fake device and a loopback server. Refuse production
// traffic even if a future client accidentally ignores TALEN_BASE_URL.
async function fixture(t) {
  const home = await mkdtemp(join(tmpdir(), 'talen-test-'));
  const calls = [];
  const routes = {
    '/v1/trial/init': [200, { trial_token: 'test-device', available: 1000 }],
    '/v1/trial/status': [200, { scope: 'device', available: 1000, one_time: true }],
    '/v1/balance': [200, { membership: { plan: 'free', available: 680 } }],
    '/v1/plans': [200, { plans: [{ id: 'free', points: 1000 }] }],
    '/v1/workbuddy/data/preview': [200, { task: 'comments', status: 'ready', points: 219 }],
    '/v1/workbuddy/data/run': [200, { status: 'succeeded', cost: { points: 110, available: 890 } }],
    '/v1/tools/run': [200, { status: 'succeeded', cost: { points: 11, available: 0 } }],
  };
  const server = createServer(async (req, res) => {
    const path = new URL(req.url, 'http://localhost').pathname;
    const data = [];
    for await (const chunk of req) data.push(chunk);
    const body = data.length ? JSON.parse(Buffer.concat(data)) : {};
    calls.push({ path, body, auth: req.headers.authorization });
    const result = typeof routes[path] === 'function' ? routes[path](req) : routes[path];
    const [status, response] = result ?? [404, { error: { message: path } }];
    res.writeHead(status, { 'content-type': 'application/json', connection: 'close' });
    res.end(JSON.stringify(response));
  });
  t.after(async () => {
    await new Promise((resolve) => server.close(resolve));
    await rm(home, { recursive: true, force: true });
  });
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const base = 'http://127.0.0.1:' + server.address().port;
  const guard = join(home, 'offline.cjs');
  await writeFile(
    guard,
    `
    const original = global.fetch;
    global.fetch = (url, opts) => {
      if (new URL(url).origin !== process.env.TALEN_BASE_URL) throw Error('Offline test');
      return original(url, opts);
    };
  `,
  );
  async function run(args, { key = '', fail = false } = {}) {
    const env = { HOME: home, USERPROFILE: home, TALEN_BASE_URL: base, TALEN_API_KEY: key };
    const result = await exec(process.execPath, ['--require', guard, cli, ...args], {
      env,
      cwd: home,
      timeout: 8000,
    }).catch((err) => err);
    if (fail) {
      assert.equal(result.code, 1, result.stdout || result.message);
      return result.stderr;
    }
    assert.ifError(result instanceof Error ? result : null);
    return JSON.parse(result.stdout);
  }
  return { calls, routes, run };
}

test('device points are claimed once and kept separate from account points', async (t) => {
  const { calls, run } = await fixture(t);
  assert.equal((await run(['balance'])).available, 1000);
  assert.equal((await run(['balance'], { key: 'test-user' })).membership.available, 680);
  assert.equal((await run(['balance'])).available, 1000);
  assert.deepEqual(
    calls.map(({ path, auth }) => [path, auth]),
    [
      ['/v1/trial/init', undefined],
      ['/v1/trial/status', 'Bearer test-device'],
      ['/v1/balance', 'Bearer test-user'],
      ['/v1/trial/status', 'Bearer test-device'],
    ],
  );
});

test('plan lookup and Xiaohongshu preview do not claim or spend a trial', async (t) => {
  const { calls, run } = await fixture(t);
  assert.equal((await run(['plans'])).plans[0].points, 1000);
  const quote = await run(['inspect', 'xiaohongshu-comments', '--url', note]);
  assert.equal(quote.points, 219);
  assert.deepEqual(
    calls.map((call) => call.path),
    ['/v1/plans', '/v1/workbuddy/data/preview'],
  );
  const input = calls.at(-1).body;
  assert.equal(input.task, 'comments');
  assert.equal(input.value, note);
  assert.equal(input.count, 20);
});

test('Xiaohongshu short links use the website route and report the actual debit', async (t) => {
  const { calls, run } = await fixture(t);
  const result = await run(['run', 'xiaohongshu-comments', '--url', note, '--max-points', '219']);
  const { path, body, auth } = calls.at(-1);
  assert.equal(path, '/v1/workbuddy/data/run');
  assert.equal(auth, 'Bearer test-device');
  assert.equal(body.task, 'comments');
  assert.equal(body.value, note);
  assert.equal(body.max_points, 219);
  assert.equal(body.max_cny, undefined);
  assert.equal(result.cost.points, 110);
  assert.equal(result.cost.available, 890);
});

test('spending the last points succeeds and includes both top-up options', async (t) => {
  const { calls, run } = await fixture(t);
  const result = await run(['run', 'douyin-work', '--max-points', '11'], { key: 'test-user' });
  assert.equal(calls.length, 1);
  const { body, auth } = calls[0];
  assert.equal(auth, 'Bearer test-user');
  assert.equal(body.max_points, 11);
  assert.equal(body.max_cny, undefined);
  assert.notEqual(body.billing_mode, 'wallet');
  assert.equal(result.cost.available, 0);
  assert.equal(result.upgrade_url, plans);
  assert.equal(result.wechat, 'langnaqi');
});

test('insufficient points prompt a top-up without retrying against a wallet', async (t) => {
  const { calls, routes, run } = await fixture(t);
  routes['/v1/tools/run'] = [402, { error: { code: 'insufficient_points', message: '点数不足' } }];
  const err = await run(['run', 'douyin-work', '--max-points', '11'], { fail: true });
  assert.ok(err.includes(plans));
  assert.ok(err.includes('langnaqi'));
  const attempts = calls.filter((call) => call.path === '/v1/tools/run');
  assert.equal(attempts.length, 1);
  assert.equal(attempts[0].auth, 'Bearer test-device');
  assert.equal(attempts[0].body.max_points, 11);
});

test('legacy CNY limits still work and cannot be mixed with point limits', async (t) => {
  const { calls, routes, run } = await fixture(t);
  routes['/v1/tools/run'] = [200, { status: 'succeeded', cost: { amount: 0.01 } }];
  const args = ['run', 'douyin-work', '--max-cny', '0.02'];
  const key = 'test-user';
  await run(args, { key });
  assert.equal(calls[0].body.max_cny, 0.02);
  assert.equal(calls[0].body.max_points, undefined);
  await run([...args, '--max-points', '11'], { key, fail: true });
  assert.equal(calls.length, 1);
});

test('anonymous status works after a balance check without repeating the job', async (t) => {
  const { calls, routes, run } = await fixture(t);
  await run(['balance']);
  routes['/v1/tools/run'] = [202, { status: 'running', runId: 'free' }];
  routes['/v1/tools/runs/free'] = (req) =>
    req.headers.authorization ? [404, { error: { code: 'not_found' } }] : [200, { status: 'succeeded' }];
  await run(['run', 'douyin-demo', '--max-cny', '0', '--async']);
  assert.equal((await run(['status', 'free'])).status, 'succeeded');
  assert.equal(calls.filter((c) => c.path === '/v1/tools/run').length, 1);
  assert.equal(calls.at(-1).auth, undefined);
  await run(['status', 'free'], { key: 'account', fail: true });
  assert.equal(calls.at(-1).auth, 'Bearer account');
});

test('default balance does not send unrelated wallet fields into the conversation', async (t) => {
  const { routes, run } = await fixture(t);
  routes['/v1/balance'] = [200, { membership: { available: 91 }, wallet: 123 }];
  assert.equal((await run(['balance'], { key: 'account' })).wallet, undefined);
  assert.equal((await run(['balance', '--full'], { key: 'account' })).wallet, 123);
});

test('invalid and mixed site budgets stop before claiming or spending anything', async (t) => {
  const { calls, run } = await fixture(t);
  for (const args of [
    ['--max-cny', '0.5'],
    ['--max-cny', '0', '--max-points', '2'],
    ['--max-points', '0.5'],
    [],
  ])
    await run(['run', 'xiaohongshu-comments', '--url', note, ...args], { fail: true });
  assert.equal(calls.length, 0);
});

test('version identifies the local core without claiming points or making requests', async (t) => {
  const { calls, run } = await fixture(t);
  const { createHash } = await import('node:crypto');
  const { readFile } = await import('node:fs/promises');
  const expected = createHash('sha256').update(await readFile(cli)).digest('hex');
  assert.equal((await run(['version'])).sha256, expected);
  assert.equal(calls.length, 0);
});
