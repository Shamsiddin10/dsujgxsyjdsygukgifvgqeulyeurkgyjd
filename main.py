import sqlite3
connection = sqlite3.connect("Baza malumoti.db")
cursor = connection.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS foydalanuvchilar (
    id INTEGER PRIMARY KEY,
    ism TEXT,
    yosh INTEGER            
)
''')
cursor.execute("INSERT INTO foydalanuvchilar(ism,yosh) VALUES ('ALi',20)")
cursor.execute("DELETE FROM foydalanuvchilar WHERE ism = 'ALi'")
connection.commit()
connection.close()