import { useEffect, useState } from 'react';
import { fetchVenueStats } from '../api';

export default function VenueStats() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);
        const result = await fetchVenueStats();
        setData(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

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
      <h3 className="text-xl font-bold text-white mb-6">Venue Statistics</h3>
      
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-600">
              <th className="text-left py-3 px-4 text-gray-300 font-semibold">Venue</th>
              <th className="text-left py-3 px-4 text-gray-300 font-semibold">City</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Matches Played</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Avg 1st Innings Score</th>
              <th className="text-right py-3 px-4 text-gray-300 font-semibold">Highest Score</th>
            </tr>
          </thead>
          <tbody>
            {data.map((venue, index) => (
              <tr key={index} className="border-b border-gray-700 hover:bg-[#334155] transition-colors">
                <td className="py-3 px-4 text-white font-medium">{venue.venue_name}</td>
                <td className="py-3 px-4 text-gray-300">{venue.city}</td>
                <td className="py-3 px-4 text-right text-[#16a34a] font-bold">{venue.matches_played}</td>
                <td className="py-3 px-4 text-right text-gray-300">{venue.avg_first_innings_score || 'N/A'}</td>
                <td className="py-3 px-4 text-right text-[#eab308] font-bold">{venue.highest_score || 'N/A'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
