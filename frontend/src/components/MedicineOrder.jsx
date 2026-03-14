import React, { useState } from 'react'
import { createOrder } from '../services/api'

export default function MedicineOrder() {
  const [medicine, setMedicine] = useState('')
  const [subscription, setSubscription] = useState(false)
  const [userId, setUserId] = useState('user_123')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  async function onOrder(e) {
    e.preventDefault()
    setError(null)
    setResult(null)
    setLoading(true)
    try {
      const res = await createOrder(medicine, subscription, userId)
      setResult(res)
    } catch (err) {
      setError(err.message || 'Request failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card p-3">
      <h4>Order Medicine</h4>
      <form onSubmit={onOrder}>
        <div className="mb-2">
          <label className="form-label">Medicine name</label>
          <input className="form-control" value={medicine} onChange={e => setMedicine(e.target.value)} placeholder="e.g. Crocin" required />
        </div>

        <div className="mb-2">
          <label className="form-label">User ID</label>
          <input className="form-control" value={userId} onChange={e => setUserId(e.target.value)} />
        </div>

        <div className="form-check mb-2">
          <input id="sub" className="form-check-input" type="checkbox" checked={subscription} onChange={e => setSubscription(e.target.checked)} />
          <label className="form-check-label" htmlFor="sub">Create subscription (recurring)</label>
        </div>

        <div className="d-flex gap-2">
          <button className="btn btn-primary" type="submit" disabled={loading}>{loading ? 'Ordering...' : 'Order'}</button>
        </div>
      </form>

      <div className="mt-3">
        {error && <div className="alert alert-danger">Error: {error}</div>}
        {result && (
          <div>
            <div className="alert alert-success">Status: {result.status}</div>
            {result.payment_url && (
              <a className="btn btn-success me-2" href={result.payment_url} target="_blank" rel="noreferrer">Complete Payment</a>
            )}
            {result.mandate_url && (
              <a className="btn btn-warning" href={result.mandate_url} target="_blank" rel="noreferrer">Approve Subscription Mandate</a>
            )}
            {result.order_id && <div className="form-text mt-2">Order ID: {result.order_id}</div>}
          </div>
        )}
      </div>
    </div>
  )
}
