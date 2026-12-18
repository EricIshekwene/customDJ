/** Dev harness: mounts only <Stage/> full-window with the fixture build and a few debug buttons. */
import { _roots } from '@react-three/fiber';
import { createRoot } from 'react-dom/client';
import { loadCatalog } from '../core/catalog';
import { emptyBuild } from '../core/defaults';
import { fixtureModules, registerFixture } from '../core/dev/fixture';
import { useBuilder } from '../core/store';
import type { ViewMode } from '../core/store';
import Stage, { stageHandles } from './Stage';

try { loadCatalog(); } catch { /* the harness still works with the fixture alone */ }
registerFixture();
const build = emptyBuild('controller');
build.modules = fixtureModules();
build.chassis.width = 700;
build.chassis.depth = 380;
build.engravings = [{ id: 'e1', text: 'NIGHT SHIFT', x: 350, y: 371, size: 4, rot: 0, font: 'sans', style: 'engraved', color: '#e9e9ee', letterSpacing: 0.3 }];
useBuilder.getState().loadBuild(build);
(window as unknown as { __builder: typeof useBuilder }).__builder = useBuilder;
(window as unknown as { __stage: typeof stageHandles }).__stage = stageHandles;
// round 11: the R3F roots, so tools (tools/compare) can reach the scene
(window as unknown as { __r3fRoots: typeof _roots }).__r3fRoots = _roots;

const btn: React.CSSProperties = { font: '600 12px -apple-system, "Helvetica Neue", Arial, sans-serif', padding: '6px 10px', borderRadius: 8, border: '1px solid rgba(128,128,128,0.4)', background: 'rgba(255,255,255,0.85)', cursor: 'pointer' };

function Harness() {
  const s = useBuilder();
  const views: ViewMode[] = ['orbit', 'top', 'front', 'back'];
  return (
    <>
      {/* same wrapper class as the app, so the pointer helpers in drop.ts find the canvas */}
      <div className="stage-canvas" style={{ position: 'fixed', inset: 0 }}><Stage /></div>
      <div id="dev-bar" style={{ position: 'fixed', left: 12, top: 12, display: 'flex', gap: 6, zIndex: 50 }}>
        <button style={btn} onClick={() => s.select(s.build.modules[1]?.id ?? null)}>Select</button>
        <button style={btn} onClick={() => s.build.modules[0] && s.focusModule(s.build.modules[0].id)}>Focus</button>
        <button style={btn} onClick={() => s.setStage(s.stage === 'club' ? 'studio' : 'club')}>Stage: {s.stage}</button>
        {views.map((v) => <button key={v} style={btn} onClick={() => s.setView(v)}>{v}</button>)}
        <button style={btn} onClick={() => s.frame()}>Frame</button>
        <button style={btn} onClick={() => s.undo()}>Undo</button>
      </div>
    </>
  );
}

createRoot(document.getElementById('root')!).render(<Harness />);
