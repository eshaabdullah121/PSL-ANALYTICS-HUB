-- PSL Analytics Dashboard - Stored Procedures
-- MySQL 8.0

DELIMITER $$

-- Procedure 1: ComputeNRR
-- Calculates Net Run Rate for each team in a given season
DROP PROCEDURE IF EXISTS ComputeNRR$$

CREATE PROCEDURE ComputeNRR(IN season_year INT)
BEGIN
    SELECT 
        t.team_name,
        SUM(CASE WHEN i.batting_team_id = t.team_id THEN i.total_runs ELSE 0 END) AS runs_scored,
        SUM(CASE WHEN i.batting_team_id = t.team_id THEN i.total_overs ELSE 0 END) AS overs_batted,
        SUM(CASE WHEN i.bowling_team_id = t.team_id THEN i.total_runs ELSE 0 END) AS runs_conceded,
        SUM(CASE WHEN i.bowling_team_id = t.team_id THEN i.total_overs ELSE 0 END) AS overs_bowled,
        (
            SUM(CASE WHEN i.batting_team_id = t.team_id THEN i.total_runs ELSE 0 END) / 
            NULLIF(SUM(CASE WHEN i.batting_team_id = t.team_id THEN i.total_overs ELSE 0 END), 0)
        ) - 
        (
            SUM(CASE WHEN i.bowling_team_id = t.team_id THEN i.total_runs ELSE 0 END) / 
            NULLIF(SUM(CASE WHEN i.bowling_team_id = t.team_id THEN i.total_overs ELSE 0 END), 0)
        ) AS nrr
    FROM teams t
    LEFT JOIN innings i ON (i.batting_team_id = t.team_id OR i.bowling_team_id = t.team_id)
    LEFT JOIN matches m ON i.match_id = m.match_id
    WHERE m.season = season_year OR m.season IS NULL
    GROUP BY t.team_id, t.team_name
    HAVING runs_scored > 0 OR runs_conceded > 0
    ORDER BY nrr DESC;
END$$

-- Procedure 2: GenerateLeaderboard
-- Returns top 10 batters and top 10 bowlers for a given season
DROP PROCEDURE IF EXISTS GenerateLeaderboard$$

CREATE PROCEDURE GenerateLeaderboard(IN season_year INT)
BEGIN
    -- Result set 1: Top 10 batters by total runs
    SELECT 
        'BATTER' AS category,
        p.name AS player_name,
        t.team_name,
        ps.total_runs,
        ps.balls_faced,
        ps.fours,
        ps.sixes,
        ps.matches_played
    FROM player_stats ps
    JOIN players p ON ps.player_id = p.player_id
    JOIN teams t ON p.team_id = t.team_id
    WHERE ps.season = season_year
    ORDER BY ps.total_runs DESC
    LIMIT 10;
    
    -- Result set 2: Top 10 bowlers by wickets
    SELECT 
        'BOWLER' AS category,
        p.name AS player_name,
        t.team_name,
        ps.wickets,
        ps.economy_rate,
        ps.matches_played,
        0 AS total_runs,
        0 AS balls_faced,
        0 AS fours,
        0 AS sixes
    FROM player_stats ps
    JOIN players p ON ps.player_id = p.player_id
    JOIN teams t ON p.team_id = t.team_id
    WHERE ps.season = season_year AND ps.wickets > 0
    ORDER BY ps.wickets DESC
    LIMIT 10;
END$$

DELIMITER ;
