-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1:3306
-- Tiempo de generación: 27-11-2026 a las 21:21:45
-- Versión del servidor: 8.4.7
-- Versión de PHP: 8.3.28

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `api_recetas`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_recetas_categoria`
--

DROP TABLE IF EXISTS `api_recetas_categoria`;
CREATE TABLE IF NOT EXISTS `api_recetas_categoria` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `api_recetas_categoria`
--

INSERT INTO `api_recetas_categoria` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Desayunos', 'Preparaciones para comenzar el día.'),
(2, 'Almuerzos', 'Platos principales y comidas de mediodía.'),
(3, 'Sopas', 'Sopas y preparaciones calientes.'),
(4, 'Postres', 'Preparaciones dulces para compartir.');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_recetas_historialreceta`
--

DROP TABLE IF EXISTS `api_recetas_historialreceta`;
CREATE TABLE IF NOT EXISTS `api_recetas_historialreceta` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `accion` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `fecha` datetime(6) NOT NULL,
  `usuario_id` int DEFAULT NULL,
  `receta_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `api_recetas_historialreceta_usuario_id_0e2180c2` (`usuario_id`),
  KEY `api_recetas_historialreceta_receta_id_4ecba886` (`receta_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `api_recetas_historialreceta`
--

INSERT INTO `api_recetas_historialreceta` (`id`, `accion`, `descripcion`, `fecha`, `usuario_id`, `receta_id`) VALUES
(1, 'Creación', 'Se creó la receta de arroz con verduras.', '2026-10-08 12:00:00.000000', 6, 1),
(2, 'Publicación', 'La receta se publicó para que esté disponible.', '2026-10-08 12:30:00.000000', 1, 1),
(3, 'Creación', 'Se creó un borrador de sopa de tomate.', '2026-10-08 13:00:00.000000', 1, 3),
(4, 'Creación', 'Se creo borrador de huevos revueltos', '2026-10-08 16:52:01.876741', 4, 5),
(6, 'Creación', 'Se registra la creación inicial de la receta Ramen casero shoyu con sus instrucciones paso a paso, tiempo de preparación de 35 minutos y rendimiento para 2 porciones.', '2026-11-26 23:49:52.852200', 6, 7);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_recetas_ingrediente`
--

DROP TABLE IF EXISTS `api_recetas_ingrediente`;
CREATE TABLE IF NOT EXISTS `api_recetas_ingrediente` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`)
) ENGINE=MyISAM AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `api_recetas_ingrediente`
--

INSERT INTO `api_recetas_ingrediente` (`id`, `nombre`) VALUES
(1, 'Tomate'),
(2, 'Cebolla'),
(3, 'Ajo'),
(4, 'Papa'),
(5, 'Zanahoria'),
(6, 'Arroz'),
(7, 'Harina'),
(8, 'Huevo'),
(9, 'Leche'),
(10, 'Queso'),
(12, 'Fideos para ramen / fideos chinos');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_recetas_receta`
--

DROP TABLE IF EXISTS `api_recetas_receta`;
CREATE TABLE IF NOT EXISTS `api_recetas_receta` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `nombre` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `descripcion` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `instrucciones` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `tiempo_preparacion` int UNSIGNED NOT NULL,
  `porciones` int UNSIGNED NOT NULL,
  `estado` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `fecha_creacion` datetime(6) NOT NULL,
  `fecha_actualizacion` datetime(6) NOT NULL,
  `categoria_id` bigint NOT NULL,
  `creador_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `api_recetas_receta_categoria_id_3e519b49` (`categoria_id`),
  KEY `api_recetas_receta_creador_id_976e3ce0` (`creador_id`)
) ;

--
-- Volcado de datos para la tabla `api_recetas_receta`
--

