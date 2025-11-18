from flask import Flask, jsonify, request
import sqlite3

from src.init_db import DB_FILE_PATH

app = Flask(__name__)

# `GET_ALL`
@app.get('/instituicoes')
def listar_todas_as_instituicoes():
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_all_statement = 'SELECT * FROM microdados_ed_basica'
    cursor.execute(select_all_statement)

    instituicoes_listadas = cursor.fetchall()

    connection.close()

    return jsonify({"instituções ": instituicoes_listadas}), 200

# `GET_BY_ID
@app.get('/instituicoes/<int:instituicao_id>')
def listar_por_id(instituicao_id):
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    select_with_id_statement = 'SELECT * FROM microdados_ed_basica WHERE id = ?'
    cursor.execute(select_with_id_statement, (instituicao_id,))

    instituicao = cursor.fetchone()

    if instituicao is None:
        return jsonify({"message": f"Instituição com ID {instituicao_id} não encontrada."}), 404

    connection.close()

    return jsonify({"instituição: ": instituicao}), 200

# POST
@app.post('/instituicoes')
def criar_instituicoes():

    data = request.get_json()
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()

    insert_statement = """
    INSERT INTO microdados_ed_basica (
        co_uf, no_uf, co_regiao, no_regiao, co_municipio, no_municipio,
        co_entidade, no_entidade, qt_mat_bas, qt_mat_inf, qt_mat_fund,
        qt_mat_med, qt_mat_prof, qt_mat_eja, qt_mat_esp
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    valores = (
        data.get('co_uf'),
        data.get('no_uf'),
        data.get('co_regiao'),
        data.get('no_regiao'),
        data.get('co_municipio'),
        data.get('no_municipio'),
        data.get('co_entidade'),
        data.get('no_entidade'),
        data.get('qt_mat_bas'),
        data.get('qt_mat_inf'),
        data.get('qt_mat_fund'),
        data.get('qt_mat_med'),
        data.get('qt_mat_prof'),
        data.get('qt_mat_eja'),
        data.get('qt_mat_esp')
    )

    cursor.execute(insert_statement, valores)

    connection.commit()
    connection.close()

    return jsonify({"message": f"Instituição foi criada com sucesso!"}), 201

# PUT
@app.put('/instituicoes/<int:instituicao_id>')
def atualizar_instituicao(instituicao_id):

    data = request.get_json()
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()

    update_statement = """
        UPDATE microdados_ed_basica SET
            co_uf=?, no_uf=?, co_regiao=?, no_regiao=?, co_municipio=?, no_municipio=?,
            co_entidade=?, no_entidade=?, qt_mat_bas=?, qt_mat_inf=?, qt_mat_fund=?,
            qt_mat_med=?, qt_mat_prof=?, qt_mat_eja=?, qt_mat_esp=?
        WHERE id = ?
        """

    valores = (
        data.get('co_uf'), data.get('no_uf'), data.get('co_regiao'),
        data.get('no_regiao'), data.get('co_municipio'), data.get('no_municipio'),
        data.get('co_entidade'), data.get('no_entidade'), data.get('qt_mat_bas'),
        data.get('qt_mat_inf'), data.get('qt_mat_fund'), data.get('qt_mat_med'),
        data.get('qt_mat_prof'), data.get('qt_mat_eja'), data.get('qt_mat_esp'),
        instituicao_id
    )

    cursor.execute(update_statement, valores)
    connection.commit()
    connection.close()

    return jsonify({"message": f"Registro atualizado!"}), 200

# `DELETE`
@app.delete('/instituicoes/<int:instituicao_id>')
def delete_instituicoes(instituicao_id):
    connection = sqlite3.connect(DB_FILE_PATH)
    cursor = connection.cursor()
    delete_statement = 'DELETE FROM microdados_ed_basica WHERE id = ?'

    cursor.execute(delete_statement, (instituicao_id,))

    if cursor.rowcount == 0:
        return jsonify({"message": f"Instituição com ID {instituicao_id} não encontrada para deleção."}), 404

    connection.commit()
    connection.close()
    return jsonify({"message": f"Instituição com ID {instituicao_id} foi deletada."}), 200