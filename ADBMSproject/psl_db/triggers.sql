-- PSL Analytics Dashboard - Triggers
-- MySQL 8.0

DELIMITER $$

-- Trigger 1: after_delivery_insert
-- Updates player_stats for batter and bowler after each delivery is inserted
DROP TRIGGER IF EXISTS after_delivery_insert$$

CREATE TRIGGER after_delivery_insert
AFTER INSERT ON deliveries
FOR EACH ROW
BEGIN
    DECLARE v_season INT;
    
    -- Get the season from the match
    SELECT m.season INTO v_season
    FROM innings i
    JOIN matches m ON i.match_id = m.match_id
    WHERE i.innings_id = NEW.innings_id;
    
    -- Update batter stats
    INSERT INTO player_stats (player_id, season, matches_played, total_runs, balls_faced, fours, sixes, wickets, economy_rate)
    VALUES (
        NEW.batter_id,
        v_season,
        0,
        NEW.runs_batter,
        1,
        IF(NEW.runs_batter = 4, 1, 0),
        IF(NEW.runs_batter = 6, 1, 0),
        0,
        0.00
    )
    ON DUPLICATE KEY UPDATE
        total_runs = total_runs + NEW.runs_batter,
        balls_faced = balls_faced + 1,
        fours = fours + IF(NEW.runs_batter = 4, 1, 0),
        sixes = sixes + IF(NEW.runs_batter = 6, 1, 0);
    
    -- Update bowler stats
    IF NEW.is_wicket = 1 THEN
        INSERT INTO player_stats (player_id, season, matches_played, total_runs, balls_faced, fours, sixes, wickets, economy_rate)
        VALUES (
            NEW.bowler_id,
            v_season,
            0,
            0,
            0,
            0,
            0,
            1,
            0.00
        )
        ON DUPLICATE KEY UPDATE
            wickets = wickets + 1;
    END IF;
    
    -- Recalculate economy rate for bowler
    -- Economy = (total runs conceded * 6) / total balls bowled
    UPDATE player_stats ps
    JOIN (
        SELECT 
            d.bowler_id,
            SUM(d.runs_batter + d.runs_extras) as runs_conceded,
            COUNT(*) as balls_bowled
        FROM deliveries d
        JOIN innings i ON d.innings_id = i.innings_id
        JOIN matches m ON i.match_id = m.match_id
        WHERE d.bowler_id = NEW.bowler_id AND m.season = v_season
        GROUP BY d.bowler_id
    ) stats ON ps.player_id = stats.bowler_id AND ps.season = v_season
    SET ps.economy_rate = (stats.runs_conceded * 6.0) / NULLIF(stats.balls_bowled, 0)
    WHERE ps.player_id = NEW.bowler_id AND ps.season = v_season;
END$$

-- Trigger 2: milestone_detector
-- Detects 50s and 100s when a batter reaches these milestones
DROP TRIGGER IF EXISTS milestone_detector$$

CREATE TRIGGER milestone_detector
AFTER INSERT ON deliveries
FOR EACH ROW
BEGIN
    DECLARE v_cumulative_runs INT;
    DECLARE v_match_id INT;
    DECLARE v_match_date DATE;
    DECLARE v_prev_runs INT;
    
    -- Calculate cumulative runs for the batter in this innings
    SELECT SUM(runs_batter) INTO v_cumulative_runs
    FROM deliveries
    WHERE innings_id = NEW.innings_id AND batter_id = NEW.batter_id;
    
    -- Get match details
    SELECT i.match_id, m.match_date INTO v_match_id, v_match_date
    FROM innings i
    JOIN matches m ON i.match_id = m.match_id
    WHERE i.innings_id = NEW.innings_id;
    
    -- Calculate runs before this delivery
    SET v_prev_runs = v_cumulative_runs - NEW.runs_batter;
    
    -- Check for FIFTY (50 runs)
    IF v_cumulative_runs >= 50 AND v_prev_runs < 50 THEN
        INSERT INTO milestones (player_id, match_id, innings_id, milestone_type, achieved_on)
        VALUES (NEW.batter_id, v_match_id, NEW.innings_id, 'FIFTY', v_match_date);
    END IF;
    
    -- Check for CENTURY (100 runs)
    IF v_cumulative_runs >= 100 AND v_prev_runs < 100 THEN
        INSERT INTO milestones (player_id, match_id, innings_id, milestone_type, achieved_on)
        VALUES (NEW.batter_id, v_match_id, NEW.innings_id, 'CENTURY', v_match_date);
    END IF;
END$$

DELIMITER ;
