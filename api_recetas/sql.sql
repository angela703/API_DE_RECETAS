# ============================================================================
# Script de preparación de la base de datos para "API de Recetas"
#
# Ejecutar con una cuenta administradora de MySQL (por ejemplo root):
#   mysql -u root -p < api_recetas\sql.sql
#
# Antes de ejecutarlo, reemplaza CAMBIAR_PASSWORD_DE_API_RECETAS por la misma
# contraseña que configuraste en la variable PASSWORD del archivo .env.
# No subas este archivo con una contraseña real al repositorio.
# ============================================================================

CREATE DATABASE IF NOT EXISTS `api_recetas`
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- Usuario dedicado de la aplicación (no usar root para Django).
CREATE USER IF NOT EXISTS 'api_recetas_user'@'localhost'
    IDENTIFIED BY 'CAMBIAR_PASSWORD_DE_API_RECETAS';

CREATE USER IF NOT EXISTS 'api_recetas_user'@'127.0.0.1'
    IDENTIFIED BY 'CAMBIAR_PASSWORD_DE_API_RECETAS';

-- Permisos mínimos necesarios para migraciones y operación de Django.
GRANT ALL PRIVILEGES ON `api_recetas`.* TO 'api_recetas_user'@'localhost';
GRANT ALL PRIVILEGES ON `api_recetas`.* TO 'api_recetas_user'@'127.0.0.1';

FLUSH PRIVILEGES;

-- Verificación:
-- SHOW GRANTS FOR 'api_recetas_user'@'localhost';
