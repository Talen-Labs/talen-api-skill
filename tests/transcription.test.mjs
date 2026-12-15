import test from 'node:test';
import assert from 'node:assert/strict';
import { estimate } from '../scripts/estimate-transcript.mjs';

const demo = { seconds: '1800', setup: '10.95', perSecond: '0.12', extra: '0' };

test('one setup per video, no five-minute cap, round once at the end', () => {
  for (const [seconds, points] of [[60, 19], [300, 47], [301, 48], [1800, 227], [3600, 443], [43200, 5195]]) {
    assert.equal(estimate({ ...demo, seconds }).estimatedPoints, points);
  }
  assert.equal(estimate({ ...demo, extra: '0.05' }).estimatedPoints, 227);
  assert.equal(estimate({ ...demo, extra: '0.050001' }).estimatedPoints, 228);
});

test('exactly zero is one point, unknown rates and invalid durations fail closed', () => {
  assert.equal(estimate({ ...demo, setup: '0', perSecond: '0' }).estimatedPoints, 1);
  for (const field of Object.keys(demo)) {
    for (const value of [undefined, null, '', '-1', 'NaN', '0.0000001']) {
      assert.throws(() => estimate({ ...demo, [field]: value }));
    }
  }
  assert.throws(() => estimate({ ...demo, seconds: 0 }));
  assert.throws(() => estimate({ ...demo, seconds: '1.5' }));
});

test('only reports a shortfall, never claims to have reserved a balance', () => {
  assert.deepEqual(estimate({ ...demo, available: '200' }), {
    estimateOnly: true, seconds: 1800, estimatedPoints: 227, availablePoints: 200, shortfallPoints: 27
  });
  assert.equal(estimate({ ...demo, available: '227' }).shortfallPoints, 0);
  assert.equal(estimate(demo).availablePoints, undefined);
});
