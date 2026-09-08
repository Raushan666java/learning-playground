import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

// Prevent theme flash: apply stored theme (default dark) before first paint
;(function applyTheme() {
  let theme = 'dark'
  try {
    const stored = localStorage.getItem('telecalling-theme')
    if (stored === 'light' || stored === 'dark') theme = stored
  } catch {
    /* ignore */
  }
  document.documentElement.classList.toggle('dark', theme === 'dark')
  document.documentElement.setAttribute('data-theme', theme)
})()

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
