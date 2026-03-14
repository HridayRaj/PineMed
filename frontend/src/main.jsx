import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App'
import './styles.css'

// Basic error overlay to make runtime errors visible in the browser
function showErrorOverlay(msg) {
  try {
    const existing = document.getElementById('error-overlay')
    if (existing) existing.remove()
    const el = document.createElement('div')
    el.id = 'error-overlay'
    el.style.position = 'fixed'
    el.style.left = '12px'
    el.style.right = '12px'
    el.style.top = '12px'
    el.style.padding = '12px'
    el.style.background = 'rgba(220,53,69,0.95)'
    el.style.color = 'white'
    el.style.zIndex = 99999
    el.style.borderRadius = '6px'
    el.style.fontFamily = 'monospace'
    el.style.whiteSpace = 'pre-wrap'
    el.textContent = msg
    document.body.appendChild(el)
  } catch (e) {
    console.error('failed to show overlay', e)
  }
}

window.addEventListener('error', (ev) => {
  console.error(ev.error || ev.message)
  showErrorOverlay('Error: ' + (ev.error?.message || ev.message || String(ev)))
})
window.addEventListener('unhandledrejection', (ev) => {
  console.error('unhandledrejection', ev.reason)
  showErrorOverlay('Unhandled promise rejection: ' + (ev.reason?.message || String(ev.reason)))
})

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </React.StrictMode>
)
