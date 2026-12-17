import { MotionConfig } from 'framer-motion';
import { useBuilder } from './core/store';
import Panel from './ui/Panel';
import StageArea from './ui/StageArea';
import Toast from './ui/Toast';
import { BASE } from './ui/uiState';
import Welcome from './ui/Welcome';
import { useFollowSelection, useShortcuts } from './ui/useShortcuts';

export default function App() {
  useShortcuts();
  useFollowSelection();
  // the studio backdrop belongs to the whole window (27-float.css); club lighting turns all of it dark
  const club = useBuilder((s) => s.stage === 'club');
  return (
    <MotionConfig reducedMotion="user" transition={BASE}>
      <div className="app" data-club={club}>
        <StageArea />
        <Welcome />
        <Panel />
        <Toast />
      </div>
    </MotionConfig>
  );
}
