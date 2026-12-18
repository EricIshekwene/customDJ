import { IconSearch } from '../icons';
import { searchKeys, useTools } from './state';

/**
 * The visible door to search. `variant="tool"` is the round toolbar button, `variant="field"` a wide pill that looks
 * like a search field ("Search to edit ⌘K") for a panel header.
 */
export function SearchButton({ variant = 'field' }: { variant?: 'tool' | 'field' }) {
  const open = useTools((s) => s.paletteOpen);
  const keys = searchKeys();
  if (variant === 'tool') {
    return (
      <button type="button" className="tool search-tool" aria-label="Search to edit" aria-haspopup="dialog" aria-expanded={open} title={`Search to edit (${keys} or /)`} data-search-button onClick={() => useTools.getState().openPalette()}>
        <IconSearch size={18} /><kbd className="kbd search-tool-keys" aria-hidden="true">{keys}</kbd>
      </button>
    );
  }
  return (
    <button type="button" className="search-button" aria-label="Search to edit" aria-haspopup="dialog" aria-expanded={open} title={`Search to edit (${keys} or /)`} data-search-button onClick={() => useTools.getState().openPalette()}>
      <IconSearch size={16} /><span className="search-button-text">Search to edit</span><kbd className="kbd" aria-hidden="true">{keys}</kbd>
    </button>
  );
}
