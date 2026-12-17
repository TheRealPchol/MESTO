import sqlite3
from dataclasses import dataclass

@dataclass
class User():
    id: int
    username: str
    email: str

@dataclass
class Post():
    id: int
    description: str
    create_datetime: str
    username: str
    author: int