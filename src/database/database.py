import sqlite3

def createKalshiData():
    connection = sqlite3.connect("data/kalshi.db")

    with open("src/database/kalshiSchema.sql", "r") as file:
        schema = file.read()

    connection.executescript(schema)
    connection.close()

def createNewsData():
    connection = sqlite3.connect('data/news.db')

    with open("src/database/newsSchema.sql", "r") as file:
        schema = file.read()

    connection.executescript(schema)
    connection.close()