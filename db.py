import sqlite3
DB_NAME = 'app.db'
com= sqlite3.connect(DB_NAME)
cursor = com.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS student
               (id INTEGER PRIMARY KEY AUTOINCREMENT,   
                name TEXT NOT NULL,
                matric TEXT UNIQUE NOT NULL)''')
com.commit()
com.close()
print ("Database initialized")

def add_student(name, matric):
    conn= sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute ("""INSERT INTO student (name, matric) VALUES (?, ?)""", (name, matric))
    conn.commit()
    conn.close()