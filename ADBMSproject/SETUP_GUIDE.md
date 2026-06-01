# PSL Analytics Dashboard - Windows Setup Guide

This guide will help you set up the PSL Analytics Dashboard on Windows with MySQL Workbench (standalone) and Node.js.

## Prerequisites

- **MySQL 8.0** installed (standalone, not XAMPP)
- **MySQL Workbench** installed
- **Python 3.10+** installed
- **Node.js 18+** installed
- **Windows 10 or 11**

---

## Step 1 — Folder Structure

Arrange your project folders like this:

```
ADBMSproject/
├── psl_db/
│   ├── schema.sql
│   ├── triggers.sql
│   ├── procedures.sql
│   ├── views.sql
│   ├── ingest.py
│   ├── app.py
│   ├── requirements.txt
│   ├── setup_mysql.py
│   ├── generate_data.py
│   ├── run_backend.bat
│   └── data/ (will be created automatically)
│       ├── teams.csv
│       ├── venues.csv
│       ├── players.csv
│       ├── matches.csv
│       ├── innings.csv
│       └── deliveries.csv
└── psl-dashboard/
    ├── package.json
    ├── setup_react.bat
    ├── run_frontend.bat
    ├── tailwind.config.js (created by setup)
    ├── src/
    │   ├── App.jsx
    │   ├── api.js
    │   ├── main.jsx (created by setup)
    │   ├── index.css (created by setup)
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

---

## Step 2 — Start MySQL

Before running any scripts, make sure MySQL is running:

**Option 1: Using MySQL Notifier**
1. Look for the MySQL Notifier icon in your system tray (bottom-right corner)
2. Right-click on it
3. Select "Start" next to MySQL80

**Option 2: Using Windows Services**
1. Press `Win + R`
2. Type `services.msc` and press Enter
3. Scroll down to find "MySQL80"
4. Right-click on it and select "Start"

**Option 3: Using Command Prompt**
```cmd
net start MySQL80
```

---

## Step 3 — Generate CSV Data

Open Command Prompt in the `psl_db` folder:

1. Navigate to the folder:
   ```cmd
   cd C:\Users\navee\OneDrive\Documents\ADBMSproject\psl_db
   ```

2. Run the data generation script:
   ```cmd
   python generate_data.py
   ```

This will create a `data/` folder with all 6 CSV files containing realistic PSL match data.

**Expected output:**
```
Created data/ directory
✅ teams.csv created (6 rows)
✅ venues.csv created (5 rows)
✅ players.csv created (36 rows)
✅ matches.csv created (90 rows)
✅ innings.csv created (180 rows)
✅ deliveries.csv created (20762 rows)

✅ All CSV files generated successfully!
```

---

## Step 4 — Setup MySQL Database

Still in the `psl_db` folder, run:

```cmd
python setup_mysql.py
```

The script will ask for your MySQL credentials:
- **Host**: Press Enter for default `localhost`
- **Port**: Press Enter for default `3306`
- **Username**: Press Enter for default `root`
- **Password**: Enter your MySQL root password (typing will be hidden)

The script will:
1. Connect to MySQL
2. Create the `psl_db` database
3. Execute all SQL files (schema, triggers, procedures, views)
4. Create a `.env` file with your credentials

**Expected output:**
```
✅ Connected to MySQL server successfully
Creating database 'psl_db'...
✅ Database 'psl_db' created/selected successfully
Executing schema.sql...
✅ schema.sql executed successfully
Executing triggers.sql...
✅ triggers.sql executed successfully
Executing procedures.sql...
✅ procedures.sql executed successfully
Executing views.sql...
✅ views.sql executed successfully
✅ All SQL files executed successfully
Writing .env file...
✅ .env file created successfully

✅ MySQL database setup completed successfully!
```

---

## Step 5 — Load Data into Database

Still in the `psl_db` folder, run:

```cmd
python ingest.py
```

This will load all CSV data into MySQL. The script runs in a single transaction, so if anything fails, it will rollback automatically.

**Expected output:**
```
Starting PSL data ingestion...
Connecting to MySQL at localhost:3306 as root
Transaction started
Inserted 6 rows into teams table
Inserted 5 rows into venues table
Inserted 36 rows into players table
Inserted 90 rows into matches table
Inserted 180 rows into innings table
Inserted 500 deliveries...
Inserted 1000 deliveries...
...
Inserted 20762 deliveries...

