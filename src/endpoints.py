from flask import Flask, jsonify
import sqlite3

from src.init_db import DB_FILE_PATH

app = Flask(__name__)

# `GET_ALL`
@app.get('/instituicoes')
def listar_todas_as_instituicoes():
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_all_statement = 'SELECT * FROM instituicoes'
    cursor.execute(select_all_statement)

    instituicoes_listadas = cursor.fetchall()

    connection.close()

    return jsonify({"instituções ": instituicoes_listadas}), 200

# `GET_BY_ID
@app.get('/instituicoes/<int:instituicao_id>')
def listar_por_id(instituicao_id):
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_with_id_statement = 'SELECT * FROM instituicoes WHERE id = ?'
    cursor.execute(select_with_id_statement, (instituicao_id,))

    instituicao = cursor.fetchone()

    if instituicao is None:
        return jsonify({"message": f"Instituição com ID {instituicao_id} não encontrada."}), 404

    connection.close()

    return jsonify({"instituição: ": instituicao}), 200

# `DELETE`
@app.delete('/instituicoes/<int:instituicao_id>')
def delete_instituicoes(instituicao_id):
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    delete_statement = 'DELETE FROM instituicoes WHERE id = ?'

    cursor.execute(delete_statement, (instituicao_id,))

    if cursor.rowcount == 0:
        return jsonify({"message": f"Instituição com ID {instituicao_id} não encontrada para deleção."}), 404

    connection.commit()
    connection.close()
    return jsonify({"message": f"Instituição com ID {instituicao_id} foi deletada."}), 200