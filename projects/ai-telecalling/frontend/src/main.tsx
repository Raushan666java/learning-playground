import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

// Prevent theme flash: apply stored theme (default dark) before first paint
;(function applyTheme() {
  const stored = localStorage.getItem('telecalling-theme')
  const theme = stored === 'light' || stored === 'dark' ? stored : 'dark'
  document.documentElement.classList.toggle('dark', theme === 'dark')
})()

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
