const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

export async function fetchTopScorers(season) {
  const response = await fetch(`${API_URL}/api/top-scorers?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch top scorers');
  return response.json();
}

export async function fetchTopBowlers(season) {
  const response = await fetch(`${API_URL}/api/top-bowlers?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch top bowlers');
  return response.json();
}

export async function fetchTeamWinRate(season) {
  const response = await fetch(`${API_URL}/api/team-winrate?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch team win rate');
  return response.json();
}

export async function fetchPlayerTrend(playerId) {
  const response = await fetch(`${API_URL}/api/player-trend?player_id=${playerId}`);
  if (!response.ok) throw new Error('Failed to fetch player trend');
  return response.json();
}

export async function fetchVenueStats() {
  const response = await fetch(`${API_URL}/api/venue-stats`);
  if (!response.ok) throw new Error('Failed to fetch venue stats');
  return response.json();
}

export async function fetchHeadToHead(team1, team2) {
  const response = await fetch(`${API_URL}/api/head-to-head?team1=${team1}&team2=${team2}`);
  if (!response.ok) throw new Error('Failed to fetch head-to-head stats');
  return response.json();
}

export async function fetchBoundaries(season) {
  const response = await fetch(`${API_URL}/api/boundaries?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch boundaries');
  return response.json();
}

export async function fetchLeaderboard(season) {
  const response = await fetch(`${API_URL}/api/leaderboard?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch leaderboard');
  return response.json();
}

export async function fetchNRR(season) {
  const response = await fetch(`${API_URL}/api/nrr?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch NRR');
  return response.json();
}

export async function fetchMilestones(season) {
  const response = await fetch(`${API_URL}/api/milestones?season=${season}`);
  if (!response.ok) throw new Error('Failed to fetch milestones');
  return response.json();
}

export async function fetchSeasons() {
  const response = await fetch(`${API_URL}/api/seasons`);
  if (!response.ok) throw new Error('Failed to fetch seasons');
  return response.json();
}

export async function fetchTeams() {
  const response = await fetch(`${API_URL}/api/teams`);
  if (!response.ok) throw new Error('Failed to fetch teams');
  return response.json();
}

export async function fetchPlayers() {
  const response = await fetch(`${API_URL}/api/players`);
  if (!response.ok) throw new Error('Failed to fetch players');
  return response.json();
}
