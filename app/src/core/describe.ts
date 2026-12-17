import type { ResolvedBuild } from './types';

export type BuildKind = 'controller' | 'player' | 'mixer' | 'all-in-one' | 'multi-player';

/**
 * What the build has actually become, whatever base it started from.
 * A mixer that carries full decks is an all-in-one; a player with a mixer section too.
 * UI uses this for titles ("ALL-IN-ONE · ...") so the name follows the parts, not the starting point.
 */
export function describeBuild(r: ResolvedBuild): { kind: BuildKind; label: string; summary: string } {
  const decks = r.decks.length;
  const channels = r.channels.length;
  const base = r.build.base;
  let kind: BuildKind = base;
  if (decks > 0 && channels > 0 && base !== 'controller') kind = 'all-in-one';
  else if (base === 'player' && decks > 1) kind = 'multi-player';
  const label = { controller: 'Controller', player: 'Player', mixer: 'Mixer', 'all-in-one': 'All-in-one', 'multi-player': 'Multi-deck player' }[kind];
  const parts: string[] = [];
  if (decks) parts.push(`${decks} ${decks === 1 ? 'deck' : 'decks'}`);
  if (channels) parts.push(`${channels} ${channels === 1 ? 'channel' : 'channels'}`);
  return { kind, label, summary: parts.join(', ') };
}
