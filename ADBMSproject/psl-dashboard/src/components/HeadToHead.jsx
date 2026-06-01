import { useEffect, useState } from 'react';
import { fetchHeadToHead, fetchTeams } from '../api';

export default function HeadToHead() {
  const [teams, setTeams] = useState([]);
  const [team1, setTeam1] = useState('');
  const [team2, setTeam2] = useState('');
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadTeams() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchTeams();
        setTeams(result);
        if (result.length >= 2) {
          setTeam1(result[0].team_id);
          setTeam2(result[1].team_id);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadTeams();
  }, []);

  useEffect(() => {
    async function loadData() {
      if (!team1 || !team2 || team1 === team2) return;
      try {
        setLoading(true);
        setError(null);
        const result = await fetchHeadToHead(team1, team2);
        setData(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [team1, team2]);

  if (loading && teams.length === 0) {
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

  const team1Name = teams.find((t) => t.team_id === team1)?.team_name || '';
  const team2Name = teams.find((t) => t.team_id === team2)?.team_name || '';

  return (
    <div>
      <h3 className="text-xl font-bold text-white mb-6">Head to Head Statistics</h3>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
        <div>
          <label className="text-gray-300 font-medium block mb-2">Select Team 1:</label>
          <select
            value={team1}
            onChange={(e) => setTeam1(parseInt(e.target.value))}
            className="w-full bg-[#1e293b] text-white px-4 py-2 rounded-lg border border-gray-600 focus:border-[#16a34a] focus:outline-none cursor-pointer"
          >
            {teams.map((team) => (
              <option key={team.team_id} value={team.team_id}>
                {team.team_name}
              </option>
            ))}
          </select>
        </div>
        <div>
          <label className="text-gray-300 font-medium block mb-2">Select Team 2:</label>
          <select
            value={team2}
            onChange={(e) => setTeam2(parseInt(e.target.value))}
            className="w-full bg-[#1e293b] text-white px-4 py-2 rounded-lg border border-gray-600 focus:border-[#16a34a] focus:outline-none cursor-pointer"
          >
            {teams.map((team) => (
              <option key={team.team_id} value={team.team_id}>
                {team.team_name}
              </option>
            ))}
          </select>
        </div>
      </div>

      {team1 === team2 && (
        <div className="flex items-center justify-center h-64 text-gray-400">
          Please select different teams
        </div>
      )}

      {data && team1 !== team2 && (
        <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
          <div className="bg-[#0f172a] p-6 rounded-lg text-center">
            <p className="text-gray-400 text-sm mb-2">Total Matches</p>
            <p className="text-3xl font-bold text-white">{data.total_matches}</p>
          </div>
          <div className="bg-[#0f172a] p-6 rounded-lg text-center">
            <p className="text-gray-400 text-sm mb-2">{team1Name} Wins</p>
            <p className="text-3xl font-bold text-[#16a34a]">{data.team1_wins}</p>
          </div>
          <div className="bg-[#0f172a] p-6 rounded-lg text-center">
            <p className="text-gray-400 text-sm mb-2">{team2Name} Wins</p>
            <p className="text-3xl font-bold text-[#16a34a]">{data.team2_wins}</p>
          </div>
          <div className="bg-[#0f172a] p-6 rounded-lg text-center">
            <p className="text-gray-400 text-sm mb-2">{team1Name} Avg Score</p>
            <p className="text-3xl font-bold text-[#eab308]">{data.team1_avg_score || 'N/A'}</p>
          </div>
          <div className="bg-[#0f172a] p-6 rounded-lg text-center">
            <p className="text-gray-400 text-sm mb-2">{team2Name} Avg Score</p>
            <p className="text-3xl font-bold text-[#eab308]">{data.team2_avg_score || 'N/A'}</p>
          </div>
        </div>
      )}
    </div>
  );
}
