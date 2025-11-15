import sqlite3

DB_FILE_PATH = 'microdados_censo_escolar.db'
SCHEMA_FILE_PATH = 'schema.sql'

def creating_database():
    connection = sqlite3.connect(DB_FILE_PATH)
    print('Conectado ao banco de dados...')

    with open(SCHEMA_FILE_PATH, 'r') as schema:
        connection.executescript(schema.read())

    connection.commit()
    connection.close()

    print("Banco de dados criado com sucesso!")

creating_database()