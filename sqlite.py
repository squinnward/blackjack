import sqlite3
import time
from datetime import datetime
from blackjack import Player

start = time.perf_counter()

squinnward = Player("squinnward")
squinnward.discord_id = 123456789
now = datetime.now()

with sqlite3.connect('blackjack.db') as conn:
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS players (
            discord_id TEXT NOT NULL PRIMARY KEY,
            balance INTEGER NOT NULL DEFAULT 1000, 
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS games (
            game_id TEXT NOT NULL PRIMARY KEY,
            discord_id TEXT NOT NULL,
            bet INTEGER,
            win TEXT,
            payout INTEGER,
            time TEXT,
            FOREIGN KEY (discord_id) REFERENCES players(discord_id)
                ON DELETE CASCADE 
                ON UPDATE CASCADE
        )
    ''')
   
    #cursor.execute("UPDATE players SET balance = ? WHERE discord_id = ?", (1000000, 215149644764807169))
    # cursor.execute("INSERT INTO players (discord_id, balance, created_at) VALUES (?, ?, ?)", (squinnward.discord_id, squinnward.money, now))
    

    # cursor.execute("PRAGMA table_info(games)")
    # for column in cursor.fetchall():
    #     print(column)
    # cursor.execute('SELECT * FROM players')
    cursor.execute('SELECT * FROM games')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    

    



end = time.perf_counter()

print(f"Elapsed: {end - start:.4f} seconds")
