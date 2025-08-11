import sqlite3
import hashlib
from typing import List, Dict

DB = "data/sent.db"

def unique(headlines: List[Dict]) -> List[Dict]:
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS sent(hash TEXT PRIMARY KEY)")
    out = []
    for h in headlines:
        hsh = hashlib.sha256(h["link"].encode()).hexdigest()
        if conn.execute("SELECT 1 FROM sent WHERE hash=?", (hsh,)).fetchone():
            continue
        out.append(h)
        conn.execute("INSERT INTO sent(hash) VALUES(?)", (hsh,))
    conn.commit()
    conn.close()
    return out[:10]