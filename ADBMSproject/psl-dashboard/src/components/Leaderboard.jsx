import { useEffect, useState } from 'react';
import { fetchLeaderboard } from '../api';

export default function Leaderboard({ season }) {
  const [data, setData] = useState({ batters: [], bowlers: [] });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchLeaderboard(season);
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
      <h3 className="text-xl font-bold text-white mb-6">Leaderboard - Season {season}</h3>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div>
          <h4 className="text-lg font-bold text-[#eab308] mb-4">🏆 Batting Leaderboard</h4>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-600">
                  <th className="text-center py-3 px-4 text-gray-300 font-semibold">Rank</th>
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Player</th>
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Team</th>
                  <th className="text-right py-3 px-4 text-gray-300 font-semibold">Runs</th>
                  <th className="text-right py-3 px-4 text-gray-300 font-semibold">SR</th>
                </tr>
              </thead>
              <tbody>
                {data.batters.map((player, index) => (
                  <tr 
                    key={index} 
                    className={`border-b border-gray-700 hover:bg-[#334155] transition-colors ${
                      index === 0 ? 'bg-[#eab308]/10' : ''
                    }`}
                  >
                    <td className="py-3 px-4 text-center text-white font-bold">
                      {index === 0 && <span className="text-[#eab308]">🏆</span>}
                      {index > 0 && index + 1}
                    </td>
                    <td className="py-3 px-4 text-white font-medium">{player.player_name}</td>
                    <td className="py-3 px-4 text-gray-300">{player.team_name}</td>
                    <td className="py-3 px-4 text-right text-[#16a34a] font-bold">{player.total_runs}</td>
                    <td className="py-3 px-4 text-right text-gray-300">{player.strike_rate}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h4 className="text-lg font-bold text-[#eab308] mb-4">🏆 Bowling Leaderboard</h4>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-600">
                  <th className="text-center py-3 px-4 text-gray-300 font-semibold">Rank</th>
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Player</th>
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Team</th>
                  <th className="text-right py-3 px-4 text-gray-300 font-semibold">Wickets</th>
                  <th className="text-right py-3 px-4 text-gray-300 font-semibold">Economy</th>
                </tr>
              </thead>
              <tbody>
                {data.bowlers.map((player, index) => (
                  <tr 
                    key={index} 
                    className={`border-b border-gray-700 hover:bg-[#334155] transition-colors ${
                      index === 0 ? 'bg-[#eab308]/10' : ''
                    }`}
                  >
                    <td className="py-3 px-4 text-center text-white font-bold">
                      {index === 0 && <span className="text-[#eab308]">🏆</span>}
                      {index > 0 && index + 1}
                    </td>
                    <td className="py-3 px-4 text-white font-medium">{player.player_name}</td>
                    <td className="py-3 px-4 text-gray-300">{player.team_name}</td>
                    <td className="py-3 px-4 text-right text-[#16a34a] font-bold">{player.wickets}</td>
                    <td className="py-3 px-4 text-right text-gray-300">{player.economy_rate}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
