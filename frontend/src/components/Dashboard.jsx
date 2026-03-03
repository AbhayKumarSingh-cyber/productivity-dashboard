import { useState } from 'react'
import SummaryCards from './SummaryCards'
import WorkerTable from './WorkerTable'
import StationTable from './StationTable'

function Dashboard({ data, onRefresh }) {
  const [activeTab, setActiveTab] = useState('workers')

  if (!data) {
    return (
      <div className="text-center py-12 text-gray-500">
        No data available
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Summary Cards */}
      <SummaryCards factory={data.factory} />

      {/* Tabs */}
      <div className="border-b border-gray-200">
        <nav className="-mb-px flex space-x-8">
          <button
            onClick={() => setActiveTab('workers')}
            className={`py-4 px-1 border-b-2 font-medium text-sm ${
              activeTab === 'workers'
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
          >
            Workers ({data.workers.length})
          </button>
          <button
            onClick={() => setActiveTab('workstations')}
            className={`py-4 px-1 border-b-2 font-medium text-sm ${
              activeTab === 'workstations'
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
          >
            Workstations ({data.workstations.length})
          </button>
        </nav>
      </div>

      {/* Tables */}
      <div className="bg-white shadow rounded-lg">
        {activeTab === 'workers' && (
          <WorkerTable workers={data.workers} />
        )}
        {activeTab === 'workstations' && (
          <StationTable workstations={data.workstations} />
        )}
      </div>

      {/* Refresh Button */}
      <div className="flex justify-end">
        <button
          onClick={onRefresh}
          className="inline-flex items-center px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
        >
          <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v7h7" />
          </svg>
          Refresh
        </button>
      </div>
    </div>
  )
}

export default Dashboard