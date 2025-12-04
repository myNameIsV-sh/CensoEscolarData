import logging
import sqlite3

DB_FILE_PATH = 'data/microdados_censo_escolar.db'
SCHEMA_FILE_PATH = 'sql/schema.sql'

# TODO: Substituir todos os prints por loggings
def create_database():
    connection = sqlite3.connect(DB_FILE_PATH)
    logging.info('Conexão com o banco de dados obtida')

    with open(SCHEMA_FILE_PATH, 'r') as schema:
        connection.executescript(schema.read())

    connection.commit()
    connection.close()

    logging.info('Banco de dados criado com sucesso!')