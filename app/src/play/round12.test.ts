import { describe, expect, it } from 'vitest';
import * as T from './transport';

describe('round 12 R10-7: sync past the range', () => {
  it('widens the range to the next one that reaches the other deck, and says so', () => {
    const a = T.createDeck(1); const b = T.createDeck(2);
    T.setTempo(a, 0, -1); // deck 1 at 124 - 8% = 114.08 BPM; deck 2 (126) at -8% only reaches 115.92
    const res = T.sync(b, 0, a);
    expect(res.reached).toBe(true);
    expect(res.widened).toBe(0.1);
    expect(T.bpm(b)).toBeCloseTo(T.bpm(a), 6);
  });
  it('inside the range nothing widens', () => {
    const a = T.createDeck(1); const b = T.createDeck(2);
    expect(T.sync(b, 0, a)).toEqual({ widened: null, reached: true });
    expect(b.range).toBe(T.TEMPO_RANGE);
  });
});
