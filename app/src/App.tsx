import { MotionConfig } from 'framer-motion';
import Panel from './ui/Panel';
import StageArea from './ui/StageArea';
import Toast from './ui/Toast';
import { BASE } from './ui/uiState';
import { useFollowSelection, useShortcuts } from './ui/useShortcuts';

export default function App() {
  useShortcuts();
  useFollowSelection();
  return (
    <MotionConfig reducedMotion="user" transition={BASE}>
      <div className="app">
        <StageArea />
        <Panel />
        <Toast />
      </div>
    </MotionConfig>
  );
}
