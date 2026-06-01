# PSL Analytics Dashboard

A full-stack data analytics dashboard for Pakistan Super League (PSL) cricket statistics. Built for ADBMS (Advanced Database Management Systems) course.

## Tech Stack

- **Database**: MySQL 8.0
- **Backend**: Python Flask + Flask-CORS + PyMySQL
- **Frontend**: React (Vite) + Tailwind CSS + Recharts
- **No ORM** - Raw SQL only

## Data Flow

1. CSV files (teams, venues, players, matches, innings, deliveries) are loaded ONCE into MySQL via Python ingestion script
2. Flask backend exposes REST API endpoints with hardcoded SQL queries
3. React frontend queries Flask on demand when users select filters (season, player, team)
4. Charts and tables update dynamically

## Project Structure

```
├── schema.sql           # Database schema with tables, FKs, indexes
├── triggers.sql          # Triggers for auto-updating player_stats and milestones
├── procedures.sql        # Stored procedures for NRR and leaderboard
├── views.sql             # Views for dashboard queries
├── ingest.py             # CSV data ingestion script
├── app.py                # Flask backend with all API endpoints
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── src/
│   ├── api.js           # API fetch functions
│   ├── App.jsx          # Main React component
│   └── components/
│       ├── TopScorers.jsx
│       ├── TopBowlers.jsx
│       ├── TeamWinRate.jsx
│       ├── PlayerTrend.jsx
│       ├── VenueStats.jsx
│       ├── HeadToHead.jsx
│       ├── Boundaries.jsx
│       ├── Leaderboard.jsx
│       ├── NRRTable.jsx
│       └── Milestones.jsx
```

## Setup Instructions

### Prerequisites

- MySQL 8.0 installed and running
- Python 3.10+
- Node.js 18+
- npm or yarn

### Step 1: Create MySQL Database

```bash
mysql -u root -p
```

```sql
CREATE DATABASE psl_db;
EXIT;
```

### Step 2: Run SQL Scripts (in order)

```bash
mysql -u root -p psl_db < schema.sql
mysql -u root -p psl_db < triggers.sql
mysql -u root -p psl_db < procedures.sql
mysql -u root -p psl_db < views.sql
```

### Step 3: Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` with your MySQL credentials:

```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=psl_db
```

### Step 4: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Ingest CSV Data

Ensure all CSV files are in the project root:
- teams.csv
- venues.csv
- players.csv
- matches.csv
- innings.csv
- deliveries.csv

```bash
python ingest.py
```

### Step 6: Start Flask Backend

```bash
python app.py
```

Flask will run on `http://localhost:5000`

### Step 7: Setup React Frontend

```bash
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install tailwindcss postcss autoprefixer recharts
npx tailwindcss init -p
```

Configure Tailwind in `tailwind.config.js`:
```js
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

Add Tailwind directives to `src/index.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

Copy the `src/` folder contents from this project to your frontend's `src/` folder.

### Step 8: Start React Development Server

```bash
npm run dev
```

React will run on `http://localhost:5173`

### Step 9: Open the Application

Navigate to `http://localhost:5173` in your browser.

## Dashboard Features

- **Top Scorers**: Top 5 run scorers with horizontal bar chart
- **Top Bowlers**: Top 5 bowlers by wickets
- **Win Rates**: Team win percentage with pie chart
- **Player Trend**: Last 5 match scores for selected player
- **Venue Stats**: Venue-wise match statistics
- **Head to Head**: Compare two teams' performance
- **Boundaries**: Top 10 boundary hitters (4s + 6s)
- **Leaderboard**: Batting and bowling leaderboards
- **NRR Table**: Net Run Rate for all teams
- **Milestones**: Track 50s and 100s

## Troubleshooting

### MySQL Connection Issues

- Ensure MySQL service is running
- Check credentials in `.env` file
- Verify database name matches

### Flask CORS Errors

- Flask-CORS is enabled for all origins in `app.py`
- If using a different port, update VITE_API_URL in React

### React Build Issues

- Ensure all dependencies are installed
- Check that Recharts and Tailwind are properly installed
- Verify `src/api.js` has correct API URL

### Data Not Loading

- Verify CSV files exist in project root
- Check MySQL tables have data after running `ingest.py`
- Check browser console for API errors

### Triggers Not Working

- Verify triggers were created successfully in MySQL
- Check MySQL error logs
- Ensure DELIMITER syntax was used correctly

## API Endpoints

- `GET /api/top-scorers?season=2024`
- `GET /api/top-bowlers?season=2024`
- `GET /api/team-winrate?season=2024`
- `GET /api/player-trend?player_id=1`
- `GET /api/venue-stats`
- `GET /api/head-to-head?team1=1&team2=2`
- `GET /api/boundaries?season=2024`
- `GET /api/leaderboard?season=2024`
- `GET /api/nrr?season=2024`
- `GET /api/milestones?season=2024`
- `GET /api/seasons`
- `GET /api/teams`
- `GET /api/players`

## License

This project is for educational purposes (ADBMS course).
