# Arquitetura

O LeadScoring Engine separa validacao, pontuacao e processamento em lote.

1. `Lead` valida os dados minimos para uma decisao de CRM.
2. `score_lead` aplica regras transparentes e gera explicacoes.
3. `score_csv` executa a mesma regra sobre exports CSV operacionais.

## Fronteiras

- Models validam o formato dos dados.
- Scoring controla regras de negocio.
- Batch controla ingestao de arquivos.
- CLI controla apresentacao.

## Tratamento de Falhas

Leads invalidos falham cedo com mensagens explicitas. As explicacoes do score deixam claro por que um lead foi marcado como hot, warm ou cold.
