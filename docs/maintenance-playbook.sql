-- SQL Ops Tuning Lab - exemplos de manutencao

-- SQL Server
-- EXEC sp_updatestats;

-- PostgreSQL
-- VACUUM ANALYZE orders;

-- MySQL
-- ANALYZE TABLE orders;

-- Exemplo de indice sugerido pelo laboratorio:
-- CREATE INDEX ix_orders_status_created_at ON orders (status, created_at);
