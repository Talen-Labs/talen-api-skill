import assert from 'node:assert/strict';
import { execFile } from 'node:child_process';
import { createServer } from 'node:http';
import { once } from 'node:events';
import { fileURLToPath } from 'node:url';
import { promisify } from 'node:util';
import test from 'node:test';

const execFileAsync = promisify(execFile);
const cli = fileURLToPath(new URL('../scripts/cli.mjs', import.meta.url));

test('a newly listed provider can be discovered and inspected without a client update', async () => {
  const received = [];
  const tool = { slug: 'tide-height', name: '潮位', platform: 'Tides', category: '观测', status: 'ready' };
  const server = createServer(async (request, response) => {
    response.setHeader('content-type', 'application/json');
    if (request.method === 'GET' && request.url === '/v1/tools') {
      response.end(JSON.stringify({ tools: [tool], linkActions: [] }));
      return;
    }
    if (request.method === 'POST' && request.url === '/v1/tools/inspect') {
      const chunks = [];
      for await (const chunk of request) chunks.push(chunk);
      received.push(JSON.parse(Buffer.concat(chunks).toString()));
      response.end(JSON.stringify({ ...tool, validation: { valid: true } }));
      return;
    }
    response.writeHead(404).end('{}');
  });
  server.listen(0, '127.0.0.1');
  try {
    await once(server, 'listening');
    const base = 'http://127.0.0.1:' + server.address().port;
    const options = { env: { ...process.env, TALEN_BASE_URL: base, TALEN_API_KEY: '' } };
    const catalog = await execFileAsync(process.execPath, [cli, 'catalog'], options);
    assert.deepEqual(JSON.parse(catalog.stdout).tools, [tool]);
    const inspect = await execFileAsync(process.execPath, [
      cli, 'inspect', '-p', 'tides', '-e', '/height', '--inputs', '{"station":"123"}'
    ], options);
    assert.equal(JSON.parse(inspect.stdout).validation.valid, true);
    assert.deepEqual(received, [
      { provider: 'tides', endpoint: '/height', validate: true, input: { station: '123' } }
    ]);
  } finally {
    await new Promise(resolve => server.close(resolve));
  }
});
