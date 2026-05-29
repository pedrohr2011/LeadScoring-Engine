# LeadScoring Engine

LeadScoring Engine e um nucleo explicavel, pronto para API, para priorizacao de leads em CRM.

## Problema

Times comerciais recebem leads de varios canais, mas nem sempre tem um criterio claro para decidir quem deve ser contatado primeiro. Este projeto transforma criterios de negocio em regras transparentes de score e acoes recomendadas.

## Fluxo de Demonstracao

```bash
python -m lead_scoring.cli examples/leads.csv
```

Saida de exemplo:

```text
ana@example.com,100,hot,call_now
```

## Arquitetura

- `models.py` valida entradas de lead e saidas de score.
- `scoring.py` contem regras de negocio explicaveis.
- `batch.py` pontua arquivos CSV para fluxos operacionais.
- `cli.py` expoe o fluxo em lote.

## Stack

Python 3.14, biblioteca padrao, unittest, fixtures CSV e estrutura pronta para FastAPI ou integracao via webhook com CRM.

## Como Rodar

```bash
cd LeadScoring-Engine
python -m unittest discover -s tests -v
```

## O Que Este Projeto Demonstra

- Traducao de regras de negocio em codigo
- Score explicavel para operacoes comerciais
- Validacao de entradas
- Processamento de dados em lote
- Pensamento de automacao para CRM

## Roadmap

- Adicionar endpoints FastAPI.
- Adicionar simulacao de webhook de CRM.
- Adicionar pesos configuraveis.
- Adicionar relatorios historicos de score.

Veja tambem: [README em ingles](README.md).
