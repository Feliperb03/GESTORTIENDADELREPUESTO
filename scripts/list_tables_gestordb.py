import sqlite3, sys
fn = sys.argv[1] if len(sys.argv)>1 else 'gestor360'
print('DB file:', fn)
conn = sqlite3.connect(fn)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
rows = cur.fetchall()
print('TABLES:')
for r in rows:
    print(r[0])
conn.close()
