const delay = (ms = 300) => new Promise(r => setTimeout(r, ms))

let subscriptions = [
  { id: 1, name: 'Monthly Atorvastatin', nextDate: '2026-04-01' }
]

let orders = [
  { id: 101, item: 'Atorvastatin 10mg', status: 'Delivered' },
  { id: 102, item: 'Metformin 500mg', status: 'Processing' }
]

export async function fetchSubscriptions() {
  await delay()
  return subscriptions.slice()
}

export async function fetchOrders() {
  await delay()
  return orders.slice()
}

export async function submitRequest(payload) {
  await delay(400)
  const order = {
    id: Math.floor(Date.now() % 1000000),
    item: payload.query || 'Uploaded prescription',
    status: 'Processing'
  }
  orders = [order, ...orders]
  if (payload.recurring) {
    subscriptions = [
      ...subscriptions,
      { id: Math.floor(Date.now() % 1000000) + 1, name: `Recurring ${payload.query || 'Medicine'}`, nextDate: payload.date || '' }
    ]
  }
  return order
}

export async function signup(user) {
  await delay(250)
  return { id: Math.floor(Date.now() % 1000000), name: user.name, email: user.email }
}
