import React from 'react'
import ChatSidebar from '../components/ChatSidebar'
import MedicineOrder from '../components/MedicineOrder'

export default function Home() {
  return (
    <div className="row">
      <div className="col-md-4 mb-3">
        <ChatSidebar />
      </div>
      <div className="col-md-8 main-with-sidebar">
        <MedicineOrder />
      </div>
    </div>
  )
}
