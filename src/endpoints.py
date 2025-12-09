# Aplicação principal
from flask import Flask, jsonify, request

# Banco de dados
import sqlite3
from src.init_db import DB_FILE_PATH
from db_context import get_connection

# Validações
from marshmallow import ValidationError
from models.InstituicaoEnsino import InstituicaoEnsinoSchema

# Logs
from log import logger

app = Flask(__name__)

# GET_ALL com paginação simplificada
@app.get('/instituicoes')
def listar_todas_as_instituicoes():
    logger.info('GET /instituicoes')

    try:
        # Parâmetros de paginação
        pagina = request.args.get('pagina', default=1, type=int)
        limite = request.args.get('limite', default=100, type=int)
        offset = (pagina - 1) * limite

        with get_connection() as connection:
            cursor = connection.cursor()

            # Query paginada
            select_paginado = 'SELECT * FROM microdados_ed_basica LIMIT ? OFFSET ?'
            cursor.execute(select_paginado, (limite, offset))
            instituicoes_listadas = cursor.fetchall()

            return jsonify({
                "pagina": pagina,
                "limite": limite,
                "data": instituicoes_listadas
            }), 200

    except sqlite3.Error as e:
        logger.error(f"Erro SQLite: {e}")
        return jsonify({"message": "Erro ao acessar o banco de dados"}), 500

# `GET_BY_ID
@app.get('/instituicoes/<int:instituicao_id>')
def listar_por_id(instituicao_id):
    logger.info(f'GET /instituicoes/{instituicao_id}')

    try:
        with get_connection() as connection:
            cursor = connection.cursor()

            select_with_id_statement = 'SELECT * FROM microdados_ed_basica WHERE id = ?'
            cursor.execute(select_with_id_statement, (instituicao_id,))

            instituicao = cursor.fetchone()

            if instituicao is None:
                return jsonify({"message": f"Instituição com ID {instituicao_id} não encontrada."}), 404

            # 'instituicao' já é um dicionário graças ao row_factory configurado
            return jsonify(instituicao), 200

    except sqlite3.Error as e:
        logger.error(f"Erro SQLite: {e}")
        return jsonify({"message": "Erro ao acessar o banco de dados"}), 500


# Ranking de escolas
@app.get('/instituicoes/ranking/<int:ano>')
def ranking_por_ano(ano):
    logger.info(f'GET /instituicoes/ranking/{ano}')

    try:
        limite = request.args.get('limite', default=10, type=int)

        # Validar parâmetros
        if limite < 1 or limite > 100:
            return jsonify({"message": "O limite deve estar entre 1 e 100 registros"}), 400

        with get_connection() as connection:
            cursor = connection.cursor()

            query = '''
                SELECT 
                    *,
                    ROW_NUMBER() OVER (ORDER BY qt_mat_total DESC) as nu_ranking
                FROM microdados_ed_basica 
                WHERE nu_ano_censo = ?
            '''

            parametros = [ano]

            # Adicionar LIMIT
            query += ' LIMIT ?'
            parametros.append(limite)

            cursor.execute(query, parametros)
            ranking = cursor.fetchall()

            if not ranking:
                return jsonify({
                    "message": f"Não foram encontradas instituições para o ano {ano}"
                }), 404

            return jsonify({
                "ano": ano,
                "limite": limite,
                "total_resultados": len(ranking),
                "ranking": ranking
            }), 200

    except sqlite3.Error as e:
        logger.error(f"Erro SQLite: {e}")
        return jsonify({"message": "Erro ao acessar o banco de dados"}), 500

# POST
@app.post('/instituicoes')
def criar_instituicoes():
    logger.info('POST /instituicoes')

    try:
        # Dados vindos da requisição
        instituicao_data = request.get_json()

        # Classe validadora
        instituicaoSchema = InstituicaoEnsinoSchema()

        # load() - Deserialize a data structure to an object defined by this Schema's fields.
        dados_validados = instituicaoSchema.load(instituicao_data)

        # Conexão gerenciada por contextos com with statement
        with get_connection() as connection:
            cursor = connection.cursor()

            insert_statement = """
            INSERT INTO microdados_ed_basica (
                co_uf, no_uf, sg_uf, co_regiao, no_regiao, co_municipio, no_municipio,
                co_entidade, no_entidade, co_mesorregiao, no_mesorregiao, 
                co_microrregiao, no_microrregiao, nu_ano_censo, qt_mat_bas, 
                qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof, qt_mat_eja, 
                qt_mat_esp, qt_mat_zr_na, qt_mat_zr_rur, qt_mat_zr_urb, qt_mat_total
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """

            valores = (
                dados_validados.get('co_uf'),
                dados_validados.get('no_uf'),
                dados_validados.get('sg_uf'),
                dados_validados.get('co_regiao'),
                dados_validados.get('no_regiao'),
                dados_validados.get('co_municipio'),
                dados_validados.get('no_municipio'),
                dados_validados.get('co_entidade'),
                dados_validados.get('no_entidade'),
                dados_validados.get('co_mesorregiao'),
                dados_validados.get('no_mesorregiao'),
                dados_validados.get('co_microrregiao'),
                dados_validados.get('no_microrregiao'),
                dados_validados.get('nu_ano_censo'),
                dados_validados.get('qt_mat_bas'),
                dados_validados.get('qt_mat_inf'),
                dados_validados.get('qt_mat_fund'),
                dados_validados.get('qt_mat_med'),
                dados_validados.get('qt_mat_prof'),
                dados_validados.get('qt_mat_eja'),
                dados_validados.get('qt_mat_esp'),
                dados_validados.get('qt_mat_zr_na'),
                dados_validados.get('qt_mat_zr_rur'),
                dados_validados.get('qt_mat_zr_urb'),
                dados_validados.get('qt_mat_total')
            )

            cursor.execute(insert_statement, valores)
            connection.commit()
            # Com o gerenciamento de contextos e o with statement, a conexão sempre será fechada

            # Obter o ID gerado
            id_gerado = cursor.lastrowid

        # Atualizar os dados com o ID
        instituicao_data.update({"id": id_gerado})

        return instituicao_data, 201

    except ValidationError as err:
        return err.messages, 400
    except sqlite3.Error as e:
        logger.error(f"An SQLite error occurred: {e}")
        return {"mensagem": "Problema na operação com os dados"}, 500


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