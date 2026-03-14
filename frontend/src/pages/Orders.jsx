import React, { useEffect, useState } from 'react'
import { fetchOrders } from '../api/mockApi'

export default function Orders() {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let mounted = true
    fetchOrders().then(data => { if (mounted) { setOrders(data); setLoading(false) } })
    return () => { mounted = false }
  }, [])

  return (
    <div>
      <h3>Orders</h3>
      {loading ? (
        <p>Loading…</p>
      ) : orders.length === 0 ? (
        <p>No orders yet.</p>
      ) : (
        <div className="list-group">
          {orders.map(o => (
            <div key={o.id} className="list-group-item d-flex justify-content-between align-items-center">
              <div>
                <strong>#{o.id}</strong> — {o.item}
              </div>
              <div className="badge bg-secondary">{o.status}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
