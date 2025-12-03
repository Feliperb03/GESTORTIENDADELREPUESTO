import sqlite3
conn = sqlite3.connect('db.sqlite3')
cur = conn.cursor()
cur.execute("SELECT name FROM django_migrations WHERE app='gestor' ORDER BY name")
rows = cur.fetchall()
print('GESTOR MIGRATIONS APPLIED:')
for r in rows:
    print(r[0])
conn.close()
