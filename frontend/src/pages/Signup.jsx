import React, { useState } from 'react'
import { signup } from '../api/mockApi'

export default function Signup() {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  async function onSubmit(e) {
    e.preventDefault()
    try {
      const res = await signup({ name, email })
      alert('Signed up: ' + res.email)
      setName('')
      setEmail('')
      setPassword('')
    } catch (err) {
      alert('Signup failed')
    }
  }

  return (
    <div className="row justify-content-center">
      <div className="col-md-6">
        <h3>Sign Up</h3>
        <form className="card p-3" onSubmit={onSubmit}>
          <div className="mb-3">
            <label className="form-label">Name</label>
            <input className="form-control" value={name} onChange={e => setName(e.target.value)} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Email</label>
            <input type="email" className="form-control" value={email} onChange={e => setEmail(e.target.value)} required />
          </div>
          <div className="mb-3">
            <label className="form-label">Password</label>
            <input type="password" className="form-control" value={password} onChange={e => setPassword(e.target.value)} required />
          </div>
          <button className="btn btn-primary" type="submit">Submit</button>
        </form>
      </div>
    </div>
  )
}
