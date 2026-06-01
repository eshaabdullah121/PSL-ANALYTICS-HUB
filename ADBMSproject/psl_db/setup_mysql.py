#!/usr/bin/env python3
"""
PSL Analytics Dashboard - MySQL Database Setup Script (Windows)
Automatically creates database and executes all SQL files.
"""

import pymysql
import getpass
import os

def execute_sql_file(cursor, file_path, delimiter='$$'):
    """
    Execute SQL file by splitting on DELIMITER $$ and executing each block.
    PyMySQL does not support DELIMITER syntax, so we strip it and split manually.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove DELIMITER lines and split on $$
    lines = []
    for line in content.split('\n'):
        stripped = line.strip()
        if not stripped.startswith('DELIMITER'):
            lines.append(line)
    
    content = '\n'.join(lines)
    blocks = content.split(delimiter)
    
    for block in blocks:
        block = block.strip()
        if block and not block.startswith('--'):
            try:
                cursor.execute(block)
            except pymysql.Error as e:
                # Some errors are acceptable (like "Query was empty")
                if "Query was empty" not in str(e):
                    print(f"Warning: {e}")
    
    return True

def main():
    print("=" * 60)
    print("PSL Analytics Dashboard - MySQL Database Setup")
    print("=" * 60)
    print()
    
    # Get MySQL credentials interactively
    print("Please enter your MySQL credentials:")
    print()
    
    host = input("MySQL Host [default: localhost]: ").strip()
    if not host:
        host = "localhost"
    
    port_input = input("MySQL Port [default: 3306]: ").strip()
    if not port_input:
        port = 3306
    else:
        port = int(port_input)
    
    username = input("MySQL Root Username [default: root]: ").strip()
    if not username:
        username = "root"
    
    password = getpass.getpass("MySQL Root Password: ")
    
    print()
    print("Connecting to MySQL...")
    
    try:
        # Connect to MySQL server (no database selected yet)
        connection = pymysql.connect(
            host=host,
            port=port,
            user=username,
            password=password,
            charset='utf8mb4'
        )
        cursor = connection.cursor()
        print("✅ Connected to MySQL server successfully")
        print()
    except pymysql.err.OperationalError as e:
        error_msg = str(e)
        if "Access denied" in error_msg:
            print("❌ Error: Access denied for user '{}'. Check your username and password.".format(username))
            print("   Try running 'mysql -u {} -p' in Command Prompt to test your credentials.".format(username))
        elif "Can't connect" in error_msg or "Connection refused" in error_msg:
            print("❌ Error: Cannot connect to MySQL server.")
            print("   Please start MySQL from MySQL Notifier (system tray) or Services (Win+R → services.msc → MySQL80 → Start)")
        else:
            print("❌ Error: " + error_msg)
        print()
        input("Press Enter to exit...")
        return
    except Exception as e:
        print("❌ Error: " + str(e))
        print()
        input("Press Enter to exit...")
        return
    
    try:
        # Create database
        print("Creating database 'psl_db'...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS psl_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        cursor.execute("USE psl_db")
        print("✅ Database 'psl_db' created/selected successfully")
        print()
        
        # Execute SQL files in order
        sql_files = [
            'schema.sql',
            'triggers.sql',
            'procedures.sql',
            'views.sql'
        ]
        
        for sql_file in sql_files:
            if os.path.exists(sql_file):
                print(f"Executing {sql_file}...")
                if sql_file in ['triggers.sql', 'procedures.sql']:
                    # These files use DELIMITER $$
                    execute_sql_file(cursor, sql_file, delimiter='$$')
                else:
                    # Standard SQL files
                    with open(sql_file, 'r', encoding='utf-8') as f:
                        sql_content = f.read()
                        # Split by semicolon for multiple statements
                        statements = sql_content.split(';')
                        for statement in statements:
                            statement = statement.strip()
                            if statement and not statement.startswith('--'):
                                try:
                                    cursor.execute(statement)
                                except pymysql.Error as e:
                                    if "Query was empty" not in str(e) and "already exists" not in str(e):
                                        print(f"   Warning: {e}")
                print(f"✅ {sql_file} executed successfully")
                print()
            else:
                print(f"⚠️  Warning: {sql_file} not found in current directory")
                print()
        
        connection.commit()
        print("✅ All SQL files executed successfully")
        print()
        
        # Write .env file
        print("Writing .env file...")
        env_content = f"""DB_HOST={host}
DB_PORT={port}
DB_USER={username}
DB_PASSWORD={password}
DB_NAME=psl_db
"""
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ .env file created successfully")
        print()
        
        print("=" * 60)
        print("✅ MySQL database setup completed successfully!")
        print("=" * 60)
        print()
        print("Next steps:")
        print("1. Run 'python generate_data.py' to generate CSV data files")
        print("2. Run 'python ingest.py' to load data into the database")
        print("3. Run 'run_backend.bat' to start the Flask backend")
        print("4. Run 'setup_react.bat' to set up React (first time only)")
        print("5. Run 'run_frontend.bat' to start the React frontend")
        print("6. Open http://localhost:5173 in your browser")
        print()
        
    except Exception as e:
        print("❌ Error during setup: " + str(e))
        connection.rollback()
    finally:
        connection.close()
        print("MySQL connection closed")
        print()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
