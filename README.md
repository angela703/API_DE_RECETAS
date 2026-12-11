# API de Recetas

Aplicación web y API REST para administrar categorías, ingredientes, recetas, las relaciones receta-ingrediente y el historial de cambios. Está desarrollada con Django y Django REST Framework, usa sesiones de Django para la interfaz HTML, permisos por grupos y una base de datos MySQL.

Este repositorio reúne el trabajo acumulativo de las evaluaciones del curso de Programación Backend e incorpora la autenticación, el control de permisos y la documentación de API solicitados en la Evaluación N.° 4.

## Tecnologías

- Python
- Django 6.1
- Django REST Framework
- MySQL y `mysqlclient`
- `python-decouple` para leer la configuración desde `.env`
- `drf-yasg` para Swagger UI y ReDoc

Las versiones exactas están fijadas en `requirements.txt`.

## Estructura principal

```text
.
├── api_recetas/
│   ├── migrations/           # Incluye 0002_grupos_y_permisos.py
│   ├── templates/            # Plantillas HTML
│   ├── forms.py
│   ├── models.py
│   ├── serializer.py
│   ├── views.py              # Vistas web protegidas y ViewSets de la API
│   ├── urls.py               # Rutas web y router de la API
│   ├── tests.py              # Pruebas funcionales y de permisos
│   └── sql.sql               # Creación de la BD, usuario MySQL y permisos
├── motor_django/
│   ├── settings.py           # Configuración leída desde .env
│   ├── test_settings.py      # SQLite en memoria para pruebas
│   └── urls.py               # Admin, login/logout, Swagger y ReDoc
├── static/                   # Archivos estáticos
├── api_recetas.sql           # Volcado de datos de ejemplo (opcional)
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Requisitos

- Windows 10/11, Linux o macOS
- Python compatible con la versión de Django indicada en `requirements.txt`
- MySQL Server accesible desde el equipo
- Git (opcional)

## Instalación

Desde PowerShell, en la carpeta del proyecto:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno, usa directamente `.\venv\Scripts\python.exe` y `.\venv\Scripts\pip.exe`.

## Configuración de `.env`

Crea el archivo local a partir de la plantilla:

```powershell
Copy-Item .env.example .env
```

Genera una `SECRET_KEY` nueva:

```powershell
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Edita `.env` y completa los valores:

```dotenv
SECRET_KEY=UNA_CLAVE_SECRETA_GENERADA
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,[::1]

NAME=api_recetas
HOST=localhost
PORT=3306
USER=api_recetas_user
PASSWORD=LA_MISMA_PASSWORD_CONFIGURADA_EN_MYSQL
```

Reglas importantes:

- `SECRET_KEY` no tiene valor por defecto en `settings.py`; si falta, Django no inicia.
- `PASSWORD` debe coincidir exactamente con la contraseña del usuario MySQL.
- `.env` está excluido por `.gitignore`. Nunca lo subas al repositorio.
- `.env.example` solo contiene marcadores, no credenciales reales.

## Base de datos MySQL y permisos SQL

El script `api_recetas/sql.sql`:

1. crea la base `api_recetas` con `utf8mb4`;
2. crea el usuario `api_recetas_user` para `localhost` y `127.0.0.1`;
3. concede permisos sobre la base de la aplicación;
4. ejecuta `FLUSH PRIVILEGES`.

Antes de ejecutarlo, reemplaza `CAMBIAR_PASSWORD_DE_API_RECETAS` por la misma contraseña definida en `PASSWORD` dentro de `.env`. Ejecútalo con una cuenta administradora de MySQL:

```cmd
mysql -u root -p < api_recetas\sql.sql
```

La aplicación se conecta como `api_recetas_user`, no como `root`. La cuenta administradora se usa solo para preparar la base y los permisos.

`CREATE USER IF NOT EXISTS` no cambia la contraseña de una cuenta que ya exista. Si el usuario ya estaba creado y su contraseña no coincide con `.env`, actualízala desde MySQL:

```sql
ALTER USER 'api_recetas_user'@'localhost' IDENTIFIED BY 'LA_MISMA_PASSWORD_DE_ENV';
ALTER USER 'api_recetas_user'@'127.0.0.1' IDENTIFIED BY 'LA_MISMA_PASSWORD_DE_ENV';
FLUSH PRIVILEGES;
```

Verificación opcional:

