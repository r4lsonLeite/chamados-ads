from flasgger import Swagger
from flask import Flask, request

app = Flask(__name__)
app.json.ensure_ascii = False  # mantém acentos legíveis no JSON

# armazenamento em memória.
chamados = []
proximo_id = 1


def buscar_chamado(id):
    """Retorna o chamado com o ID informado ou None se não existir."""
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado
    return None


def chamado_nao_encontrado():
    return {"mensagem": "Chamado não encontrado"}, 404


@app.get("/")
def inicio():
    """
    Verifica se a API está em funcionamento.
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento.
        schema:
          $ref: '#/definitions/Mensagem'
        examples:
          application/json:
            mensagem: API de chamados em funcionamento
    """
    return {"mensagem": "API de chamados em funcionamento"}, 200


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastra um novo chamado.
    O ID é gerado automaticamente e o status inicial é sempre "aberto".
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        description: Dados do chamado a ser cadastrado.
        schema:
          $ref: '#/definitions/ChamadoEntrada'
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        schema:
          $ref: '#/definitions/Chamado'
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados.
    Retorna um array vazio quando não há chamados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados (pode ser vazia).
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return chamados, 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    """
    Consulta um chamado pelo seu ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado.
    responses:
      200:
        description: Chamado encontrado.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_chamado(id)
    if chamado is None:
        return chamado_nao_encontrado()

    return chamado, 200


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """
    Atualiza os campos editáveis de um chamado existente.
    O ID é preservado. A operação não cria chamados novos.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser atualizado.
      - name: body
        in: body
        required: true
        description: Novos dados do chamado.
        schema:
          $ref: '#/definitions/ChamadoAtualizacao'
    responses:
      200:
        description: Chamado atualizado com sucesso.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_chamado(id)
    if chamado is None:
        return chamado_nao_encontrado()

    dados = request.get_json()

    chamado["titulo"] = dados["titulo"]
    chamado["descricao"] = dados["descricao"]
    chamado["solicitante"] = dados["solicitante"]
    chamado["status"] = dados["status"]
    chamado["prioridade"] = dados["prioridade"]

    return chamado, 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """
    Exclui um chamado pelo seu ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser excluído.
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo na resposta).
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Mensagem'
    """
    chamado = buscar_chamado(id)
    if chamado is None:
        return chamado_nao_encontrado()

    chamados.remove(chamado)

    return "", 204
