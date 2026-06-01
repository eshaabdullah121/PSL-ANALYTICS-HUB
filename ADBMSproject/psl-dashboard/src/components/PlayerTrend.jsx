import { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { fetchPlayerTrend, fetchPlayers } from '../api';

export default function PlayerTrend() {
  const [players, setPlayers] = useState([]);
  const [selectedPlayer, setSelectedPlayer] = useState('');
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadPlayers() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchPlayers();
        setPlayers(result);
        if (result.length > 0) {
          setSelectedPlayer(result[0].player_id);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadPlayers();
  }, []);

  useEffect(() => {
    async function loadTrend() {
      if (!selectedPlayer) return;
      try {
        setLoading(true);
        setError(null);
        const result = await fetchPlayerTrend(selectedPlayer);
        setData(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadTrend();
  }, [selectedPlayer]);

  if (loading && players.length === 0) {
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

  const selectedPlayerName = players.find((p) => p.player_id === selectedPlayer)?.name || '';

  const chartData = data.map((item) => ({
    date: new Date(item.match_date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }),
    runs: item.runs,
    opponent: item.opponent,
  }));

  return (
    <div>
      <h3 className="text-xl font-bold text-white mb-6">Player Performance Trend - Last 5 Matches</h3>
      
      <div className="mb-6">
        <label className="text-gray-300 font-medium mr-4">Select Player:</label>
        <select
          value={selectedPlayer}
          onChange={(e) => setSelectedPlayer(parseInt(e.target.value))}
          className="bg-[#1e293b] text-white px-4 py-2 rounded-lg border border-gray-600 focus:border-[#16a34a] focus:outline-none cursor-pointer"
        >
          {players.map((player) => (
            <option key={player.player_id} value={player.player_id}>
              {player.name}
            </option>
          ))}
        </select>
      </div>

      {data.length > 0 ? (
        <>
          <div className="h-80 mb-8">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="date" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" />
                <Tooltip
                  contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px' }}
                  itemStyle={{ color: '#fff' }}
                  formatter={(value, name) => [value, name === 'runs' ? 'Runs' : 'Opponent']}
                />
                <Line
                  type="monotone"
                  dataKey="runs"
                  stroke="#16a34a"
                  strokeWidth={3}
                  dot={{ fill: '#eab308', r: 6 }}
                  activeDot={{ r: 8 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-600">
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Date</th>
                  <th className="text-left py-3 px-4 text-gray-300 font-semibold">Opponent</th>
                  <th className="text-right py-3 px-4 text-gray-300 font-semibold">Runs</th>
                </tr>
              </thead>
              <tbody>
                {data.map((match, index) => (
                  <tr key={index} className="border-b border-gray-700 hover:bg-[#334155] transition-colors">
                    <td className="py-3 px-4 text-white">{new Date(match.match_date).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}</td>
                    <td className="py-3 px-4 text-gray-300">{match.opponent}</td>
                    <td className="py-3 px-4 text-right text-[#16a34a] font-bold">{match.runs}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      ) : (
        <div className="flex items-center justify-center h-64 text-gray-400">
          No match data available for {selectedPlayerName}
        </div>
      )}
    </div>
  );
}
