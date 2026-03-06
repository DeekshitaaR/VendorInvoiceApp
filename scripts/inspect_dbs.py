import sqlite3
from pathlib import Path

paths = [Path('database') / 'database' / 'database' / 'vendor_invoice.db', Path('vendor_invoice.db')]
for p in paths:
    print('\n---', p.resolve(), '---')
    if not p.exists():
        print('MISSING')
        continue
    con = sqlite3.connect(p)
    cur = con.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            table = r[0]
            print(f'Table: {table}')
            cur2 = con.cursor()
            cur2.execute(f"SELECT * FROM {table}")
            data = cur2.fetchall()
            if data:
                print(f'Rows: {len(data)}')
                for row in data:
                    print(row)
            else:
                print('(no data)')
            cur2.close()
    else:
        print('(no tables)')
    con.close()
