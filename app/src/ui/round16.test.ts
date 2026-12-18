import { describe, expect, it } from 'vitest';
import { resolveBuild } from '../core/resolve';
import { buildFromTemplate } from '../core/templates';
import { chaptersOf, resumeAfterAllParts } from './guide/useChapters';
import { flowFor } from './guide/flows';
import { shortCost, splitLabel } from './guide/Choices';

describe('UI16 round 16', () => {
  it('SF-3: Next from All parts goes to the first chapter not worked through, never past it to Connect', () => {
    const b = buildFromTemplate('controller');
    const r = resolveBuild(b);
    const flow = flowFor('controller');
    const ids = chaptersOf(flow, r, {}).map((c) => c.def.id);
    // Body to Pads done with Next: carries on with the chapter after Pads
    const worked: Record<string, true> = {};
    for (const id of ids.slice(0, ids.indexOf('pads') + 1)) worked[`${b.id}:${id}`] = true;
    const list = chaptersOf(flow, r, worked);
    expect(resumeAfterAllParts(list, b.id, worked)).toBe(ids[ids.indexOf('pads') + 1]);
    // every part chapter done: Finish, then Engraving
    for (const id of ids.filter((x) => x !== 'finish' && x !== 'engraving')) worked[`${b.id}:${id}`] = true;
    expect(resumeAfterAllParts(chaptersOf(flow, r, worked), b.id, worked)).toBe('finish');
    worked[`${b.id}:finish`] = true;
    expect(resumeAfterAllParts(chaptersOf(flow, r, worked), b.id, worked)).toBe('engraving');
    // everything done: only now does Next leave the step
    worked[`${b.id}:engraving`] = true;
    expect(resumeAfterAllParts(chaptersOf(flow, r, worked), b.id, worked)).toBeNull();
  });

  it('D-7: tile labels split their size off, and the cost line is one short line', () => {
    expect(splitLabel('5 inch (127 mm)')).toEqual({ main: '5 inch', sub: '127 mm' });
    expect(splitLabel('Compact 100 mm')).toEqual({ main: 'Compact 100 mm', sub: '' });
    expect(shortCost('+$590 est. · body 188 mm wider and 102 mm deeper')).toBe('+$590 est. · body grows');
    expect(shortCost('Body grows 48 mm wider · +$90 est.')).toBe('Body grows · +$90 est.');
    expect(shortCost('−$120 est. · moves parts')).toBe('−$120 est. · moves parts');
  });
});
