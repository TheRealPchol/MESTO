import sqlite3
from dataclasses import dataclass
from config import *

def m_connect() -> sqlite3.Connection:
    conn = sqlite3.connect(RESULT_DB)
    conn.row_factory = BetterRow
    conn.execute("""PRAGMA foreign_keys = ON""")
    return conn

@dataclass
class User():
    id: int
    username: str
    email: str
    
    @property
    def count(self) -> int:
        conn = m_connect()

        cursor = conn.execute("""
            SELECT 
                count(*) AS count 
            FROM 
                posts
            JOIN
                users AS u
            WHERE
                u.id = ?
        """, (self.id,))
        
        a = cursor.fetchone()["count"]

        conn.close()
        return a

@dataclass
class Post():
    id: int
    description: str
    create_datetime: str
    author: int
    username: str
