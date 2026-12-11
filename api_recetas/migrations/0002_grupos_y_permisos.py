from django.db import migrations

MODELOS = (
    'categoria',
    'ingrediente',
    'receta',
    'recetaingrediente',
    'historialreceta',
)

ACCIONES = ('view', 'add', 'change', 'delete')

GRUPOS = {
    'Administrador': ('view', 'add', 'change', 'delete'),
    'Editor': ('view', 'add', 'change'),
    'Lector': ('view',),
}

NOMBRES_ACCION = {
    'view': 'Can view',
    'add': 'Can add',
    'change': 'Can change',
    'delete': 'Can delete',
}


def crear_grupos_y_permisos(apps, schema_editor):
    ContentType = apps.get_model('contenttypes', 'ContentType')
    Permission = apps.get_model('auth', 'Permission')
    Group = apps.get_model('auth', 'Group')

    permisos_por_accion = {accion: [] for accion in ACCIONES}

    for modelo in MODELOS:
        content_type, _ = ContentType.objects.get_or_create(
            app_label='api_recetas',
            model=modelo,
        )
        for accion in ACCIONES:
            permiso, _ = Permission.objects.get_or_create(
                content_type=content_type,
                codename=f'{accion}_{modelo}',
                defaults={'name': f'{NOMBRES_ACCION[accion]} {modelo}'},
            )
            permisos_por_accion[accion].append(permiso)

    for nombre_grupo, acciones in GRUPOS.items():
        grupo, _ = Group.objects.get_or_create(name=nombre_grupo)
        permisos = []
        for accion in acciones:
            permisos.extend(permisos_por_accion[accion])
        grupo.permissions.set(permisos)


def eliminar_grupos(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name__in=GRUPOS.keys()).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('api_recetas', '0001_initial'),
        ('auth', '0012_alter_user_first_name_max_length'),
        ('contenttypes', '0002_remove_content_type_name'),
    ]

    operations = [
        migrations.RunPython(crear_grupos_y_permisos, eliminar_grupos),
    ]
