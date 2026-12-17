import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import './ui/ui.css';
import App from './App';
import { loadCatalog } from './core/catalog';
import { registerFixture } from './core/dev/fixture';
import { allModuleDefs } from './core/registry';
import { useBuilder } from './core/store';

loadCatalog();
if (allModuleDefs().length === 0) registerFixture();

if (import.meta.env.DEV) {
  (window as unknown as { __builder: typeof useBuilder }).__builder = useBuilder;
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
