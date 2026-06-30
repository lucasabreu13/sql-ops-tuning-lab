# SQL Ops Tuning Lab

Laboratorio para analisar metricas de consultas SQL e sugerir acoes de tuning operacional.

Lucas Abreu Pedro criou este projeto para demonstrar banco de dados, SQL Server/MySQL/PostgreSQL, otimizacao de processos, leitura de JSON, automacao com Python e documentacao tecnica.

## O que o projeto demonstra

- Analise de consultas por tempo medio, leituras logicas e frequencia.
- Sugestao de indices a partir de filtros recorrentes.
- Classificacao de risco operacional.
- Geracao de relatorio JSON.
- Exemplos de scripts SQL para manutencao.
- Testes com Pytest.

## Como executar

```bash
python -m sql_ops_tuning.cli --input examples/query-metrics.json --output tuning-report.json
python -m pytest
```

## Cenario de portfolio

O projeto representa uma atividade comum em sistemas corporativos: encontrar gargalos, documentar evidencias e propor melhorias que reduzem lentidao em ERP, e-commerce e APIs.
