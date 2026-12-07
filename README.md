# chamados-ads

API de chamados de suporte desenvolvida com Flask.

## Estudante

**Nome completo:** jose Railson Leite da silva

## Objetivo do projeto

API de chamados de suporte com Flask, usando o `uv` para gerenciar o ambiente e as dependências.

- **Semana 01:** rota inicial `GET /`, que confirma que o serviço está em funcionamento.
- **Semana 02:** cadastro, listagem e consulta de chamados por identificador.
- **Semana 03:** CRUD completo (atualização e exclusão), documentação com Flasgger (Swagger 2.0) e testes manuais registrados em [`TESTES.md`](TESTES.md).

Os dados ficam em memória , então são perdidos quando o servidor é reiniciado.

## Requisitos

- [uv](https://docs.astral.sh/uv/) instalado
- Python 3.14 (o `uv` baixa automaticamente, se necessário)

## Instalação das dependências

Na raiz do repositório, execute:

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas no `uv.lock` .

## Execução da aplicação

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação ficará disponível em `http://localhost:5000`. No GitHub Codespaces, abra a porta 5000 pela aba **Portas/Ports**.

## Documentação da API (Swagger)

Com a aplicação em execução:

| Recurso | Endereço |
|---------|----------|
| Swagger UI (documentação interativa) | `http://localhost:5000/apidocs/` |
| Especificação OpenAPI/Swagger 2.0 (JSON) | `http://localhost:5000/apispec_1.json` |

Na Swagger UI, abra uma operação, clique em **Try it out**, preencha os parâmetros e clique em **Execute** para testar.

## Endpoints

Todas as respostas são em JSON (`Content-Type: application/json`), exceto o `DELETE` bem-sucedido, que retorna 204 sem corpo.

| Método | Rota             | Descrição                         | Sucesso | Erro |
|--------|------------------|-----------------------------------|---------|------|
| GET    | `/`              | Verifica se a API está no ar      | 200     | —    |
| POST   | `/chamados`      | Cadastra um novo chamado          | 201     | —    |
| GET    | `/chamados`      | Lista todos os chamados           | 200     | —    |
| GET    | `/chamados/{id}` | Consulta um chamado pelo `id`     | 200     | 404  |
| PUT    | `/chamados/{id}` | Atualiza um chamado               | 200     | 404  |
| DELETE | `/chamados/{id}` | Exclui um chamado                 | 204     | 404  |

### `GET /`

```bash
curl -i http://localhost:5000/
```

Resposta (`200 OK`):

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### `POST /chamados` — exemplo de cadastro

O corpo deve ter os campos `titulo`, `descricao`, `solicitante` e `prioridade`. A API gera o `id` e define o `status` inicial como `aberto`.

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

Resposta (`201 Created`):

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

> No PowerShell do Windows, use `curl.exe` em vez de `curl`, ou faça o teste pela extensão Thunder Client/Postman.

### `GET /chamados`

```bash
curl -i http://localhost:5000/chamados
```

Resposta (`200 OK`): um array com todos os chamados cadastrados. Sem chamados, retorna:

```json
[]
```

### `GET /chamados/{id}`

```bash
curl -i http://localhost:5000/chamados/1
```

- Se o chamado existir: `200 OK` com os dados do chamado.
- Se não existir: `404 Not Found` com:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

### `PUT /chamados/{id}`

Atualiza os campos `titulo`, `descricao`, `solicitante`, `status` e `prioridade`. O `id` é preservado, e a operação não cria chamados novos.

```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "Cabo de rede substituído; aguardando teste.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }'
```

- Se o chamado existir: `200 OK` com o chamado atualizado.
- Se não existir: `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.

### `DELETE /chamados/{id}`

```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

- Se o chamado existir: `204 No Content`, sem corpo.
- Se não existir: `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`.

## Testes

O roteiro de testes manuais executado pela Swagger UI e os resultados estão em [`TESTES.md`](TESTES.md).
