import { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { fetchTopBowlers } from '../api';

export default function TopBowlers({ season }) {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchTopBowlers(season);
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

  const chartData = data.map((item) => ({
    name: item.player_name.split(' ').pop(),
    wickets: item.wickets,
  }));

  return (
    <div>
      <h3 className="text-xl font-bold text-white mb-6">Top 5 Bowlers by Wickets - Season {season}</h3>
      
      <div className="h-80 mb-8">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="name" stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" />
            <Tooltip
              contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
              itemStyle={{ color: '#fff' }}
            />
            <Bar dataKey="wickets" fill="#16a34a" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-600">
              <th className="text-left py-3 px-4 text-gray-300 font-semibold">Player</th>
              <th className="text-left py-3 px-4 text-gray-300 font-semibold">Team</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Wickets</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Economy</th>
            </tr>
          </thead>
          <tbody>
            {data.map((player, index) => (
              <tr key={index} className="border-b border-gray-700 hover:bg-[#334155] transition-colors">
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
  );
}
