import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute("INSERT INTO users (username,password) VALUES (?,?)",("admin","123"))

conn.commit()
conn.close()