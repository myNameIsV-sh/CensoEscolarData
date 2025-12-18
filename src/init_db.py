import logging

import psycopg2
from psycopg2 import OperationalError

DB_FILE_PATH = 'data/microdados_censo_escolar.db'
SCHEMA_FILE_PATH = 'sql/schema.sql'

# TODO: Migrar para o PostgreSQL

def create_database():
    connection = None

    try:
        logging.info('Conectando-se ao banco...')

        connection = psycopg2.connect(
            database=DB_FILE_PATH,
            user=DB_FILE_PATH,
            password=DB_FILE_PATH,
            host=DB_FILE_PATH,
            port=5432
        )

        logging.info('Conexão com o banco de dados obtida')

        with connection.cursor() as cursor:
            with open(SCHEMA_FILE_PATH, 'r') as schema:
                cursor.execute(schema.read())

        connection.commit()
        logging.info('Banco de dados criado com sucesso!')

    except OperationalError as e:
        logging.error(f'Falha na conexão com o banco: {e}')
        if hasattr(e, 'pgcode'):
            logging.error(f'PostgreSQL Error Code: {e.pgcode}')

    except psycopg2.Error as e:
        logging.error(f'Erro geral do psycopg2: {e}')

    except Exception as e:
        logging.error(f'Erro inesperado: {e}')

    finally:
        if connection:
            connection.close()
            logging.info('Conexão com o banco encerrada')

if __name__ == '__main__':
    create_database()