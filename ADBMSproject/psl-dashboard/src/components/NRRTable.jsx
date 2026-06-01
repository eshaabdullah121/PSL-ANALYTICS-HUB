import { useEffect, useState } from 'react';
import { fetchNRR } from '../api';

export default function NRRTable({ season }) {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchNRR(season);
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
      <h3 className="text-xl font-bold text-white mb-6">Net Run Rate (NRR) - Season {season}</h3>
      
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-600">
              <th className="text-left py-3 px-4 text-gray-300 font-semibold">Team</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Runs Scored</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Overs Batted</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Runs Conceded</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Overs Bowled</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">NRR</th>
            </tr>
          </thead>
          <tbody>
            {data.map((team, index) => (
              <tr key={index} className="border-b border-gray-700 hover:bg-[#334155] transition-colors">
                <td className="py-3 px-4 text-white font-medium">{team.team_name}</td>
                <td className="py-3 px-4 text-right text-gray-300">{team.runs_scored}</td>
                <td className="py-3 px-4 text-right text-gray-300">{team.overs_batted}</td>
                <td className="py-3 px-4 text-right text-gray-300">{team.runs_conceded}</td>
                <td className="py-3 px-4 text-right text-gray-300">{team.overs_bowled}</td>
                <td className={`py-3 px-4 text-right font-bold ${
                  team.nrr > 0 ? 'text-[#16a34a]' : team.nrr < 0 ? 'text-red-500' : 'text-gray-300'
                }`}>
                  {team.nrr !== null ? team.nrr.toFixed(3) : 'N/A'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      
      <div className="mt-4 text-sm text-gray-400">
        <p>NRR = (Runs Scored / Overs Batted) - (Runs Conceded / Overs Bowled)</p>
      </div>
    </div>
  );
}
