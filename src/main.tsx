import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import App, { PageKind } from './App';

const rootEl = document.getElementById('root')!;
const page = (rootEl.dataset.page as PageKind) || 'home';

createRoot(rootEl).render(
  <StrictMode>
    <App page={page} />
  </StrictMode>
);
