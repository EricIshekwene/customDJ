import { useEffect, useState } from 'react';
import { stageHandles } from '../three/shared';
import { useBuilder } from '../core/store';
import { useUi } from './uiState';

/** Downloads a PNG of the model as it looks right now. Returns false when the stage could not make one. */
function download(name: string): boolean {
  try {
    const url = stageHandles.snapshot?.();
    if (!url || !url.startsWith('data:image')) return false;
    const a = document.createElement('a');
    a.href = url;
    a.download = `${name.trim().replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase() || 'my-build'}.png`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    return true;
  } catch {
    return false;
  }
}

/** Saves a picture of the build and says how it went. */
export function savePicture(): void {
  const ok = download(useBuilder.getState().build.name);
  useUi.getState().showToast(ok ? 'Picture saved to your downloads' : 'Could not make the picture. Try again in a moment.');
}

/** True once the 3D view can make a picture. The stage sets its handle when it is up, so look again for a moment. */
export function useCanSavePicture(): boolean {
  const [can, setCan] = useState(() => typeof stageHandles.snapshot === 'function');
  useEffect(() => {
    if (can) return;
    const t = window.setInterval(() => { if (typeof stageHandles.snapshot === 'function') setCan(true); }, 500);
    return () => window.clearInterval(t);
  }, [can]);
  return can;
}
