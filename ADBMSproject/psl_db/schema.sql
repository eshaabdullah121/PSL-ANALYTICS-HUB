-- PSL Analytics Dashboard - Database Schema
-- MySQL 8.0

-- Drop tables if they exist (in reverse order of dependencies)
DROP TABLE IF EXISTS milestones;
DROP TABLE IF EXISTS player_stats;
DROP TABLE IF EXISTS deliveries;
DROP TABLE IF EXISTS innings;
DROP TABLE IF EXISTS matches;
DROP TABLE IF EXISTS players;
DROP TABLE IF EXISTS venues;
DROP TABLE IF EXISTS teams;

-- Teams table
CREATE TABLE teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Venues table
CREATE TABLE venues (
    venue_id INT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Players table
CREATE TABLE players (
    player_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    team_id INT NOT NULL,
    role VARCHAR(50) NOT NULL,
    nationality VARCHAR(50) NOT NULL,
    FOREIGN KEY (team_id) REFERENCES teams(team_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Matches table
CREATE TABLE matches (
    match_id INT PRIMARY KEY,
    season INT NOT NULL,
    match_date DATE NOT NULL,
    team1_id INT NOT NULL,
    team2_id INT NOT NULL,
    venue_id INT NOT NULL,
    toss_winner_id INT,
    toss_decision VARCHAR(10),
    winner_id INT,
    match_type VARCHAR(20),
    FOREIGN KEY (team1_id) REFERENCES teams(team_id) ON DELETE CASCADE,
    FOREIGN KEY (team2_id) REFERENCES teams(team_id) ON DELETE CASCADE,
    FOREIGN KEY (venue_id) REFERENCES venues(venue_id) ON DELETE CASCADE,
    FOREIGN KEY (toss_winner_id) REFERENCES teams(team_id) ON DELETE SET NULL,
    FOREIGN KEY (winner_id) REFERENCES teams(team_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Innings table
CREATE TABLE innings (
    innings_id INT PRIMARY KEY,
    match_id INT NOT NULL,
    batting_team_id INT NOT NULL,
    bowling_team_id INT NOT NULL,
    total_runs INT NOT NULL DEFAULT 0,
    total_wickets INT NOT NULL DEFAULT 0,
    total_overs INT NOT NULL DEFAULT 0,
    FOREIGN KEY (match_id) REFERENCES matches(match_id) ON DELETE CASCADE,
    FOREIGN KEY (batting_team_id) REFERENCES teams(team_id) ON DELETE CASCADE,
    FOREIGN KEY (bowling_team_id) REFERENCES teams(team_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Deliveries table (ball-by-ball data)
CREATE TABLE deliveries (
    delivery_id INT PRIMARY KEY,
    innings_id INT NOT NULL,
    over_num INT NOT NULL,
    ball_num INT NOT NULL,
    batter_id INT NOT NULL,
    bowler_id INT NOT NULL,
    runs_batter INT NOT NULL DEFAULT 0,
    runs_extras INT NOT NULL DEFAULT 0,
    is_wicket TINYINT(1) NOT NULL DEFAULT 0,
    wicket_type VARCHAR(30),
    fielder_id VARCHAR(10),
    FOREIGN KEY (innings_id) REFERENCES innings(innings_id) ON DELETE CASCADE,
    FOREIGN KEY (batter_id) REFERENCES players(player_id) ON DELETE CASCADE,
    FOREIGN KEY (bowler_id) REFERENCES players(player_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Player stats table (aggregated statistics per player per season)
CREATE TABLE player_stats (
    stat_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT NOT NULL,
    season INT NOT NULL,
    matches_played INT NOT NULL DEFAULT 0,
    total_runs INT NOT NULL DEFAULT 0,
    balls_faced INT NOT NULL DEFAULT 0,
    fours INT NOT NULL DEFAULT 0,
    sixes INT NOT NULL DEFAULT 0,
    wickets INT NOT NULL DEFAULT 0,
    economy_rate DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    FOREIGN KEY (player_id) REFERENCES players(player_id) ON DELETE CASCADE,
    UNIQUE KEY uq_player_season (player_id, season)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Milestones table (50s, 100s, etc.)
CREATE TABLE milestones (
    milestone_id INT AUTO_INCREMENT PRIMARY KEY,
    player_id INT NOT NULL,
    match_id INT NOT NULL,
    innings_id INT NOT NULL,
    milestone_type VARCHAR(10) NOT NULL,
    achieved_on DATE NOT NULL,
    FOREIGN KEY (player_id) REFERENCES players(player_id) ON DELETE CASCADE,
    FOREIGN KEY (match_id) REFERENCES matches(match_id) ON DELETE CASCADE,
    FOREIGN KEY (innings_id) REFERENCES innings(innings_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Indexes for performance
CREATE INDEX idx_batter_id ON deliveries(batter_id);
CREATE INDEX idx_bowler_id ON deliveries(bowler_id);
CREATE INDEX idx_innings_id ON deliveries(innings_id);
CREATE INDEX idx_match_id ON innings(match_id);
CREATE INDEX idx_player_id ON player_stats(player_id);
CREATE INDEX idx_season ON player_stats(season);
CREATE INDEX idx_season_matches ON matches(season);
CREATE INDEX idx_team_id ON players(team_id);
CREATE INDEX idx_batting_team ON innings(batting_team_id);
CREATE INDEX idx_bowling_team ON innings(bowling_team_id);
CREATE INDEX idx_milestone_player ON milestones(player_id);
CREATE INDEX idx_milestone_season ON milestones(achieved_on);
