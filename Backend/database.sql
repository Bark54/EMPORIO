-- Script de creación de base de datos PostgreSQL para EMPORIO
-- Ejecutar como usuario postgres o con permisos de superusuario

-- Crear base de datos
CREATE DATABASE emporio_db
    WITH 
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'es_MX.UTF-8'
    LC_CTYPE = 'es_MX.UTF-8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Comentario en la base de datos
COMMENT ON DATABASE emporio_db IS 'Base de datos para el sistema EMPORIO - Gestión de empleados, pedidos y producción';

-- Conectar a la base de datos
\c emporio_db

-- Crear extensiones útiles
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm"; -- Para búsquedas de texto mejoradas

-- Nota: Las tablas se crearán automáticamente mediante las migraciones de Django
-- Este script solo crea la base de datos y las extensiones necesarias

