import sqlite3
from config import *
from database import *

def create_tables():
    conn = connect()

    conn.execute("""drop table if exists posts""")
    conn.execute("""drop table if exists users""")


    conn.execute("""
        CREATE TABLE
        IF NOT EXISTS
        users
        (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            -- password TEXT,
            email TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            description TEXT check(length(description) <= 1000),
            author INTEGER NOT NULL REFERENCES users(id),
            create_datetime text default CURRENT_TIMESTAMP
        )
    """)

def insert_test_data():
    users = [
        ("Петя", "petya@email.com"),
        ("Вася", "superkiller76@mail.ru"),
        ("Anigilyator", "PetrokovIvanSergeevich20052017@mail.ru"),
        ("Masha", "masha@example.com"),
        ("Torvalds Linus", "torvalds@linux-foundation.org")
    ]


    conn = connect()

    conn.executemany(
        """
        INSERT INTO users  (username, email)
        VALUES 
            (?, ?)
        ;
        """, users
    )


    posts = [
        ("I create linux btw", 5),
        ("I kill you...", 3),
        ("Я НАПИСАЛ КОНТРОЛЬНУЮ НА 5!!!", 2),
    ]


    conn.executemany("""
        INSERT INTO posts (description, author)
        VALUES 
            (?, ?)
        
    """, posts)

    conn.commit()
    conn.close()
if __name__ == "__main__":
    create_tables()
    insert_test_data()