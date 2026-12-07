# Testes manuais do CRUD de chamados

**Estudante:** jose Railson Leite da silva
**Ferramenta:** Swagger UI (`http://localhost:5000/apidocs/`)
**Data da execução:** __/12/2026
**Condição inicial:** servidor recém-iniciado (`uv run flask --app app run --host=0.0.0.0 --port=5000`), sem chamados cadastrados e sem edição de código durante a sequência.

Os IDs usados nos passos seguintes foram os retornados pelo cadastro no passo 2.

## Resumo

| Passo | Teste | Esperado | Observado | Resultado |
|-------|-------|----------|-----------|-----------|
| 1 | Listar sem registros | 200 e `[]` | 200 e `[]` | ✅ Sucesso |
| 2 | Cadastrar dois chamados | 201 em ambos, IDs distintos, status `aberto` | 201 / 201, IDs 1 e 2, status `aberto` | ✅ Sucesso |
| 3 | Listar os chamados | 200 com os dois registros | 200 com os chamados 1 e 2 | ✅ Sucesso |
| 4 | Consultar cada chamado pelo ID | 200 e dados correspondentes | 200 / 200 com os dados de cada um | ✅ Sucesso |
| 5 | Atualizar o primeiro chamado | 200, mesmo ID, campos atualizados | 200, ID 1, campos atualizados | ✅ Sucesso |
| 6 | Consultar os dois novamente | 1º atualizado, 2º preservado | 1º atualizado, 2º inalterado | ✅ Sucesso |
| 7 | Excluir o primeiro chamado | 204, sem corpo | 204, sem corpo | ✅ Sucesso |
| 8 | Consultar o chamado excluído | 404 e mensagem JSON | 404 e `{"mensagem": "Chamado não encontrado"}` | ✅ Sucesso |
| 9 | Listar novamente | Apenas o segundo chamado | 200 com apenas o chamado 2 | ✅ Sucesso |
| 10 | Atualizar e excluir ID inexistente | 404 em ambos, sem alterar registros | 404 / 404, lista inalterada | ✅ Sucesso |

## Detalhamento

### Passo 1 — Listar sem registros

- **Operação:** `GET /chamados`
- **Esperado:** status 200 e array vazio.
- **Observado:** status `200`

```json
[]
```

- **Resultado:** ✅ Sucesso

### Passo 2 — Cadastrar dois chamados diferentes

**2.1 Primeiro chamado**

- **Operação:** `POST /chamados`
- **JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

- **Esperado:** status 201, chamado com ID gerado e status `aberto`.
- **Observado:** status `201`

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

- **Resultado:** ✅ Sucesso

**2.2 Segundo chamado**

- **Operação:** `POST /chamados`
- **JSON enviado:**

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta"
}
```

- **Esperado:** status 201, ID diferente do primeiro e status `aberto`.
- **Observado:** status `201`

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

- **Resultado:** ✅ Sucesso (IDs distintos: 1 e 2)

### Passo 3 — Listar os chamados

- **Operação:** `GET /chamados`
- **Esperado:** status 200 com os dois chamados cadastrados.
- **Observado:** status `200`

```json
[
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  },
  {
    "id": 2,
    "titulo": "Computador não liga",
    "descricao": "O computador da recepção não liga após queda de energia.",
    "solicitante": "Bruno",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```

- **Resultado:** ✅ Sucesso

### Passo 4 — Consultar cada chamado pelo ID

**4.1** `GET /chamados/1`

- **Esperado:** status 200 e dados do chamado 1.
- **Observado:** status `200`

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

**4.2** `GET /chamados/2`

- **Esperado:** status 200 e dados do chamado 2.
- **Observado:** status `200`

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

- **Resultado:** ✅ Sucesso

### Passo 5 — Atualizar o primeiro chamado

- **Operação:** `PUT /chamados/1`
- **JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede substituído; aguardando teste.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```

- **Esperado:** status 200, mesmo ID (1) e campos atualizados.
- **Observado:** status `200`

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede substituído; aguardando teste.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

- **Resultado:** ✅ Sucesso (ID preservado; `descricao`, `status` e `prioridade` alterados)

### Passo 6 — Consultar os dois chamados novamente

**6.1** `GET /chamados/1`

- **Esperado:** chamado 1 com os dados atualizados.
- **Observado:** status `200`

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede substituído; aguardando teste.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

**6.2** `GET /chamados/2`

- **Esperado:** chamado 2 inalterado.
- **Observado:** status `200`

```json
{
  "id": 2,
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não liga após queda de energia.",
  "solicitante": "Bruno",
  "prioridade": "alta",
  "status": "aberto"
}
```

- **Resultado:** ✅ Sucesso

### Passo 7 — Excluir o primeiro chamado

- **Operação:** `DELETE /chamados/1`
- **Esperado:** status 204, sem corpo.
- **Observado:** status `204`, corpo vazio.
- **Resultado:** ✅ Sucesso

### Passo 8 — Consultar o chamado excluído

- **Operação:** `GET /chamados/1`
- **Esperado:** status 404 e mensagem JSON.
- **Observado:** status `404`

```json
{
  "mensagem": "Chamado não encontrado"
}
```

- **Resultado:** ✅ Sucesso

### Passo 9 — Listar novamente

- **Operação:** `GET /chamados`
- **Esperado:** apenas o segundo chamado.
- **Observado:** status `200`

```json
[
  {
    "id": 2,
    "titulo": "Computador não liga",
    "descricao": "O computador da recepção não liga após queda de energia.",
    "solicitante": "Bruno",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```

- **Resultado:** ✅ Sucesso

### Passo 10 — Atualizar e excluir um ID inexistente

**10.1** `PUT /chamados/999`

- **JSON enviado:**

```json
{
  "titulo": "Teste",
  "descricao": "Chamado inexistente",
  "solicitante": "Teste",
  "status": "fechado",
  "prioridade": "baixa"
}
```

- **Esperado:** status 404, sem criar chamado.
- **Observado:** status `404`

```json
{
  "mensagem": "Chamado não encontrado"
}
```

**10.2** `DELETE /chamados/999`

- **Esperado:** status 404.
- **Observado:** status `404`

```json
{
  "mensagem": "Chamado não encontrado"
}
```

**10.3 Conferência:** `GET /chamados` retornou `200` com apenas o chamado 2, igual ao passo 9. Nenhum chamado foi criado nem alterado.

- **Resultado:** ✅ Sucesso

## Falhas encontradas

Nenhuma falha foi encontrada durante a execução do roteiro.