✅ All data inserted successfully!
Transaction committed

Teams: 6
Venues: 5
Players: 36
Matches: 90
Innings: 180
Deliveries: 20762

Database connection closed
```

---

## Step 6 — Start Flask Backend

**Keep this window open while using the dashboard.**

In the `psl_db` folder, double-click `run_backend.bat`

Or from Command Prompt:
```cmd
cd C:\Users\navee\OneDrive\Documents\ADBMSproject\psl_db
run_backend.bat
```

The script will:
1. Activate Python virtual environment (if `venv/` exists)
2. Install dependencies from `requirements.txt`
3. Start the Flask server on `http://localhost:5000`

**Expected output:**
```
========================================
PSL Analytics Dashboard - Flask Backend
========================================

Activating Python virtual environment...
Installing Python dependencies...
Starting Flask backend...
Backend will run on http://localhost:5000
Press Ctrl+C to stop the server

Starting Flask server on port 5000...
Connecting to MySQL at localhost:3306...
 * Running on http://0.0.0.0:5000
```

**Keep this Command Prompt window open!** Closing it will stop the backend.

---

## Step 7 — Setup React (First Time Only)

**Only run this step once when setting up the project for the first time.**

In the `psl-dashboard` folder, double-click `setup_react.bat`

Or from Command Prompt:
```cmd
cd C:\Users\navee\OneDrive\Documents\ADBMSproject\psl-dashboard
setup_react.bat
```

The script will:
1. Install base dependencies from `package.json`
2. Install Recharts for charts
3. Install Tailwind CSS and dependencies
4. Initialize Tailwind configuration
5. Create `tailwind.config.js`
6. Create `src/index.css` with Tailwind directives
7. Create `src/main.jsx` entry point
8. Create `.env` with API URL

**Expected output:**
```
========================================
PSL Analytics Dashboard - React Setup
========================================

Installing base dependencies...
Installing Recharts for charts...
Installing Tailwind CSS and dependencies...
Initializing Tailwind CSS...
Configuring tailwind.config.js...
Creating src/index.css with Tailwind directives...
Creating src/main.jsx...
Creating .env file with API URL...

========================================
✅ React setup complete!
========================================

Next steps:
1. Run 'run_frontend.bat' to start the React development server
2. Open http://localhost:5173 in your browser
```

---

## Step 8 — Start React Frontend

**Keep this window open while using the dashboard.**

In the `psl-dashboard` folder, double-click `run_frontend.bat`

Or from Command Prompt:
```cmd
cd C:\Users\navee\OneDrive\Documents\ADBMSproject\psl-dashboard
run_frontend.bat
```

The script will:
1. Check if `node_modules` exists (install if missing)
2. Start the Vite development server on `http://localhost:5173`

