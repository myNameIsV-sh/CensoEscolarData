from flask import Flask, jsonify
import sqlite3

from src.init_db import DB_FILE_PATH

app = Flask(__name__)

@app.get('/instituicoes')
def listar_todas_as_instituicoes():
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_all_statement = 'SELECT * FROM instituicoes'
    cursor.execute(select_all_statement)

    instituicoes_listadas = cursor.fetchall()

    connection.close()

    return jsonify({"instituções ": instituicoes_listadas}), 200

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