# KRISKO AI Assistant

Assistente de perguntas e respostas sobre documentos, com execução local e arquitetura RAG (geração aumentada por recuperação), utilizando FastAPI, PostgreSQL/pgvector, MiniLM multilíngue e Ollama (Qwen 2.5 3B).

## Início rápido

Instale o Docker com Compose v2 e execute:

```bash
docker compose up --build
```

Na primeira inicialização, os pesos dos modelos serão baixados, o que pode levar alguns minutos. Reserve vários GB de armazenamento e memória.

- Aplicação web: http://localhost:3000
- Documentação interativa da API: http://localhost:8000/docs

## Exemplo de utilização

1. Envie uma requisição POST para `/documents` com `{"title":"Política de devolução","text":"Os clientes podem devolver produtos em até 30 dias."}`.
2. Envie uma requisição POST para `/documents/{id}/index`, utilizando o identificador retornado.
3. Envie uma requisição POST para `/search` com `{"query":"Prazo de devolução?"}`.
4. Envie uma requisição POST para `/ask` com `{"question":"Qual é o prazo de devolução?"}`.

## Arquitetura

```mermaid
flowchart LR
    UI[Interface web React] --> API[FastAPI]
    API --> E[Embeddings MiniLM]
    E --> DB[(PostgreSQL + pgvector)]
    DB --> API
    API --> G[Filtragem de evidências]
    G --> L[Ollama / Qwen]
    L --> V[Validação de citações]
    V --> UI
```

## Testes

Instale as dependências de `requirements-dev.txt` em um ambiente virtual Python 3.12 e execute `python -m pytest -q`. Os testes unitários simulam a geração de respostas e não comprovam, isoladamente, a qualidade do modelo real.

## Limitações

A aplicação é destinada ao desenvolvimento local, com acesso restrito ao localhost. Há proteção opcional por chave de API para clientes da API; a demonstração no navegador não implementa login. Não há isolamento entre usuários. Utilize apenas documentos sintéticos.

Os identificadores das citações são validados, mas não há garantia de que as fontes sustentem todas as afirmações geradas. O limite de similaridade é uma heurística ainda não calibrada. O benchmark inicial com o modelo real foi aprovado, mas avaliações mais abrangentes e o reforço da segurança para produção continuam pendentes.

## Resultados mensurados do MVP

[Avaliação com o modelo real](https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50438609451) e [integração contínua (CI)](https://github.com/GkDoK/krisko-ai-assistant/actions/runs/50438609449), commit `9f01a0410781cc1f9c57752df5ca873f43141935`:

| Métrica | Resultado |
| --- | --- |
| Taxa de aprovação factual por heurística | 9/9 (100%) |
| Recall@5 | 5/5 (100%) |
| Latência média de resposta ponta a ponta | 4.413 ms |
| Tarefas de integração contínua | 4/4 aprovadas |

A avaliação utiliza cinco documentos sintéticos e nove perguntas, incluindo recuperação entre idiomas, abstenção quando não há evidências e tentativas explícitas de manipulação de instruções (prompt injection).

Esses resultados não representam garantias de precisão ou segurança em produção. Uma pergunta em português recebeu uma resposta factual em inglês; a aderência ao idioma é avaliada apenas para diagnóstico. A latência inclui abstenções rápidas e depende do hardware do ambiente de execução e do aquecimento do modelo.

Para reproduzir a avaliação, utilize um ambiente Docker Compose novo e descartável e execute `python3 evaluation/run.py --fresh-database`. Não execute o benchmark de ingestão em um banco que contenha documentos reais de usuários. Consulte as [notas de validação](docs/validation.md) para conhecer o histórico de falhas e correções.
