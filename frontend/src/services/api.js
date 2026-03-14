const API_BASE = (typeof import.meta !== 'undefined' && import.meta.env && import.meta.env.VITE_API_BASE) ||
  (typeof process !== 'undefined' && process.env && process.env.REACT_APP_API_BASE) ||
  'http://localhost:8000'

export async function createOrder(medicine_name, subscription, user_id) {
  const res = await fetch(`${API_BASE}/agent/order`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ medicine_name, subscription, user_id }),
  })

  if (!res.ok) {
    const txt = await res.text()
    throw new Error(txt || 'API request failed')
  }

  return res.json()
}

export default { createOrder }
