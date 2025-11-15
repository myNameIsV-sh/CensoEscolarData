import sqlite3

DB_FILE_PATH = 'microdados_censo_escolar.db'

def creating_database():
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    cursor.execute(sql_statement)
    connection.commit()
    connection.close()