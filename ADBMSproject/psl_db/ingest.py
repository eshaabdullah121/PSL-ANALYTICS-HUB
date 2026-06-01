#!/usr/bin/env python3
"""
PSL Analytics Dashboard - CSV Data Ingestion Script
Reads all 6 CSV files and inserts into MySQL in FK-safe order.
"""

import csv
import os
from dotenv import load_dotenv
import pymysql

load_dotenv()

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
        charset='utf8mb4'
    )


def ingest_teams(conn, cursor):
    with open('teams.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append((
                int(row['team_id']),
                row['team_name'],
                row['city']
            ))
        cursor.executemany(
            "INSERT INTO teams (team_id, team_name, city) VALUES (%s, %s, %s)",
            rows
        )
        print(f"Inserted {len(rows)} rows into teams table")


def ingest_venues(conn, cursor):
    with open('venues.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append((
                int(row['venue_id']),
                row['name'],
                row['city']
            ))
        cursor.executemany(
            "INSERT INTO venues (venue_id, name, city) VALUES (%s, %s, %s)",
            rows
        )
        print(f"Inserted {len(rows)} rows into venues table")


def ingest_players(conn, cursor):
    with open('players.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append((
                int(row['player_id']),
                row['name'],
                int(row['team_id']),
                row['role'],
                row['nationality']
            ))
        cursor.executemany(
            "INSERT INTO players (player_id, name, team_id, role, nationality) VALUES (%s, %s, %s, %s, %s)",
            rows
        )
        print(f"Inserted {len(rows)} rows into players table")


def ingest_matches(conn, cursor):
    with open('matches.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            toss_winner = int(row['toss_winner_id']) if row['toss_winner_id'] else None
            winner = int(row['winner_id']) if row['winner_id'] else None
            rows.append((
                int(row['match_id']),
                int(row['season']),
                row['match_date'],
                int(row['team1_id']),
                int(row['team2_id']),
                int(row['venue_id']),
                toss_winner,
                row['toss_decision'],
                winner,
                row['match_type']
            ))
        cursor.executemany(
            """INSERT INTO matches (match_id, season, match_date, team1_id, team2_id, venue_id, 
               toss_winner_id, toss_decision, winner_id, match_type) 
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            rows
        )
        print(f"Inserted {len(rows)} rows into matches table")


def ingest_innings(conn, cursor):
    with open('innings.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append((
                int(row['innings_id']),
                int(row['match_id']),
                int(row['batting_team_id']),
                int(row['bowling_team_id']),
                int(row['total_runs']),
                int(row['total_wickets']),
                int(row['total_overs'])
            ))
        cursor.executemany(
            """INSERT INTO innings (innings_id, match_id, batting_team_id, bowling_team_id, 
               total_runs, total_wickets, total_overs) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            rows
        )
        print(f"Inserted {len(rows)} rows into innings table")


def ingest_deliveries(conn, cursor):
    with open('deliveries.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        batch_size = 500
        total_inserted = 0
        
        for row in reader:
            fielder_id = row['fielder_id'] if row['fielder_id'] else None
            rows.append((
                int(row['delivery_id']),
                int(row['innings_id']),
                int(row['over_num']),
                int(row['ball_num']),
                int(row['batter_id']),
                int(row['bowler_id']),
                int(row['runs_batter']),
                int(row['runs_extras']),
                int(row['is_wicket']),
                row['wicket_type'] if row['wicket_type'] else None,
                fielder_id
            ))
            
            if len(rows) >= batch_size:
                cursor.executemany(
                    """INSERT INTO deliveries (delivery_id, innings_id, over_num, ball_num, batter_id, bowler_id, 
                       runs_batter, runs_extras, is_wicket, wicket_type, fielder_id) 
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    rows
                )
                total_inserted += len(rows)
                print(f"Inserted {total_inserted} deliveries...")
                rows = []
        
        # Insert remaining rows
        if rows:
            cursor.executemany(
                """INSERT INTO deliveries (delivery_id, innings_id, over_num, ball_num, batter_id, bowler_id, 
                   runs_batter, runs_extras, is_wicket, wicket_type, fielder_id) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                rows
            )
            total_inserted += len(rows)
            print(f"Inserted {total_inserted} deliveries...")


def main():
    print("Starting PSL data ingestion...")
    print(f"Connecting to MySQL at {DB_HOST}:{DB_PORT} as {DB_USER}")
    
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Start transaction
        conn.begin()
        print("Transaction started")
        
        # Insert in FK-safe order
        ingest_teams(conn, cursor)
        ingest_venues(conn, cursor)
        ingest_players(conn, cursor)
        ingest_matches(conn, cursor)
        ingest_innings(conn, cursor)
        ingest_deliveries(conn, cursor)
        
        # Commit transaction
        conn.commit()
        print("\n✅ All data inserted successfully!")
        print("Transaction committed")
        
        # Print summary
        cursor.execute("SELECT COUNT(*) FROM teams")
        print(f"Teams: {cursor.fetchone()[0]}")
        cursor.execute("SELECT COUNT(*) FROM venues")
        print(f"Venues: {cursor.fetchone()[0]}")
        cursor.execute("SELECT COUNT(*) FROM players")
        print(f"Players: {cursor.fetchone()[0]}")
        cursor.execute("SELECT COUNT(*) FROM matches")
        print(f"Matches: {cursor.fetchone()[0]}")
        cursor.execute("SELECT COUNT(*) FROM innings")
        print(f"Innings: {cursor.fetchone()[0]}")
        cursor.execute("SELECT COUNT(*) FROM deliveries")
        print(f"Deliveries: {cursor.fetchone()[0]}")
        
    except Exception as e:
        if conn:
            conn.rollback()
            print(f"\n❌ Error occurred. Transaction rolled back.")
            print(f"Error: {e}")
        raise
    finally:
        if conn:
            conn.close()
            print("\nDatabase connection closed")


if __name__ == "__main__":
    main()
