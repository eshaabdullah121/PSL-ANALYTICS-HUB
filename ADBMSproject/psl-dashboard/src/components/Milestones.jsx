import { useEffect, useState } from 'react';
import { fetchMilestones } from '../api';

export default function Milestones({ season }) {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchMilestones(season);
        setData(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [season]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#16a34a]"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-red-500 text-lg">{error}</div>
      </div>
    );
  }

  return (
    <div>
      <h3 className="text-xl font-bold text-white mb-6">Milestones - Season {season}</h3>
      
      {data.length === 0 ? (
        <div className="flex items-center justify-center h-64 text-gray-400">
          No milestones recorded for this season
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-600">
                <th className="text-left py-3 px-4 text-gray-300 font-semibold">Player</th>
                <th className="text-left py-3 px-4 text-gray-300 font-semibold">Milestone</th>
                <th className="text-left py-3 px-4 text-gray-300 font-semibold">Achieved On</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Match ID</th>
              </tr>
            </thead>
            <tbody>
              {data.map((milestone, index) => (
                <tr 
                  key={index} 
                  className={`border-b border-gray-700 hover:bg-[#334155] transition-colors ${
                    milestone.milestone_type === 'CENTURY' ? 'bg-[#eab308]/20' : 
                    milestone.milestone_type === 'FIFTY' ? 'bg-[#16a34a]/20' : ''
                  }`}
                >
                  <td className="py-3 px-4 text-white font-medium">{milestone.player_name}</td>
                  <td className="py-3 px-4">
                    <span className={`px-3 py-1 rounded-full text-sm font-bold ${
                      milestone.milestone_type === 'CENTURY' 
                        ? 'bg-[#eab308] text-black' 
                        : 'bg-[#16a34a] text-white'
                    }`}>
                      {milestone.milestone_type}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-gray-300">
                    {new Date(milestone.achieved_on).toLocaleDateString('en-US', { 
                      month: 'short', 
                      day: 'numeric', 
                      year: 'numeric' 
                    })}
                  </td>
                  <td className="py-3 px-4 text-right text-gray-300">{milestone.match_id}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
