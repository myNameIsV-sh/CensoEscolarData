import pandas as pd
import sqlite3
import logging

CSV_FILE_PATH = '.data/microdados_ed_basica_2024.csv'
DB_FILE_PATH = 'data/microdados_censo_escolar.db'
TABLE_NAME = 'microdados_ed_basica'

COLUNAS_DO_BANCO = [
    'NO_ENTIDADE',
    'CO_ENTIDADE',
    'NO_UF',
    'SG_UF',
    'CO_UF',
    'NO_MUNICIPIO',
    'CO_MUNICIPIO',
    'NO_MESORREGIAO',
    'CO_MESORREGIAO',
    'NO_MICRORREGIAO',
    'CO_MICRORREGIAO',
    'NU_ANO_CENSO',
    'NO_REGIAO',
    'CO_REGIAO',
    'QT_MAT_BAS',
    'QT_MAT_PROF',
    'QT_MAT_EJA',
    'QT_MAT_ESP',
    'QT_MAT_FUND',
    'QT_MAT_INF',
    'QT_MAT_MED',
    'QT_MAT_ZR_NA',
    'QT_MAT_ZR_RUR',
    'QT_MAT_ZR_URB',
    'QT_MAT_TOTAL',
    'NU_RANKING'
]

def load_csv():
    logging.info('Conectando-se ao banco...')
    conn = sqlite3.connect(DB_FILE_PATH)
    logging.info('Realizando a leitura dos dados')
    df = pd.read_csv(CSV_FILE_PATH, sep=';', encoding='latin-1', chunksize=1000, usecols=COLUNAS_DO_BANCO)

    for i, chunk in enumerate(df):
        filtro = (chunk['NO_REGIAO'] == 'Nordeste')
        chunk_filtrado = chunk[filtro]

        if not chunk_filtrado.empty:
            chunk_filtrado.to_sql(TABLE_NAME, conn, if_exists='append', index=False)

    logging.info('Carga finalizada!')
    conn.commit()
    conn.close()