```sql
SHOW GRANTS FOR 'api_recetas_user'@'localhost';
```

El archivo `api_recetas.sql` de la raíz es un volcado de datos de ejemplo exportado desde phpMyAdmin. No es necesario para una instalación nueva; las tablas se crean con las migraciones de Django.

## Migraciones, grupos y superusuario

Con `.env` configurado y la base creada:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

La migración `api_recetas.0002_grupos_y_permisos` crea automáticamente los grupos y sus permisos. No es necesario crearlos a mano.

Comprobaciones útiles:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations api_recetas
```

## Iniciar el servidor

```powershell
python manage.py runserver
```

- Inicio: `http://127.0.0.1:8000/`
- Administración Django: `http://127.0.0.1:8000/admin/`
- Swagger UI: `http://127.0.0.1:8000/swagger/`
- ReDoc: `http://127.0.0.1:8000/redoc/`
- Esquema OpenAPI JSON: `http://127.0.0.1:8000/swagger.json/`

## Autenticación y sesiones

La autenticación web usa las sesiones estándar de Django.

| Acción | Ruta | Método |
|---|---|---|
| Mostrar formulario de login | `/login/` | `GET` |
| Iniciar sesión | `/login/` | `POST` |
| Cerrar sesión | `/logout/` | `POST` con CSRF |
| Registro de cuenta | `/register/` | `GET` / `POST` |
| Rutas integradas de Django | `/cuentas/` | Incluye cambio y recuperación de contraseña |

`LOGIN_URL`, `LOGIN_REDIRECT_URL` y `LOGOUT_REDIRECT_URL` están definidos en `settings.py`:

```python
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'
```

Todas las vistas CRUD HTML requieren sesión iniciada mediante `LoginRequiredMixin` y, además, el permiso de modelo correspondiente mediante `PermissionRequiredMixin`. Si una persona anónima abre una vista protegida, Django la redirige a `/login/?next=...`. Si ya inició sesión pero no tiene el permiso requerido, recibe `403 Forbidden`.

La página de inicio `/` y el formulario de registro `/register/` son públicos. El cierre de sesión usa un formulario `POST` con `{% csrf_token %}` en la barra de navegación.

## Grupos y permisos

Los permisos corresponden a los permisos estándar de Django (`view`, `add`, `change`, `delete`) sobre los cinco modelos de la aplicación.

| Grupo | Categorías | Ingredientes | Recetas | Receta-Ingrediente | Historial | Total |
|---|---|---|---|---|---|---|
| `Administrador` | ver, crear, editar, eliminar | ver, crear, editar, eliminar | ver, crear, editar, eliminar | ver, crear, editar, eliminar | ver, crear, editar, eliminar | 20 |
| `Editor` | ver, crear, editar | ver, crear, editar | ver, crear, editar | ver, crear, editar | ver, crear, editar | 15 |
| `Lector` | ver | ver | ver | ver | ver | 5 |

### Asignar un grupo a un usuario

Desde el administrador de Django:

1. entra a `http://127.0.0.1:8000/admin/` con un superusuario;
2. abre **Authentication and Authorization → Users**;
3. selecciona el usuario y agrega el grupo en **Groups**;
4. guarda.

Desde la consola de Django:

```powershell
python manage.py shell
```

```python
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

Usuario = get_user_model()
usuario = Usuario.objects.get(username="nombre_usuario")
usuario.groups.add(Group.objects.get(name="Editor"))
```

Para administrar grupos y permisos se usa **Authentication and Authorization → Groups** en `/admin/`. Allí se pueden crear grupos, agregar o quitar permisos y revisar los permisos asignados. Un usuario debe ser `staff` para entrar al admin, y solo un superusuario puede administrar grupos sin restricciones adicionales.

### Protección de la API REST

Los ViewSets usan `DjangoModelPermissionsOrAnonReadOnly`:

- `GET`, `HEAD` y `OPTIONS` son públicos;
- `POST`, `PUT`, `PATCH` y `DELETE` requieren autenticación y el permiso de modelo correspondiente;
- se admiten sesión de Django (por ejemplo, desde la API navegable) y autenticación básica HTTP.

## Interfaz web

