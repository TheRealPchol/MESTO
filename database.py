from os import curdir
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

def get_post(post_id: int) -> Post:
    conn = connect()

    cursor = conn.execute("""
        SELECT 
            p.*, 
            u.username AS username 
        FROM 
            posts AS p
        JOIN
            users AS u
                ON p.author = u.id
        
        WHERE 
            p.id=? 
    """, (post_id,))

    asd = cursor.fetchone()
    conn.close()
    
    return Post(**dict(asd))

def get_user_posts(user_id: int) -> list[Post]:
    conn = connect()

    cursor = conn.execute("""
        SELECT 
            p.*, 
            u.username
        FROM 
            posts AS p
        JOIN
            users AS u ON p.author = u.id
        WHERE u.id=?
        ORDER BY create_datetime DESC
    """, (user_id,))
    
    
    b = cursor.fetchall()
    
    conn.close()
    
    return [Post(**dict(a)) for a in b]

if __name__ == "__main__":
    a = get_posts()
    get_users()
    print(get_post(2))

    print("\n".join([str(p) for p in get_user_posts(4)]))