**Expected output:**
```
========================================
PSL Analytics Dashboard - React Frontend
========================================

Starting React development server...
Frontend will run on http://localhost:5173
Press Ctrl+C to stop the server

  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Keep this Command Prompt window open!** Closing it will stop the frontend.

---

## Step 9 — Open the Dashboard

Open your web browser and navigate to:

```
http://localhost:5173
```

You should see the PSL Analytics Dashboard with:
- Left sidebar navigation
- Season dropdown (2022, 2023, 2024)
- 10 different tabs for various statistics
- Charts and tables with PSL data

**Note:** Make sure both the Flask backend (port 5000) and React frontend (port 5173) are running.

---

## Troubleshooting

### "Access denied for user 'root'"

**Cause:** Incorrect MySQL password or username.

**Solution:**
1. Test your MySQL credentials in Command Prompt:
   ```cmd
   mysql -u root -p
   ```
2. Enter your password when prompted
3. If this fails, reset your MySQL root password using MySQL Workbench
4. Run `setup_mysql.py` again with correct credentials

---

### "Can't connect to MySQL server" or "Connection refused"

**Cause:** MySQL is not running.

**Solution:**
1. Check MySQL Notifier in system tray (bottom-right)
2. Right-click → Start MySQL80
3. Or use Services: `Win + R` → `services.msc` → Find MySQL80 → Start
4. Or run in Command Prompt: `net start MySQL80`
5. Try `setup_mysql.py` again

---

### "Port 5000 already in use"

**Cause:** Another application is using port 5000.

**Solution:**
1. Find the process using port 5000:
   ```cmd
   netstat -ano | findstr :5000
   ```
2. Note the PID (last column)
3. Kill the process:
   ```cmd
   taskkill /PID xxxx /F
   ```
4. Replace `xxxx` with the actual PID
5. Run `run_backend.bat` again

---

### "npm not found" or "'npm' is not recognized"

**Cause:** Node.js is not installed or not in PATH.

**Solution:**
1. Download and install Node.js from https://nodejs.org
2. Choose the LTS (Long Term Support) version
3. Restart Command Prompt after installation
4. Verify installation:
   ```cmd
   node --version
   npm --version
   ```
5. Try `setup_react.bat` or `run_frontend.bat` again

---

### "Module not found" in Python

**Cause:** Python dependencies are not installed.

**Solution:**
1. In `psl_db` folder, run:
   ```cmd
   pip install -r requirements.txt
   ```
2. If using virtual environment, activate it first:
   ```cmd
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Try `run_backend.bat` again

---

### CORS errors in browser console

**Cause:** Flask backend is not running or CORS is blocked.

**Solution:**
1. Make sure Flask backend is running (check the Command Prompt window)
2. Verify backend is on `http://localhost:5000`
3. Check browser console for specific error messages
4. The Flask app has `CORS(app)` enabled for all origins
5. If using a VPN or proxy, try disabling it temporarily

---

### Triggers not firing after data ingestion

**Cause:** Triggers may be disabled or bulk insert bypasses them.

**Solution:**
1. Check if triggers exist in MySQL:
   ```sql
   SHOW TRIGGERS FROM psl_db;
   ```
2. If triggers are missing, run `setup_mysql.py` again
3. If triggers exist but don't fire, the data in `player_stats` and `milestones` may be incomplete
4. You can manually re-run the ingestion script:
   ```cmd
   python ingest.py
   ```
5. The script uses individual INSERT statements, so triggers should fire

---

### React shows blank screen or errors

**Cause:** Missing components or incorrect imports.

**Solution:**
1. Check browser console (F12) for error messages
2. Verify all component files exist in `src/components/`
3. Check that `src/App.jsx` imports all components correctly
4. Verify `src/api.js` has correct API URL in `.env`
5. Make sure Flask backend is running
6. Try refreshing the page (Ctrl + F5)

---

### Tailwind CSS not working

**Cause:** Tailwind is not configured or CSS file not imported.

**Solution:**
1. Verify `tailwind.config.js` exists with correct content paths
2. Check `src/index.css` has the 3 Tailwind directives
3. Verify `src/main.jsx` imports `index.css`
4. Run `setup_react.bat` again to reconfigure
5. Restart the development server

---

## Quick Reference

### Start the Application (Daily Use)

1. Start MySQL (if not running)
2. Open Command Prompt in `psl_db` → Run `run_backend.bat`
3. Open new Command Prompt in `psl-dashboard` → Run `run_frontend.bat`
4. Open browser → Go to `http://localhost:5173`

### Stop the Application

1. Close the frontend Command Prompt window (or press Ctrl+C)
2. Close the backend Command Prompt window (or press Ctrl+C)
3. MySQL can stay running for next use

### Reset the Database

1. Stop Flask backend
2. Delete `.env` file in `psl_db`
3. Run `setup_mysql.py` again
4. Run `ingest.py` again

### Regenerate Data

1. Stop Flask backend
2. Run `generate_data.py` in `psl_db`
3. Run `ingest.py` in `psl_db`
4. Start Flask backend again

---

## Support

If you encounter issues not covered here, check:
1. MySQL Workbench for database issues
2. Browser console (F12) for frontend errors
3. Command Prompt output for backend errors
4. Ensure all prerequisites are installed correctly

---

**Enjoy exploring PSL cricket statistics! 🏏**
