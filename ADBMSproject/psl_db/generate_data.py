#!/usr/bin/env python3
"""
PSL Analytics Dashboard - CSV Data Generation Script
Generates all 6 CSV files with realistic PSL match data.
"""

import csv
import random
import os

# Set seed for reproducibility
random.seed(42)

# Create data directory if it doesn't exist
data_dir = 'data'
if not os.path.exists(data_dir):
    os.makedirs(data_dir)
    print("Created data/ directory")

# TEAMS
teams_data = [
    (1, 'Karachi Kings', 'Karachi'),
    (2, 'Lahore Qalandars', 'Lahore'),
    (3, 'Quetta Gladiators', 'Quetta'),
    (4, 'Peshawar Zalmi', 'Peshawar'),
    (5, 'Islamabad United', 'Islamabad'),
    (6, 'Multan Sultans', 'Multan')
]

with open(os.path.join(data_dir, 'teams.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['team_id', 'team_name', 'city'])
    for team in teams_data:
        writer.writerow(team)
print(f"✅ teams.csv created ({len(teams_data)} rows)")

# VENUES
venues_data = [
    (1, 'National Stadium', 'Karachi'),
    (2, 'Gaddafi Stadium', 'Lahore'),
    (3, 'Rawalpindi Cricket Stadium', 'Rawalpindi'),
    (4, 'Multan Cricket Stadium', 'Multan'),
    (5, 'Arbab Niaz Stadium', 'Peshawar')
]

with open(os.path.join(data_dir, 'venues.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['venue_id', 'name', 'city'])
    for venue in venues_data:
        writer.writerow(venue)
print(f"✅ venues.csv created ({len(venues_data)} rows)")

# PLAYERS
players_data = [
    # Karachi Kings (team 1)
    (1, 'Babar Azam', 1, 'Batsman', 'Pakistan'),
    (2, 'Mohammad Amir', 1, 'Bowler', 'Pakistan'),
    (3, 'Sharjeel Khan', 1, 'Batsman', 'Pakistan'),
    (4, 'Imad Wasim', 1, 'All-Rounder', 'Pakistan'),
    (5, 'Joe Clarke', 1, 'Batsman', 'England'),
    (6, 'Aamer Yamin', 1, 'All-Rounder', 'Pakistan'),
    # Lahore Qalandars (team 2)
    (7, 'Fakhar Zaman', 2, 'Batsman', 'Pakistan'),
    (8, 'Shaheen Afridi', 2, 'Bowler', 'Pakistan'),
    (9, 'Rashid Khan', 2, 'Bowler', 'Afghanistan'),
    (10, 'Abdullah Shafique', 2, 'Batsman', 'Pakistan'),
    (11, 'David Wiese', 2, 'All-Rounder', 'South Africa'),
    (12, 'Zaman Khan', 2, 'Bowler', 'Pakistan'),
    # Quetta Gladiators (team 3)
    (13, 'Sarfaraz Ahmed', 3, 'Wicketkeeper', 'Pakistan'),
    (14, 'Jason Roy', 3, 'Batsman', 'England'),
    (15, 'Mohammad Nawaz', 3, 'All-Rounder', 'Pakistan'),
    (16, 'Naseem Shah', 3, 'Bowler', 'Pakistan'),
    (17, 'Will Smeed', 3, 'Batsman', 'England'),
    (18, 'Abrar Ahmed', 3, 'Bowler', 'Pakistan'),
    # Peshawar Zalmi (team 4)
    (19, 'Mohammad Rizwan', 4, 'Wicketkeeper', 'Pakistan'),
    (20, 'Wahab Riaz', 4, 'Bowler', 'Pakistan'),
    (21, 'Rovman Powell', 4, 'Batsman', 'West Indies'),
    (22, 'Saim Ayub', 4, 'Batsman', 'Pakistan'),
    (23, 'Salman Irshad', 4, 'Bowler', 'Pakistan'),
    (24, 'Tom Kohler-Cadmore', 4, 'Batsman', 'England'),
    # Islamabad United (team 5)
    (25, 'Shadab Khan', 5, 'All-Rounder', 'Pakistan'),
    (26, 'Paul Stirling', 5, 'Batsman', 'Ireland'),
    (27, 'Colin Munro', 5, 'Batsman', 'New Zealand'),
    (28, 'Faheem Ashraf', 5, 'All-Rounder', 'Pakistan'),
    (29, 'Hasan Ali', 5, 'Bowler', 'Pakistan'),
    (30, 'Alex Hales', 5, 'Batsman', 'England'),
    # Multan Sultans (team 6)
    (31, 'Mohammad Wasim', 6, 'Bowler', 'Pakistan'),
    (32, 'Rilee Rossouw', 6, 'Batsman', 'South Africa'),
    (33, 'Khushdil Shah', 6, 'All-Rounder', 'Pakistan'),
    (34, 'Ihsanullah', 6, 'Bowler', 'Pakistan'),
    (35, 'Tim David', 6, 'Batsman', 'Singapore'),
    (36, 'Shan Masood', 6, 'Batsman', 'Pakistan')
]

with open(os.path.join(data_dir, 'players.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['player_id', 'name', 'team_id', 'role', 'nationality'])
    for player in players_data:
        writer.writerow(player)
print(f"✅ players.csv created ({len(players_data)} rows)")

# Generate matches
seasons = [2022, 2023, 2024]
matches_data = []
innings_data = []
deliveries_data = []

match_id = 1
innings_id = 1
delivery_id = 1

# Star batters (get +1 run bonus)
star_batters = [1, 7, 19, 32, 35, 36]

# Elite bowlers (higher wicket rate)
elite_bowlers = [8, 9, 16]

# Run distribution weights [0,1,2,3,4,6]
run_weights = [30, 15, 10, 8, 15, 8, 6, 3, 3, 2]
run_choices = [0, 0, 0, 0, 1, 1, 2, 3, 4, 6]

# Wicket types with weights
wicket_types = ['caught', 'bowled', 'lbw', 'run out', 'stumped', 'caught and bowled']
wicket_weights = [40, 25, 20, 8, 5, 2]

for season in seasons:
    # Round robin: each team plays every other team twice
    teams_list = [1, 2, 3, 4, 5, 6]
    match_date = f"{season}-02-10"
    
    # Generate all unique pairs
    pairs = []
    for i in range(len(teams_list)):
        for j in range(i+1, len(teams_list)):
            pairs.append((teams_list[i], teams_list[j]))
            pairs.append((teams_list[j], teams_list[i]))  # Reverse for second match
    
    # Shuffle pairs for variety
    random.shuffle(pairs)
    
    for team1_id, team2_id in pairs:
        # Random venue
        venue_id = random.choice([1, 2, 3, 4, 5])
        
        # Toss
        toss_winner_id = random.choice([team1_id, team2_id])
        toss_decision = random.choice(['bat', 'field'])
        
        # Determine batting order
        if toss_decision == 'bat':
            batting_first_id = toss_winner_id
            bowling_first_id = team2_id if toss_winner_id == team1_id else team1_id
        else:
            batting_first_id = team2_id if toss_winner_id == team1_id else team1_id
            bowling_first_id = toss_winner_id
        
        # Generate first innings
        first_innings_runs = 0
        first_innings_wickets = 0
        first_innings_overs = 0
        
        # Get players for batting and bowling teams
        batting_players = [p for p in players_data if p[2] == batting_first_id]
        bowling_players = [p for p in players_data if p[2] == bowling_first_id]
        
        # Simulate 20 overs (120 balls max, but can end early on 10 wickets)
        over_num = 1
        ball_num = 1
        wickets_in_innings = 0
        
        while over_num <= 20 and wickets_in_innings < 10:
            # Random batter and bowler
            batter = random.choice(batting_players)
            bowler = random.choice(bowling_players)
            
            # Generate runs
            runs_batter = random.choices(run_choices, weights=run_weights)[0]
            
            # Star batter bonus
            if batter[0] in star_batters and runs_batter < 6:
                runs_batter = min(runs_batter + 1, 6)
            
            # Generate extras
            runs_extras = random.choice([0, 0, 0, 0, 1, 2])
            
            # Wicket probability
            wicket_prob = 0.07 if bowler[0] in elite_bowlers else 0.05
            is_wicket = 1 if random.random() < wicket_prob else 0
            
            if is_wicket:
                wickets_in_innings += 1
                first_innings_wickets += 1
                wicket_type = random.choices(wicket_types, weights=wicket_weights)[0]
                
                # Assign fielder for caught/run out/stumped
                if wicket_type in ['caught', 'run out', 'stumped']:
                    fielder = random.choice(bowling_players)
                    fielder_id = str(fielder[0])
                else:
                    fielder_id = ''
            else:
                wicket_type = ''
                fielder_id = ''
            
            # Add delivery
            deliveries_data.append([
                delivery_id,
                innings_id,
                over_num,
                ball_num,
                batter[0],
                bowler[0],
                runs_batter,
                runs_extras,
                is_wicket,
                wicket_type,
                fielder_id
            ])
            delivery_id += 1
            
            first_innings_runs += (runs_batter + runs_extras)
            
            ball_num += 1
            if ball_num > 6:
                ball_num = 1
                over_num += 1
        
        first_innings_overs = over_num - 1 + (ball_num - 1) / 6.0
        
        # Record first innings
        innings_data.append([
            innings_id,
            match_id,
            batting_first_id,
            bowling_first_id,
            first_innings_runs,
            first_innings_wickets,
            int(first_innings_overs)
        ])
        innings_id += 1
        
        # Generate second innings (chasing)
        second_innings_runs = 0
        second_innings_wickets = 0
        second_innings_overs = 0
        
        batting_players = [p for p in players_data if p[2] == bowling_first_id]
        bowling_players = [p for p in players_data if p[2] == batting_first_id]
        
        over_num = 1
        ball_num = 1
        wickets_in_innings = 0
        target = first_innings_runs + 1
        
        while over_num <= 20 and wickets_in_innings < 10 and second_innings_runs < target:
            batter = random.choice(batting_players)
            bowler = random.choice(bowling_players)
            
            runs_batter = random.choices(run_choices, weights=run_weights)[0]
            
            if batter[0] in star_batters and runs_batter < 6:
                runs_batter = min(runs_batter + 1, 6)
            
            runs_extras = random.choice([0, 0, 0, 0, 1, 2])
            
            wicket_prob = 0.07 if bowler[0] in elite_bowlers else 0.05
            is_wicket = 1 if random.random() < wicket_prob else 0
            
            if is_wicket:
                wickets_in_innings += 1
                second_innings_wickets += 1
                wicket_type = random.choices(wicket_types, weights=wicket_weights)[0]
                
                if wicket_type in ['caught', 'run out', 'stumped']:
                    fielder = random.choice(bowling_players)
                    fielder_id = str(fielder[0])
                else:
                    fielder_id = ''
            else:
                wicket_type = ''
                fielder_id = ''
            
            deliveries_data.append([
                delivery_id,
                innings_id,
                over_num,
                ball_num,
                batter[0],
                bowler[0],
                runs_batter,
                runs_extras,
                is_wicket,
                wicket_type,
                fielder_id
            ])
            delivery_id += 1
            
            second_innings_runs += (runs_batter + runs_extras)
            
            ball_num += 1
            if ball_num > 6:
                ball_num = 1
                over_num += 1
        
        second_innings_overs = over_num - 1 + (ball_num - 1) / 6.0
        
        # Record second innings
        innings_data.append([
            innings_id,
            match_id,
            bowling_first_id,
            batting_first_id,
            second_innings_runs,
            second_innings_wickets,
            int(second_innings_overs)
        ])
        innings_id += 1
        
        # Determine winner
        if first_innings_runs > second_innings_runs:
            winner_id = batting_first_id
        elif second_innings_runs > first_innings_runs:
            winner_id = bowling_first_id
        else:
            winner_id = random.choice([team1_id, team2_id])
        
        # Record match
        matches_data.append([
            match_id,
            season,
            match_date,
            team1_id,
            team2_id,
            venue_id,
            toss_winner_id,
            toss_decision,
            winner_id,
            'League'
        ])
        
        # Increment match date by 2 days
        match_year = int(match_date[:4])
        match_month = int(match_date[5:7])
        match_day = int(match_date[8:10])
        match_day += 2
        if match_day > 28:
            match_day = 1
            match_month += 1
        match_date = f"{match_year}-{match_month:02d}-{match_day:02d}"
        
        match_id += 1

# Write matches.csv
with open(os.path.join(data_dir, 'matches.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['match_id', 'season', 'match_date', 'team1_id', 'team2_id', 'venue_id', 'toss_winner_id', 'toss_decision', 'winner_id', 'match_type'])
    for match in matches_data:
        writer.writerow(match)
print(f"✅ matches.csv created ({len(matches_data)} rows)")

# Write innings.csv
with open(os.path.join(data_dir, 'innings.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['innings_id', 'match_id', 'batting_team_id', 'bowling_team_id', 'total_runs', 'total_wickets', 'total_overs'])
    for innings in innings_data:
        writer.writerow(innings)
print(f"✅ innings.csv created ({len(innings_data)} rows)")

# Write deliveries.csv
with open(os.path.join(data_dir, 'deliveries.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['delivery_id', 'innings_id', 'over_num', 'ball_num', 'batter_id', 'bowler_id', 'runs_batter', 'runs_extras', 'is_wicket', 'wicket_type', 'fielder_id'])
    for delivery in deliveries_data:
        writer.writerow(delivery)
print(f"✅ deliveries.csv created ({len(deliveries_data)} rows)")

print()
print("=" * 60)
print("✅ All CSV files generated successfully!")
print("=" * 60)
print()
print("Next steps:")
print("1. Run 'python setup_mysql.py' to set up the database")
print("2. Run 'python ingest.py' to load data into MySQL")
print("3. Run 'run_backend.bat' to start Flask backend")
print("4. Run 'setup_react.bat' to set up React (first time only)")
print("5. Run 'run_frontend.bat' to start React frontend")
print()
