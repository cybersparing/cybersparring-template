"""Create the synthetic training database; never overwrite existing records."""
import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parent
DB = ROOT / 'training.sqlite'
if __name__ == '__main__':
    with sqlite3.connect(DB) as con:
        con.execute('CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)')
        con.executemany('INSERT OR IGNORE INTO items VALUES (?, ?)', [(1, 'Training notebook'), (2, 'Training pencil')])
        print('Database ready:', con.execute('SELECT COUNT(*) FROM items').fetchone()[0], 'rows')
