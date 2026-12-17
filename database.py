import sqlite3
import json
from config import *
from models import *

class BetterRow(sqlite3.Row): __repr__ = lambda self: str(json.dumps(dict(self), indent=4, ensure_ascii=False))

def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(RESULT_DB)
    conn.row_factory = BetterRow
    conn.execute("""PRAGMA foreign_keys = ON""")
    return conn

def get_posts() -> list[Post]:
    conn = connect()

    cursor = conn.execute("""
    SELECT 
        posts.id as id,
        posts.author,
        description, 
        username, 
        create_datetime
    FROM 
        posts
    JOIN 
        users
    ON 
        users.id = posts.author
    ORDER BY create_datetime desc
    """)

    posts_raw = cursor.fetchall()

    posts = [Post(**c) for c in posts_raw]
    conn.close()
    return posts

def get_users() -> list[User]:
    conn = connect()

    cursor = conn.execute("""
        SELECT * FROM USERS
        ORDER BY id ASC
    """)

    users_raw = cursor.fetchall()

    users = [User(**u) for u in users_raw]
    conn.close()

    print(users)
    return users

if __name__ == "__main__":
    a = get_posts()
    get_users()