#!/usr/bin/env python3
"""
PSL Analytics Dashboard - Flask Backend API
Exposes REST endpoints for the React frontend.
"""

import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
import pymysql

load_dotenv()

app = Flask(__name__)
CORS(app)

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', 3306))
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'psl_db')


def get_connection():
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route('/api/top-scorers', methods=['GET'])
def get_top_scorers():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    p.name AS player_name,
                    t.team_name,
                    ps.total_runs,
                    ps.balls_faced,
                    ROUND((ps.total_runs / NULLIF(ps.balls_faced, 0)) * 100, 2) AS strike_rate,
                    ps.fours,
                    ps.sixes
                FROM player_stats ps
                JOIN players p ON ps.player_id = p.player_id
                JOIN teams t ON p.team_id = t.team_id
                WHERE ps.season = %s
                ORDER BY ps.total_runs DESC
                LIMIT 5
            """
            cursor.execute(query, (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/top-bowlers', methods=['GET'])
def get_top_bowlers():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    p.name AS player_name,
                    t.team_name,
                    ps.wickets,
                    ps.economy_rate
                FROM player_stats ps
                JOIN players p ON ps.player_id = p.player_id
                JOIN teams t ON p.team_id = t.team_id
                WHERE ps.season = %s AND ps.wickets >= 3
                ORDER BY ps.wickets DESC
                LIMIT 5
            """
            cursor.execute(query, (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/team-winrate', methods=['GET'])
def get_team_winrate():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    t.team_name,
                    SUM(CASE WHEN m.winner_id = t.team_id AND i.innings_id % 2 = 1 THEN 1 ELSE 0 END) AS batting_first_wins,
                    SUM(CASE WHEN m.winner_id = t.team_id AND i.innings_id % 2 = 0 THEN 1 ELSE 0 END) AS chasing_wins,
                    SUM(CASE WHEN m.winner_id = t.team_id THEN 1 ELSE 0 END) AS total_wins,
                    COUNT(DISTINCT CASE WHEN m.team1_id = t.team_id OR m.team2_id = t.team_id THEN m.match_id END) AS total_matches,
                    ROUND(
                        (SUM(CASE WHEN m.winner_id = t.team_id THEN 1 ELSE 0 END) * 100.0) / 
                        NULLIF(COUNT(DISTINCT CASE WHEN m.team1_id = t.team_id OR m.team2_id = t.team_id THEN m.match_id END), 0),
                        2
                    ) AS win_pct
                FROM teams t
                LEFT JOIN matches m ON (m.team1_id = t.team_id OR m.team2_id = t.team_id) AND m.season = %s
                LEFT JOIN innings i ON m.match_id = i.match_id AND (i.batting_team_id = t.team_id OR i.bowling_team_id = t.team_id)
                GROUP BY t.team_id, t.team_name
                HAVING total_matches > 0
                ORDER BY win_pct DESC
            """
            cursor.execute(query, (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/player-trend', methods=['GET'])
def get_player_trend():
    player_id = request.args.get('player_id', type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    m.match_date,
                    CASE 
                        WHEN m.team1_id = p.team_id THEN t2.team_name
                        ELSE t1.team_name
                    END AS opponent,
                    COALESCE(SUM(d.runs_batter), 0) AS runs
                FROM players p
                LEFT JOIN deliveries d ON p.player_id = d.batter_id
                LEFT JOIN innings i ON d.innings_id = i.innings_id
                LEFT JOIN matches m ON i.match_id = m.match_id
                LEFT JOIN teams t1 ON m.team1_id = t1.team_id
                LEFT JOIN teams t2 ON m.team2_id = t2.team_id
                WHERE p.player_id = %s
                GROUP BY m.match_id, m.match_date, opponent
                ORDER BY m.match_date DESC
                LIMIT 5
            """
            cursor.execute(query, (player_id,))
            result = cursor.fetchall()
            result.reverse()  # Return in chronological order
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/venue-stats', methods=['GET'])
def get_venue_stats():
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT * FROM vw_venue_stats
                ORDER BY matches_played DESC
            """
            cursor.execute(query)
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/head-to-head', methods=['GET'])
def get_head_to_head():
    team1 = request.args.get('team1', type=int)
    team2 = request.args.get('team2', type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    COUNT(DISTINCT m.match_id) AS total_matches,
                    SUM(CASE WHEN m.winner_id = %s THEN 1 ELSE 0 END) AS team1_wins,
                    SUM(CASE WHEN m.winner_id = %s THEN 1 ELSE 0 END) AS team2_wins,
                    ROUND(AVG(CASE WHEN i.batting_team_id = %s THEN i.total_runs END), 2) AS team1_avg_score,
                    ROUND(AVG(CASE WHEN i.batting_team_id = %s THEN i.total_runs END), 2) AS team2_avg_score
                FROM matches m
                LEFT JOIN innings i ON m.match_id = i.match_id
                WHERE (m.team1_id = %s AND m.team2_id = %s)
                   OR (m.team1_id = %s AND m.team2_id = %s)
            """
            cursor.execute(query, (team1, team2, team1, team2, team1, team2, team2, team1))
            result = cursor.fetchone()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/boundaries', methods=['GET'])
def get_boundaries():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    p.name AS player_name,
                    t.team_name,
                    ps.fours,
                    ps.sixes,
                    (ps.fours + ps.sixes) AS total_boundaries
                FROM player_stats ps
                JOIN players p ON ps.player_id = p.player_id
                JOIN teams t ON p.team_id = t.team_id
                WHERE ps.season = %s
                ORDER BY total_boundaries DESC
                LIMIT 10
            """
            cursor.execute(query, (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            cursor.callproc('GenerateLeaderboard', (season,))
            
            # Get first result set (batters)
            batters = cursor.fetchall()
            
            # Move to next result set (bowlers)
            cursor.nextset()
            bowlers = cursor.fetchall()
            
        return jsonify({
            "batters": batters,
            "bowlers": bowlers
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/nrr', methods=['GET'])
def get_nrr():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            cursor.callproc('ComputeNRR', (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/milestones', methods=['GET'])
def get_milestones():
    season = request.args.get('season', 2024, type=int)
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT 
                    p.name AS player_name,
                    m.milestone_type,
                    m.achieved_on,
                    m.match_id
                FROM milestones m
                JOIN players p ON m.player_id = p.player_id
                JOIN matches match ON m.match_id = match.match_id
                WHERE match.season = %s
                ORDER BY m.achieved_on
            """
            cursor.execute(query, (season,))
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/seasons', methods=['GET'])
def get_seasons():
    return jsonify([2022, 2023, 2024])


@app.route('/api/teams', methods=['GET'])
def get_teams():
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT team_id, team_name 
                FROM teams 
                ORDER BY team_name
            """
            cursor.execute(query)
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


@app.route('/api/players', methods=['GET'])
def get_players():
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cursor:
            query = """
                SELECT player_id, name, team_id 
                FROM players 
                ORDER BY name
            """
            cursor.execute(query)
            result = cursor.fetchall()
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    print(f"Starting Flask server on port 5000...")
    print(f"Connecting to MySQL at {DB_HOST}:{DB_PORT}")
    app.run(host='0.0.0.0', port=5000, debug=True)