| Entidad | Listar y crear | Detalle, editar y eliminar |
|---|---|---|
| Recetas | `/recetas/`, `/recetas/nueva/` | `/recetas/<id>/`, `/recetas/<id>/editar/`, `/recetas/<id>/eliminar/` |
| Categorías | `/categorias/`, `/categorias/nueva/` | `/categorias/<id>/`, `/categorias/<id>/editar/`, `/categorias/<id>/eliminar/` |
| Ingredientes | `/ingredientes/`, `/ingredientes/nuevo/` | `/ingredientes/<id>/`, `/ingredientes/<id>/editar/`, `/ingredientes/<id>/eliminar/` |
| Ingredientes de recetas | `/recetas-ingredientes/`, `/recetas-ingredientes/nueva/` | `/recetas-ingredientes/<id>/`, `/recetas-ingredientes/<id>/editar/`, `/recetas-ingredientes/<id>/eliminar/` |
| Historial de recetas | `/historial-recetas/`, `/historial-recetas/nuevo/` | `/historial-recetas/<id>/`, `/historial-recetas/<id>/editar/`, `/historial-recetas/<id>/eliminar/` |

La barra de navegación y los botones de acción se muestran según los permisos del usuario. Las pantallas de eliminación piden confirmación. La base de datos impide eliminar una categoría que todavía tiene recetas asociadas. Al eliminar una receta también se eliminan sus ingredientes asociados y su historial.

## Endpoints de la API

Todos los endpoints están bajo `/api_recetas/`.

| Recurso | Colección |
|---|---|
| Categorías | `http://127.0.0.1:8000/api_recetas/categorias/` |
| Ingredientes | `http://127.0.0.1:8000/api_recetas/ingredientes/` |
| Recetas | `http://127.0.0.1:8000/api_recetas/recetas/` |
| Ingredientes de recetas | `http://127.0.0.1:8000/api_recetas/recetas_ingredientes/` |
| Historial de recetas | `http://127.0.0.1:8000/api_recetas/historial_recetas/` |

Cada colección admite `GET` y `POST`. Para un elemento agrega su identificador, por ejemplo `/api_recetas/categorias/1/`, y usa `GET`, `PUT`, `PATCH` o `DELETE`.

Ejemplo de lectura pública:

```powershell
Invoke-RestMethod -Method Get -Uri http://127.0.0.1:8000/api_recetas/categorias/
```

Ejemplo de escritura autenticada con la API navegable:

1. inicia sesión en `/login/`;
2. abre `http://127.0.0.1:8000/api_recetas/categorias/`;
3. usa el formulario inferior de la API navegable para enviar el `POST`.

Sin sesión o sin permisos, la API rechaza las operaciones de escritura con `401` o `403`.

## Documentación de la API (Swagger y ReDoc)

`drf-yasg` genera el esquema OpenAPI y expone dos interfaces:

- **Swagger UI:** `http://127.0.0.1:8000/swagger/`
- **ReDoc:** `http://127.0.0.1:8000/redoc/`
- **Esquema JSON:** `http://127.0.0.1:8000/swagger.json/`

Ambas interfaces son públicas y permiten revisar y probar los endpoints. Para probar operaciones de escritura desde Swagger, primero inicia sesión en `/login/` en el mismo navegador.

## Pruebas y comprobaciones

Las pruebas usan SQLite en memoria y no modifican la base MySQL:

```powershell
python manage.py test api_recetas --settings=motor_django.test_settings
python manage.py check
python manage.py makemigrations --check --dry-run
```

La suite incluye pruebas de CRUD web y API, login/logout, protección de vistas, grupos y permisos, acceso denegado para `Lector` y `Editor`, y disponibilidad de Swagger/ReDoc.

## Solución de problemas

- **`SECRET_KEY` no encontrada:** falta la variable en `.env` o el archivo no está en la raíz.
- **Error de conexión MySQL:** revisa `NAME`, `HOST`, `PORT`, `USER` y `PASSWORD`; confirma que MySQL esté iniciado.
- **`Access denied for user`:** vuelve a ejecutar `api_recetas/sql.sql` con la contraseña correcta o actualiza la contraseña del usuario MySQL.
- **Redirección constante a `/login/`:** inicia sesión y verifica que el usuario tenga el grupo y permiso necesarios.
- **`403 Forbidden`:** el usuario está autenticado pero su grupo no incluye el permiso de la acción.
- **Swagger/ReDoc no cargan:** confirma que `drf-yasg` esté instalado (`pip install -r requirements.txt`) y que las rutas `/swagger/` y `/redoc/` estén en `motor_django/urls.py`.
