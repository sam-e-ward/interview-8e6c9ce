import React from 'react'
import ReactDOM from 'react-dom/client'
import { SpinGame } from './SpinGame.tsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <SpinGame />
  </React.StrictMode>,
)