INSERT INTO `api_recetas_receta` (`id`, `nombre`, `descripcion`, `instrucciones`, `tiempo_preparacion`, `porciones`, `estado`, `fecha_creacion`, `fecha_actualizacion`, `categoria_id`, `creador_id`) VALUES
(1, 'Arroz con verduras', 'Arroz sencillo con verduras salteadas.', 'Cocina el arroz. Sofríe la cebolla y la zanahoria picadas, incorpora el arroz cocido y mezcla. Ajusta la sal antes de servir.', 35, 4, 'PUBLICADA', '2026-10-08 12:00:00.000000', '2026-10-08 12:00:00.000000', 2, 1),
(2, 'Tortilla de papa', 'Tortilla casera de papa, huevo y cebolla.', 'Hierve las papas hasta que estén tiernas y córtalas. Sofríe la cebolla, mezcla con los huevos batidos y las papas, y cocina en una sartén hasta que cuaje por ambos lados.', 45, 4, 'PUBLICADA', '2026-10-08 12:00:00.000000', '2026-10-08 12:00:00.000000', 1, 1),
(3, 'Sopa de tomate', 'Sopa caliente de tomate con cebolla y ajo.', 'Sofríe la cebolla y el ajo picados. Agrega los tomates y agua, cocina hasta que estén blandos y procesa hasta obtener una sopa homogénea.', 30, 4, 'BORRADOR', '2026-10-08 12:00:00.000000', '2026-10-08 12:00:00.000000', 3, 1),
(4, 'Panqueques', 'Panqueques suaves preparados con leche, huevo y harina.', 'Bate la harina, el huevo y la leche hasta integrar. Vierte porciones de la mezcla en una sartén caliente y cocina ambos lados hasta dorar.', 20, 6, 'PUBLICADA', '2026-10-08 12:00:00.000000', '2026-10-08 12:00:00.000000', 4, 1),
(5, 'Huevos revueltos', 'Huevos revueltos preparados de forma sencilla y rápida.', 'Batir los huevos, calentarlos en una sartén y revolver hasta que estén cocidos.', 10, 2, 'PUBLICADA', '2026-10-08 16:45:43.159584', '2026-10-08 16:48:17.579068', 1, 4),
(7, 'Ramen casero shoyu', 'Caldo aromático y reconfortante a base de salsa de soya, ajo y jengibre, servido con fideos, proteína, huevo y vegetales frescos.', 'Preparar el caldo calentando el fondo o agua con ajo picado, jengibre en láminas y salsa de soya (shoyu) a fuego medio durante 15 a 20 minutos sin que hierva con fuerza, ajustando sal o toque de mirin al gusto.\r\n\r\nCocer los fideos en una olla aparte según el tiempo indicado en el paquete; escurrir y reservar.\r\n\r\nCocer los huevos (idealmente 6 a 7 minutos para yema cremosa), pasar por agua fría, pelar y cortar por la mitad.\r\n\r\nDorar o saltear la proteína elegida (pollo, cerdo o tofu) en una sartén y picar el cebollín.\r\n\r\nServir los fideos en un bol hondo, cubrir con el caldo caliente y acomodar encima la proteína, el huevo y el cebollín.', 35, 2, 'PUBLICADA', '2026-11-26 22:43:53.535698', '2026-11-26 22:43:53.535754', 3, 6);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `api_recetas_recetaingrediente`
--

