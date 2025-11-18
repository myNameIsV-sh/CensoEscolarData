import flask
import sqlite3

@app.get('/instituicoes')
def listar_todas_as_instituicoes():
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_all_statement = 'SELECT * FROM instituicoes'
    cursor.execute(select_all_statement)

    instituicoes_listadas = cursor.fetchall()

    connection.close()

    return instituicoes_listadas, 200