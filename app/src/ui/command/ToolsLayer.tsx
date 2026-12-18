import { useEffect } from 'react';
import { createPortal } from 'react-dom';
import { useUi } from '../uiState';
import { useTools } from './state';
import ContextMenu from '../menu/ContextMenu';
import Palette from './Palette';

/** The search palette and the right-click menu, drawn over everything. Mounted once (from Toast.tsx). */
export default function ToolsLayer() {
  // a spot picked with "Add a part here" is forgotten when the catalog closes without using it
  useEffect(() => useUi.subscribe((s, prev) => { if (prev.catalogOpen && !s.catalogOpen && useTools.getState().spot) useTools.getState().setSpot(null); }), []);
  if (typeof document === 'undefined') return null;
  return createPortal(<><Palette /><ContextMenu /></>, document.body);
}
