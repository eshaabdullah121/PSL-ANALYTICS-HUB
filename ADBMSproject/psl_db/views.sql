-- PSL Analytics Dashboard - Views
-- MySQL 8.0

-- Drop views if they exist
DROP VIEW IF EXISTS vw_venue_stats;
DROP VIEW IF EXISTS vw_team_performance;
DROP VIEW IF EXISTS vw_bowler_dashboard;
DROP VIEW IF EXISTS vw_batter_dashboard;

-- View 1: vw_batter_dashboard
-- Shows batting statistics for all players
CREATE VIEW vw_batter_dashboard AS
SELECT 
    p.name AS player_name,
    t.team_name,
    ps.season,
    ps.matches_played,
    ps.total_runs,
    ROUND((ps.total_runs / NULLIF(ps.balls_faced, 0)) * 100, 2) AS strike_rate,
    ps.fours,
    ps.sixes
FROM player_stats ps
JOIN players p ON ps.player_id = p.player_id
JOIN teams t ON p.team_id = t.team_id
WHERE ps.balls_faced > 0;

-- View 2: vw_bowler_dashboard
-- Shows bowling statistics for all bowlers with wickets
CREATE VIEW vw_bowler_dashboard AS
SELECT 
    p.name AS player_name,
    t.team_name,
    ps.season,
    ps.wickets,
    ps.economy_rate,
    ps.matches_played
FROM player_stats ps
JOIN players p ON ps.player_id = p.player_id
JOIN teams t ON p.team_id = t.team_id
WHERE ps.wickets > 0;

-- View 3: vw_team_performance
-- Shows team performance metrics per season
CREATE VIEW vw_team_performance AS
SELECT 
    t.team_name,
    m.season,
    COUNT(DISTINCT CASE WHEN m.team1_id = t.team_id OR m.team2_id = t.team_id THEN m.match_id END) AS matches_played,
    COUNT(DISTINCT CASE WHEN m.winner_id = t.team_id THEN m.match_id END) AS wins,
    COUNT(DISTINCT CASE WHEN (m.team1_id = t.team_id OR m.team2_id = t.team_id) AND m.winner_id != t.team_id THEN m.match_id END) AS losses,
    ROUND(
        (COUNT(DISTINCT CASE WHEN m.winner_id = t.team_id THEN m.match_id END) * 100.0) / 
        NULLIF(COUNT(DISTINCT CASE WHEN m.team1_id = t.team_id OR m.team2_id = t.team_id THEN m.match_id END), 0),
        2
    ) AS win_percentage
FROM teams t
LEFT JOIN matches m ON (m.team1_id = t.team_id OR m.team2_id = t.team_id)
GROUP BY t.team_id, t.team_name, m.season
HAVING matches_played > 0;

-- View 4: vw_venue_stats
-- Shows venue statistics
CREATE VIEW vw_venue_stats AS
SELECT 
    v.name AS venue_name,
    v.city,
    COUNT(DISTINCT m.match_id) AS matches_played,
    ROUND(AVG(CASE WHEN i.innings_id % 2 = 1 THEN i.total_runs END), 2) AS avg_first_innings_score,
    MAX(i.total_runs) AS highest_score
FROM venues v
LEFT JOIN matches m ON v.venue_id = m.venue_id
LEFT JOIN innings i ON m.match_id = i.match_id
GROUP BY v.venue_id, v.name, v.city
ORDER BY matches_played DESC;
