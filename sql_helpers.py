import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime


@dataclass
class PlayerAccount:
    def __init__(self, discord_id: str, balance: int):
        self.discord_id: str = discord_id
        self.balance: int = balance
    discord_id: str
    balance: int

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
        print(type(result[1]))
        new_balance: int = (current_balance + amount)
        print(new_balance)
        cur.execute("UPDATE players SET balance = ? WHERE discord_id = ?",(new_balance, discord_id))
        conn.commit()

def get_account_balance(discord_id: str) -> int:
    with closing(sqlite3.connect("blackjack.db")) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM players WHERE discord_id = ?", (discord_id,))
        result = cur.fetchone()
        return result[1]