import React, { useEffect, useState } from 'react'
import { fetchSubscriptions } from '../api/mockApi'

export default function Subscriptions() {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let mounted = true
    fetchSubscriptions().then(data => { if (mounted) { setItems(data); setLoading(false) } })
    return () => { mounted = false }
  }, [])

  return (
    <div>
      <h3>Subscriptions</h3>
      {loading ? (
        <p>Loading…</p>
      ) : items.length === 0 ? (
        <p>No active subscriptions.</p>
      ) : (
        <div className="row">
          {items.map(s => (
            <div key={s.id} className="col-md-6">
              <div className="card mb-3 p-3">
                <h5>{s.name}</h5>
                <p className="mb-0">Next delivery: {s.nextDate}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
