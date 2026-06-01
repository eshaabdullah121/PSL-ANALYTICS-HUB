import { useEffect, useState } from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts';
import { fetchTeamWinRate } from '../api';

const COLORS = ['#16a34a', '#eab308', '#3b82f6', '#ef4444', '#8b5cf6', '#f97316'];

export default function TeamWinRate({ season }) {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchTeamWinRate(season);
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

  const pieData = data.map((item) => ({
    name: item.team_name,
    value: item.win_pct,
  }));

  return (
    <div>
      <h3 className="text-xl font-bold text-white mb-6">Team Win Rates - Season {season}</h3>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="h-96">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={pieData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                outerRadius={120}
                fill="#8884d8"
                dataKey="value"
              >
                {pieData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip
                contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
                itemStyle={{ color: '#fff' }}
              />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-600">
                <th className="text-left py-3 px-4 text-gray-300 font-semibold">Team</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Batting First Wins</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Chasing Wins</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Total Wins</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Total Matches</th>
                <th className="text-right py-3 px-4 text-gray-300 font-semibold">Win %</th>
              </tr>
            </thead>
            <tbody>
              {data.map((team, index) => (
                <tr key={index} className="border-b border-gray-700 hover:bg-[#334155] transition-colors">
                  <td className="py-3 px-4 text-white font-medium">{team.team_name}</td>
                  <td className="py-3 px-4 text-right text-gray-300">{team.batting_first_wins}</td>
                  <td className="py-3 px-4 text-right text-gray-300">{team.chasing_wins}</td>
                  <td className="py-3 px-4 text-right text-[#16a34a] font-bold">{team.total_wins}</td>
                  <td className="py-3 px-4 text-right text-gray-300">{team.total_matches}</td>
                  <td className="py-3 px-4 text-right text-[#eab308] font-bold">{team.win_pct}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
