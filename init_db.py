import sqlite3  

connection = sqlite3.connect("shop.db")

with open("schema.sql") as file:
    text = file.read()
connection.executescript(text)  

connection.commit()

result = connection.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(result.fetchall())

connection.close()  