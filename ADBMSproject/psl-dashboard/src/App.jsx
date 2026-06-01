import { useState } from 'react';
import TopScorers from './components/TopScorers';
import TopBowlers from './components/TopBowlers';
import TeamWinRate from './components/TeamWinRate';
import PlayerTrend from './components/PlayerTrend';
import VenueStats from './components/VenueStats';
import HeadToHead from './components/HeadToHead';
import Boundaries from './components/Boundaries';
import Leaderboard from './components/Leaderboard';
import NRRTable from './components/NRRTable';
import Milestones from './components/Milestones';

const tabs = [
  { id: 'top-scorers', name: 'Top Scorers' },
  { id: 'top-bowlers', name: 'Top Bowlers' },
  { id: 'win-rates', name: 'Win Rates' },
  { id: 'player-trend', name: 'Player Trend' },
  { id: 'venue-stats', name: 'Venue Stats' },
  { id: 'head-to-head', name: 'Head to Head' },
  { id: 'boundaries', name: 'Boundaries' },
  { id: 'leaderboard', name: 'Leaderboard' },
  { id: 'nrr', name: 'NRR Table' },
  { id: 'milestones', name: 'Milestones' },
];

function App() {
  const [activeTab, setActiveTab] = useState('top-scorers');
  const [season, setSeason] = useState(2024);

  const renderComponent = () => {
    switch (activeTab) {
      case 'top-scorers':
        return <TopScorers season={season} />;
      case 'top-bowlers':
        return <TopBowlers season={season} />;
      case 'win-rates':
        return <TeamWinRate season={season} />;
      case 'player-trend':
        return <PlayerTrend />;
      case 'venue-stats':
        return <VenueStats />;
      case 'head-to-head':
        return <HeadToHead />;
      case 'boundaries':
        return <Boundaries season={season} />;
      case 'leaderboard':
        return <Leaderboard season={season} />;
      case 'nrr':
        return <NRRTable season={season} />;
      case 'milestones':
        return <Milestones season={season} />;
      default:
        return <TopScorers season={season} />;
    }
  };

  return (
    <div className="min-h-screen bg-[#0f172a]">
      <div className="flex">
        {/* Sidebar */}
        <aside className="w-64 bg-[#1e293b] min-h-screen p-6 fixed left-0 top-0">
          <div className="mb-8">
            <h1 className="text-2xl font-bold text-white mb-2">PSL Analytics</h1>
            <p className="text-[#eab308] text-sm">Pakistan Super League</p>
          </div>
          <nav className="space-y-2">
            {tabs.map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`w-full text-left px-4 py-3 rounded-lg transition-colors ${
                  activeTab === tab.id
                    ? 'bg-[#16a34a] text-white'
                    : 'text-gray-300 hover:bg-[#334155] hover:text-white'
                }`}
              >
                {tab.name}
              </button>
            ))}
          </nav>
        </aside>

        {/* Main Content */}
        <main className="ml-64 flex-1 p-8">
          {/* Top Bar with Season Selector */}
          <div className="flex justify-between items-center mb-8">
            <h2 className="text-3xl font-bold text-white">
              {tabs.find((t) => t.id === activeTab)?.name}
            </h2>
            <div className="flex items-center gap-4">
              <label className="text-gray-300 font-medium">Season:</label>
              <select
                value={season}
                onChange={(e) => setSeason(parseInt(e.target.value))}
                className="bg-[#1e293b] text-white px-4 py-2 rounded-lg border border-gray-600 focus:border-[#16a34a] focus:outline-none cursor-pointer"
              >
                <option value={2022}>2022</option>
                <option value={2023}>2023</option>
                <option value={2024}>2024</option>
              </select>
            </div>
          </div>

          {/* Component Content */}
          <div className="bg-[#1e293b] rounded-xl p-6 min-h-[600px]">
            {renderComponent()}
          </div>
        </main>
      </div>
    </div>
  );
}

export default App;