DROP TABLE IF EXISTS `api_recetas_recetaingrediente`;
CREATE TABLE IF NOT EXISTS `api_recetas_recetaingrediente` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `cantidad` decimal(8,2) NOT NULL,
  `unidad` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `ingrediente_id` bigint NOT NULL,
  `receta_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `api_recetas_recetaingred_receta_id_ingrediente_id_b33d49f5_uniq` (`receta_id`,`ingrediente_id`),
  KEY `api_recetas_recetaingrediente_ingrediente_id_89f0e4af` (`ingrediente_id`),
  KEY `api_recetas_recetaingrediente_receta_id_5cdc1e0b` (`receta_id`)
) ENGINE=MyISAM AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `api_recetas_recetaingrediente`
--

INSERT INTO `api_recetas_recetaingrediente` (`id`, `cantidad`, `unidad`, `ingrediente_id`, `receta_id`) VALUES
(1, 2.00, 'tazas', 6, 1),
(2, 1.00, 'unidad', 5, 1),
(3, 0.50, 'unidad', 2, 1),
(4, 4.00, 'unidades', 4, 2),
(5, 4.00, 'unidades', 8, 2),
(6, 1.00, 'unidad', 2, 2),
(7, 6.00, 'unidades', 1, 3),
(8, 1.00, 'unidad', 2, 3),
(9, 2.00, 'dientes', 3, 3),
(10, 2.00, 'tazas', 7, 4),
(11, 1.00, 'unidad', 8, 4),
(12, 1.50, 'tazas', 9, 4),
(14, 0.03, 'unidad', 8, 5),
(15, 2.00, 'unidad', 8, 7),
(16, 200.00, 'gramos', 12, 7);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM AUTO_INCREMENT=45 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add categoria', 1, 'add_categoria'),
(2, 'Can change categoria', 1, 'change_categoria'),
(3, 'Can delete categoria', 1, 'delete_categoria'),
(4, 'Can view categoria', 1, 'view_categoria'),
(5, 'Can add ingrediente', 3, 'add_ingrediente'),
(6, 'Can change ingrediente', 3, 'change_ingrediente'),
(7, 'Can delete ingrediente', 3, 'delete_ingrediente'),
(8, 'Can view ingrediente', 3, 'view_ingrediente'),
(9, 'Can add receta', 4, 'add_receta'),
(10, 'Can change receta', 4, 'change_receta'),
(11, 'Can delete receta', 4, 'delete_receta'),
(12, 'Can view receta', 4, 'view_receta'),
(13, 'Can add historial receta', 2, 'add_historialreceta'),
(14, 'Can change historial receta', 2, 'change_historialreceta'),
(15, 'Can delete historial receta', 2, 'delete_historialreceta'),
(16, 'Can view historial receta', 2, 'view_historialreceta'),
(17, 'Can add receta ingrediente', 5, 'add_recetaingrediente'),
(18, 'Can change receta ingrediente', 5, 'change_recetaingrediente'),
(19, 'Can delete receta ingrediente', 5, 'delete_recetaingrediente'),
(20, 'Can view receta ingrediente', 5, 'view_recetaingrediente'),
(21, 'Can add log entry', 6, 'add_logentry'),
(22, 'Can change log entry', 6, 'change_logentry'),
(23, 'Can delete log entry', 6, 'delete_logentry'),
(24, 'Can view log entry', 6, 'view_logentry'),
(25, 'Can add permission', 8, 'add_permission'),
(26, 'Can change permission', 8, 'change_permission'),
(27, 'Can delete permission', 8, 'delete_permission'),
(28, 'Can view permission', 8, 'view_permission'),
(29, 'Can add group', 7, 'add_group'),
(30, 'Can change group', 7, 'change_group'),
(31, 'Can delete group', 7, 'delete_group'),
(32, 'Can view group', 7, 'view_group'),
(33, 'Can add user', 9, 'add_user'),
(34, 'Can change user', 9, 'change_user'),
(35, 'Can delete user', 9, 'delete_user'),
(36, 'Can view user', 9, 'view_user'),
(37, 'Can add content type', 10, 'add_contenttype'),
(38, 'Can change content type', 10, 'change_contenttype'),
(39, 'Can delete content type', 10, 'delete_contenttype'),
(40, 'Can view content type', 10, 'view_contenttype'),
(41, 'Can add session', 11, 'add_session'),
(42, 'Can change session', 11, 'change_session'),
(43, 'Can delete session', 11, 'delete_session'),
(44, 'Can view session', 11, 'view_session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, '!', NULL, 0, 'demo_recetas', 'Usuario', 'Demo', 'demo@example.com', 0, 1, '2026-10-08 12:00:00.000000'),
(5, 'pbkdf2_sha256$1500000$Dn1fQP8ZcnDJYhZ1usLYf1$oxUtm3BFYSY42N1ZrMxT9N7a5B5jIziDsuGXLx3Jc94=', NULL, 0, 'verify_a6fbd9a08c', '', '', '', 0, 1, '2026-10-23 08:46:54.236399'),
(2, 'pbkdf2_sha256$1500000$X4AmNdG2bAnnUHzxDegv2r$JceiKaCo9NOVN1eb91H0SsKP9l+9jcpBKIWllEgTjzU=', NULL, 1, 'ben', '', '', 'ben12@gmail.com', 1, 1, '2026-10-01 19:11:52.695617'),
(3, 'pbkdf2_sha256$1500000$VYInroJaiyBorBnyP5C4tP$XtjcBU4NmDdtff41QUglW2TKB20YsaoqhY/UXHq4A2E=', NULL, 1, 'test', '', '', 'test@gmail.com', 1, 1, '2026-10-01 16:13:04.523334'),
(4, 'pbkdf2_sha256$1500000$IbDSnStCjYN45y87PF0i6q$KLVlKANs59bTLfaQ0ftvMTDT1uy+xcgorL+C61ldd34=', '2026-10-02 18:31:13.241787', 1, 'constanza', '', '', '', 1, 1, '2026-10-02 18:30:38.922265'),
(6, 'pbkdf2_sha256$1500000$dn0joJ7fdrwi4SXLFcE0gF$Xx2ykgCWNVn/fU93e8A+i6cTGzP7G739YDPxe2qiiIg=', '2026-11-27 17:46:59.634363', 0, 'angela', '', '', '', 0, 1, '2026-11-26 18:58:42.568532');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_unicode_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'api_recetas', 'categoria'),
(2, 'api_recetas', 'historialreceta'),
(3, 'api_recetas', 'ingrediente'),
(4, 'api_recetas', 'receta'),
(5, 'api_recetas', 'recetaingrediente'),
(6, 'admin', 'logentry'),
(7, 'auth', 'group'),
(8, 'auth', 'permission'),
(9, 'auth', 'user'),
(10, 'contenttypes', 'contenttype'),
(11, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-10-01 14:30:00.199130'),
(2, 'auth', '0001_initial', '2026-10-01 14:30:00.798254'),
(3, 'admin', '0001_initial', '2026-10-01 14:30:01.005739'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-10-01 14:30:01.013498'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-10-01 14:30:01.021461'),
(6, 'api_recetas', '0001_initial', '2026-10-01 14:30:01.701472'),
(7, 'contenttypes', '0002_remove_content_type_name', '2026-10-01 14:30:01.813140'),
(8, 'auth', '0002_alter_permission_name_max_length', '2026-10-01 14:30:01.859545'),
(9, 'auth', '0003_alter_user_email_max_length', '2026-10-01 14:30:01.912165'),
(10, 'auth', '0004_alter_user_username_opts', '2026-10-01 14:30:01.920630'),
(11, 'auth', '0005_alter_user_last_login_null', '2026-10-01 14:30:01.974933'),
(12, 'auth', '0006_require_contenttypes_0002', '2026-10-01 14:30:01.977336'),
(13, 'auth', '0007_alter_validators_add_error_messages', '2026-10-01 14:30:01.987095'),
(14, 'auth', '0008_alter_user_username_max_length', '2026-10-01 14:30:02.032780'),
(15, 'auth', '0009_alter_user_last_name_max_length', '2026-10-01 14:30:02.066881'),
(16, 'auth', '0010_alter_group_name_max_length', '2026-10-01 14:30:02.114073'),
(17, 'auth', '0011_update_proxy_permissions', '2026-10-01 14:30:02.122098'),
(18, 'auth', '0012_alter_user_first_name_max_length', '2026-10-01 14:30:02.165141'),
(19, 'sessions', '0001_initial', '2026-10-01 14:30:02.210804');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('fwj7ikiqnb3vpiwfbwnyi4vssj15mhbz', '.eJxVjEEOwiAQAP-yZ0OABVp69O4bCAuLVA1NSnsy_t006UGvM5N5Q4j7VsPeeQ1zhgkMXH4ZxfTkdoj8iO2-iLS0bZ1JHIk4bRe3JfPrerZ_gxp7hQmc9eTI2SFTMpYLe9ZaKqlHo4jRK3SDJcdSojeUFeIosyIqaCSSL_D5As9JNzk:1xCkqX:3IZ7o6YML5JOEhyg15S7l3wNU56vXODg4CVw0-SqVgw', '2026-10-16 18:31:13.247366'),
('l10slmixpu7csxo47iqouegzrwq4mxxs', '.eJxVjEEOwiAQAP-yZ0PotlDo0btvICy7laqBpLQn499Nkx70OjOZN4S4bznsTdawMExg4fLLKKanlEPwI5Z7VamWbV1IHYk6bVO3yvK6nu3fIMeWYYLOJkKxnhL70Whm8Y6R_KwNYY9xps6bXmvGwQwsHo3D5CwySkKWET5f8bk4CQ:1xX2qR:DB-CceynUnjt8NOnmuRf6hp2LtlG5N1-LFn5mxbWs3k', '2026-12-11 17:46:59.636287');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
