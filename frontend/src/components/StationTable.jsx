import React from 'react'

function StationTable({ workstations }) {
  if (!workstations || workstations.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">No workstations found</p>
      </div>
    )
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              ID
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Name
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Units Produced
            </th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {workstations.map((s) => (
            <tr key={s.station_id} className="hover:bg-gray-50">
              <td className="px-6 py-4 whitespace-nowrap text-sm">{s.station_id}</td>
              <td className="px-6 py-4 whitespace-nowrap text-sm">{s.name}</td>
              <td className="px-6 py-4 whitespace-nowrap text-sm">{s.total_units_produced}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <div className="mt-4 text-sm text-gray-500">
        Showing {workstations.length} workstations
      </div>
    </div>
  )
}

export default StationTable
