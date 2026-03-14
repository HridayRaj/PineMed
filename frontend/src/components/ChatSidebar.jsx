import React, { useState } from 'react'

const mockHistory = [
  { id: 1, title: 'Atorvastatin order', preview: 'Atorvastatin 10mg — delivered', updated: 'Mar 10' },
  { id: 2, title: 'Uploaded prescription', preview: 'Prescription uploaded (2026-03-10.pdf)', updated: 'Mar 5' },
  { id: 3, title: 'Metformin refills', preview: 'Refill request for Metformin 500mg', updated: 'Feb 28' }
]

export default function ChatSidebar() {
  const [selected, setSelected] = useState(mockHistory[0]?.id || null)

  return (
    <div className="card h-100 chat-sidebar">
      <div className="card-body d-flex flex-column text-white p-2">
        <h6 className="card-title ms-2">Conversations</h6>

        <div className="flex-grow-1 overflow-auto mb-3 chat-list">
          {mockHistory.map(conv => (
            <div
              key={conv.id}
              role="button"
              onClick={() => setSelected(conv.id)}
              className={"chat-list-item d-flex align-items-start p-2 mb-2 " + (selected === conv.id ? 'selected' : '')}
            >
              <div className="avatar me-2">C</div>
              <div className="flex-grow-1">
                <div className="d-flex justify-content-between align-items-start">
                  <div className="fw-semibold">{conv.title}</div>
                  <small className="text-muted chat-ts">{conv.updated}</small>
                </div>
                <div className="text-truncate text-muted small">{conv.preview}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Sidebar is conversation list only (compose moved to main panel) */}
      </div>
    </div>
  )
}
