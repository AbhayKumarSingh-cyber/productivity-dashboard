
import React from 'react'

function SummaryCards({ factory }) {
  if (!factory) return null

  return (
    <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Total Workers</p>
        <p className="text-xl font-bold">{factory.total_workers}</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Active Workers</p>
        <p className="text-xl font-bold">{factory.active_workers}</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Total Workstations</p>
        <p className="text-xl font-bold">{factory.total_workstations}</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Active Workstations</p>
        <p className="text-xl font-bold">{factory.active_workstations}</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Production Count</p>
        <p className="text-xl font-bold">{factory.total_production_count}</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Avg Utilization</p>
        <p className="text-xl font-bold">{factory.average_utilization_percentage}%</p>
      </div>
      <div className="bg-white shadow rounded-lg p-4">
        <p className="text-sm text-gray-500">Avg Rate (units/hr)</p>
        <p className="text-xl font-bold">{factory.average_production_rate}</p>
      </div>
    </div>
  )
}

export default SummaryCards
