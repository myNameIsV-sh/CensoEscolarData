import psycopg2

from init_db import DB_FILE_PATH
from flask import g
# Para chamar o @ do Flask lá nos endpoints
from endpoints import app

def get_connection():
    connection = getattr(g, '_database', None)
    # TODO: Ajustar as informações de conexão para o banco

    if connection is None:
        connection = g._database = psycopg2.connect(
            host=DB_HOST,
            database=DB_FILE_PATH,
            user=DB_USER,
            password=DB_PASSWORD,
            port=5432)

    return connection

# List comprehension
# `make_dicts` transforma uma tupla em uma linha
# dispensando a necessidade de acessar os índices diretamente
# dessa forma, podemos apenas referenciar a uma "coluna" do resultado
def make_dicts(cursor, row):
    return dict((cursor.description[idx][0], value)
                for idx, value in enumerate(row))

@app.teardown_appcontext
def close_connection(exception):
    connection = getattr(g, '_database', None)
    if connection is not None:
        connection.close()