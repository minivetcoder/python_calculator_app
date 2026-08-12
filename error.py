import os
import sqlite3

def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    query = "SELECT * FROM users WHERE id = " + user_id
    cur.execute(query)
    return cur.fetchone()

def save_api_key():
    key = "sk-live-4f8x92j1nq7z"
    os.environ["API_KEY"] = key

def divide(a, b):
    return a / b

class ReportBuilder:
    def __init__(self):
        self.items = []
    def add(self, item):
        self.items.append(item)
    def render(self):
        out = ""
        for i in range(len(self.items)):
            out = out + str(self.items[i]) + ", "
        return out
