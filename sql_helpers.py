import sqlite3
from contextlib import closing
from dataclasses import dataclass, astuple
from datetime import datetime


@dataclass
class PlayerAccount:
    def __init__(self, discord_id: str, balance: int):
        self.discord_id: str = discord_id
        self.balance: int = balance
    discord_id: str
    balance: int

@dataclass
class FinishedGame:
    game_id: str
    discord_id: str
    bet: int
    win: str
    payout: int
    time: str

def get_account(discord_id: str) -> PlayerAccount | None:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM players WHERE discord_id = ?", (discord_id,))
        result = cur.fetchone()
        if result == None:
            return None
        player = PlayerAccount(discord_id=result[0], balance=result[1])
        return player
        
def create_account(discord_id: str) -> None:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO players (discord_id, balance, created_at) VALUES (?, ?, ?)", (discord_id, 1000, datetime.now()))
        conn.commit()
        print("account created")

def update_account_balance(discord_id: str, amount: int) -> None:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM players WHERE discord_id = ?", (discord_id,))
        result = cur.fetchone()
        current_balance: int = result[1]        
        new_balance: int = (current_balance + amount)
        cur.execute("UPDATE players SET balance = ? WHERE discord_id = ?",(new_balance, discord_id))
        conn.commit()

def get_account_balance(discord_id: str) -> int:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM players WHERE discord_id = ?", (discord_id,))
        result = cur.fetchone()
        return result[1]

def log_game(game: FinishedGame) -> None:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO games (game_id, discord_id, bet, win, payout, time) VALUES (?, ?, ?, ?, ?, ?)", astuple(game))
        conn.commit()

def get_games_by_discord_id(discord_id: str) -> int:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM games WHERE discord_id = ?", (discord_id,))
        rows = cur.fetchall()
        print([row for row in rows])

# game1 = FinishedGame(
#     game_id="654654698798798",
#     discord_id="987321654987",
#     bet=100,
#     win="y",
#     payout=200,
#     time=str(datetime.now())
#     )


# log_game(game1)
#get_games_by_discord_id(987321654987)