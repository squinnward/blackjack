import sqlite3
import time
from blackjack import Player

start = time.perf_counter()

squinnward = Player("squinnward")
squinnward.discord_id = 123456789

with sqlite3.connect('blackjack.db') as conn:
    cursor = conn.cursor()
    # cursor.execute('''CREATE TABLE IF NOT EXISTS player (id INTEGER PRIMARY KEY, discord_id TEXT, cash INTEGER, nickname TEXT)''')
    # cursor.execute('''INSERT INTO player (discord_id, cash, nickname) VALUES (?, ?, ?)''', ('134343143411341343', 100, 'Alice'))
    
    cursor.execute("INSERT INTO player (discord_id, cash, nickname) VALUES (?, ?, ?)", (squinnward.discord_id, squinnward.money, squinnward.name))
    conn.commit()

    cursor.execute('SELECT * FROM player')
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    import time



end = time.perf_counter()

print(f"Elapsed: {end - start:.4f} seconds")
