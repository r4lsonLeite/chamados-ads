from flask import Flask, request

app = Flask(__name__)
app.json.ensure_ascii = False  # mantém acentos legíveis no JSON

# Armazenamento em memória: os dados são perdidos ao reiniciar o servidor.
chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    return {"mensagem": "API de chamados em funcionamento"}, 200


@app.post("/chamados")
def cadastrar_chamado():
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
    return chamados, 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404
