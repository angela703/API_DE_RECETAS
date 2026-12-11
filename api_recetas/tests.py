from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import Client
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import (
    Categoria,
    HistorialReceta,
    Ingrediente,
    Receta,
    RecetaIngrediente,
)


class APIRecetasCRUDTests(APITestCase):
    def setUp(self):
        self.usuario = get_user_model().objects.create_user(
            username='usuario_prueba',
            password='clave-solo-para-pruebas',
        )
        self.usuario.groups.add(Group.objects.get(name='Administrador'))
        self.categoria = Categoria.objects.create(
            nombre='Categoria de prueba',
            descripcion='Descripcion inicial',
        )
        self.ingrediente = Ingrediente.objects.create(nombre='Ingrediente de prueba')
        self.receta = Receta.objects.create(
            nombre='Receta de prueba',
            descripcion='Descripcion inicial',
            instrucciones='Pasos de prueba',
            tiempo_preparacion=20,
            porciones=2,
            estado='BORRADOR',
            categoria=self.categoria,
            creador=self.usuario,
        )
        self.client.force_login(self.usuario)

    def assert_resource_crud(self, url, create_data, update_data, partial_data):
        response = self.client.post(url, create_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        resource_id = response.data['id']
        detail_url = f'{url}{resource_id}/'

        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn(resource_id, [item['id'] for item in response.data])

        response = self.client.get(detail_url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['id'], resource_id)

        response = self.client.put(detail_url, update_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)

        response = self.client.patch(detail_url, partial_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK, response.data)

        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(self.client.get(detail_url).status_code, status.HTTP_404_NOT_FOUND)

    def test_categorias_crud(self):
        self.assert_resource_crud(
            '/api_recetas/categorias/',
            {'nombre': 'Categoria nueva', 'descripcion': 'Descripcion'},
            {'nombre': 'Categoria nueva', 'descripcion': 'Descripcion completa'},
            {'descripcion': 'Descripcion parcial'},
        )

    def test_ingredientes_crud(self):
        self.assert_resource_crud(
            '/api_recetas/ingredientes/',
            {'nombre': 'Ingrediente nuevo'},
            {'nombre': 'Ingrediente actualizado'},
            {'nombre': 'Ingrediente parcial'},
        )

    def test_recetas_crud(self):
        receta = {
            'nombre': 'Receta nueva',
            'descripcion': 'Descripcion',
            'instrucciones': 'Pasos',
            'tiempo_preparacion': 30,
            'porciones': 4,
            'estado': 'BORRADOR',
            'categoria': self.categoria.pk,
            'creador': self.usuario.pk,
        }
        actualizada = {
            **receta,
            'nombre': 'Receta actualizada',
            'descripcion': 'Descripcion completa',
        }
        self.assert_resource_crud(
            '/api_recetas/recetas/',
            receta,
            actualizada,
            {'descripcion': 'Descripcion parcial'},
        )

    def test_relaciones_receta_ingrediente_crud(self):
        relacion = {
            'receta': self.receta.pk,
            'ingrediente': self.ingrediente.pk,
            'cantidad': '1.00',
            'unidad': 'unidad',
        }
        actualizada = {**relacion, 'cantidad': '2.00'}
        self.assert_resource_crud(
            '/api_recetas/recetas_ingredientes/',
            relacion,
            actualizada,
            {'cantidad': '3.00'},
        )

    def test_receta_expone_relacion_a_traves_de_receta_ingrediente(self):
        RecetaIngrediente.objects.create(
            receta=self.receta,
            ingrediente=self.ingrediente,
            cantidad='2.50',
            unidad='tazas',
        )

        response = self.client.get(f'/api_recetas/recetas/{self.receta.pk}/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data['ingredientes'],
            [
                {
                    'id': RecetaIngrediente.objects.get(
                        receta=self.receta,
                        ingrediente=self.ingrediente,
                    ).pk,
                    'receta': self.receta.pk,
                    'ingrediente': self.ingrediente.pk,
                    'cantidad': '2.50',
                    'unidad': 'tazas',
                }
            ],
        )

    def test_historial_recetas_crud(self):
        historial = {
            'receta': self.receta.pk,
            'usuario': self.usuario.pk,
            'accion': 'Creacion',
            'descripcion': 'Se creo para la prueba',
        }
        actualizada = {**historial, 'descripcion': 'Descripcion completa'}
        self.assert_resource_crud(
            '/api_recetas/historial_recetas/',
            historial,
            actualizada,
            {'descripcion': 'Descripcion parcial'},
        )

    def test_api_navegable_y_recursos_json(self):
        response = self.client.get('/api_recetas/', HTTP_ACCEPT='text/html')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('text/html', response['Content-Type'])

        for recurso in (
            'categorias',
            'ingredientes',
            'recetas',
            'recetas_ingredientes',
            'historial_recetas',
        ):
            with self.subTest(recurso=recurso):
                response = self.client.get(f'/api_recetas/{recurso}/', format='json')
                self.assertEqual(response.status_code, status.HTTP_200_OK)
                self.assertEqual(response['Content-Type'], 'application/json')

    def test_pagina_de_inicio_se_muestra(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Ideas deliciosas')

    def test_login_y_logout_usan_el_flujo_web(self):
        anonymous_client = Client()
        response = anonymous_client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Inicia sesion para continuar')
        self.assertContains(response, '/static/images/imagen.png')
        self.assertContains(response, reverse('password_reset'))

        response = anonymous_client.post(reverse('login'), {
            'username': 'usuario_prueba',
            'password': 'clave-solo-para-pruebas',
        })
        self.assertRedirects(response, reverse('home'))

        response = anonymous_client.post(reverse('logout'))
        self.assertRedirects(response, reverse('home'))
        protected_response = anonymous_client.get(reverse('lista_recetas'))
        self.assertEqual(protected_response.status_code, 302)
        self.assertTrue(protected_response['Location'].startswith('/login/?next='))

    def test_registro_asigna_grupo_lector(self):
        anonymous_client = Client()
        response = anonymous_client.post(reverse('register'), {
            'username': 'usuario_registrado',
            'password1': 'ClaveSegura123',
            'password2': 'ClaveSegura123',
        })

        self.assertRedirects(response, reverse('home'))
        usuario = get_user_model().objects.get(username='usuario_registrado')
        self.assertTrue(usuario.groups.filter(name='Lector').exists())

    def test_api_navegable_usa_tabla_minty(self):
        RecetaIngrediente.objects.create(
            receta=self.receta,
            ingrediente=self.ingrediente,
            cantidad='2.50',
            unidad='tazas',
        )
        response = self.client.get('/api_recetas/recetas/', HTTP_ACCEPT='text/html')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, '/static/css/bootstrap.css')
        self.assertContains(response, '/static/css/datatables.css')
        self.assertContains(response, 'id="example"')
        self.assertContains(response, 'Agregar receta')
        self.assertContains(response, '<th scope="col">ID</th>', html=True)
        self.assertContains(response, f'<td>{self.receta.pk}</td>', html=True)
        self.assertContains(response, 'Ingrediente de prueba')
        self.assertContains(response, '2.50 tazas')

    def test_buscador_filtra_recetas(self):
        response = self.client.get('/buscar/', {'q': 'prueba'})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Receta de prueba')

    def test_buscador_sin_coincidencias_muestra_estado_vacio(self):
        response = self.client.get('/buscar/', {'q': 'sin coincidencias'})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'No hay recetas registradas')

    def test_editar_receta_muestra_formulario_y_guarda_cambios(self):
        edit_url = f'/recetas/{self.receta.pk}/editar/'
        response = self.client.get(edit_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Editar receta')
        self.assertContains(response, 'Guardar cambios')

        response = self.client.post(edit_url, {
            'nombre': 'Receta actualizada',
            'descripcion': 'Descripción actualizada',
            'instrucciones': 'Nuevos pasos',
            'tiempo_preparacion': 35,
            'porciones': 3,
            'estado': 'PUBLICADA',
            'categoria': self.categoria.pk,
        })

        self.assertRedirects(response, f'/recetas/{self.receta.pk}/')
        self.receta.refresh_from_db()
        self.assertEqual(self.receta.nombre, 'Receta actualizada')
        self.assertEqual(self.receta.descripcion, 'Descripción actualizada')
        self.assertEqual(self.receta.estado, 'PUBLICADA')

    def test_editar_categoria(self):
        edit_url = f'/categorias/{self.categoria.pk}/editar/'
        response = self.client.get(edit_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Editar categoría')

        response = self.client.post(edit_url, {
            'nombre': 'Categoría actualizada',
            'descripcion': 'Descripción actualizada',
        })

        self.assertRedirects(response, '/categorias/')
        self.categoria.refresh_from_db()
        self.assertEqual(self.categoria.nombre, 'Categoría actualizada')

    def test_crear_categoria_desde_formulario(self):
        create_url = '/categorias/nueva/'
        response = self.client.get(create_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Agregar categoría')

        response = self.client.post(create_url, {
            'nombre': 'Categoría nueva',
            'descripcion': 'Descripción de categoría nueva',
        })

        self.assertRedirects(response, '/categorias/')
        self.assertTrue(Categoria.objects.filter(nombre='Categoría nueva').exists())

    def test_editar_ingrediente(self):
        edit_url = f'/ingredientes/{self.ingrediente.pk}/editar/'
        response = self.client.get(edit_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Editar ingrediente')

        response = self.client.post(edit_url, {'nombre': 'Ingrediente actualizado'})

        self.assertRedirects(response, '/ingredientes/')
        self.ingrediente.refresh_from_db()
        self.assertEqual(self.ingrediente.nombre, 'Ingrediente actualizado')

    def test_crear_ingrediente_desde_formulario(self):
        create_url = '/ingredientes/nuevo/'
        response = self.client.get(create_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Agregar ingrediente')

        response = self.client.post(create_url, {'nombre': 'Ingrediente nuevo'})

        self.assertRedirects(response, '/ingredientes/')
        self.assertTrue(Ingrediente.objects.filter(nombre='Ingrediente nuevo').exists())

    def test_crear_receta_desde_formulario(self):
        create_url = '/recetas/nueva/'
        response = self.client.get(create_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Agregar receta')

        response = self.client.post(create_url, {
            'nombre': 'Receta nueva',
            'descripcion': 'Descripción de receta nueva',
            'instrucciones': 'Pasos de preparación',
            'tiempo_preparacion': 25,
            'porciones': 2,
            'estado': 'BORRADOR',
            'categoria': self.categoria.pk,
            'creador': self.usuario.pk,
        })

        self.assertRedirects(response, '/recetas/')
        self.assertTrue(Receta.objects.filter(nombre='Receta nueva').exists())

    def test_editar_relacion_receta_ingrediente(self):
        relacion = RecetaIngrediente.objects.create(
            receta=self.receta,
            ingrediente=self.ingrediente,
            cantidad='1.00',
            unidad='unidad',
        )
        edit_url = f'/recetas-ingredientes/{relacion.pk}/editar/'
        response = self.client.get(edit_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Editar ingrediente de receta')

        response = self.client.post(edit_url, {
            'receta': self.receta.pk,
            'ingrediente': self.ingrediente.pk,
            'cantidad': '2.50',
            'unidad': 'tazas',
        })

        self.assertRedirects(response, '/recetas-ingredientes/')
        relacion.refresh_from_db()
        self.assertEqual(str(relacion.cantidad), '2.50')
        self.assertEqual(relacion.unidad, 'tazas')

    def test_editar_historial_receta(self):
        historial = HistorialReceta.objects.create(
            receta=self.receta,
            usuario=self.usuario,
            accion='Creación',
            descripcion='Registro inicial',
        )
        edit_url = f'/historial-recetas/{historial.pk}/editar/'
        response = self.client.get(edit_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Editar registro del historial')

        response = self.client.post(edit_url, {
            'receta': self.receta.pk,
            'usuario': self.usuario.pk,
            'accion': 'Actualización',
            'descripcion': 'Registro editado',
        })

        self.assertRedirects(response, '/historial-recetas/')
        historial.refresh_from_db()
        self.assertEqual(historial.accion, 'Actualización')
        self.assertEqual(historial.descripcion, 'Registro editado')

    def test_lista_categorias_muestra_tabla(self):
        response = self.client.get('/categorias/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Agregar categoría')
        self.assertContains(response, 'table table-striped table-hover')
        self.assertContains(response, '/static/css/datatables.css')
        self.assertContains(response, 'id="example"')
        self.assertContains(response, 'Categoria de prueba')
        self.assertContains(response, 'Descripcion inicial')

    def test_lista_ingredientes_usa_estilo_minty(self):
        response = self.client.get('/ingredientes/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, 'Agregar ingrediente')
        self.assertContains(response, 'table table-striped table-hover')
        self.assertContains(response, '/static/css/datatables.css')
        self.assertContains(response, 'Ingrediente de prueba')
        self.assertContains(response, 'Editar')

    def test_vistas_crud_web_requieren_autenticacion_y_api_sigue_publica(self):
        relacion = RecetaIngrediente.objects.create(
            receta=self.receta,
            ingrediente=self.ingrediente,
            cantidad='1.00',
            unidad='unidad',
        )
        historial = HistorialReceta.objects.create(
            receta=self.receta,
            usuario=self.usuario,
            accion='Creación',
            descripcion='Registro inicial',
        )
        protected_routes = (
            ('categoria_list', {}),
            ('categoria_create', {}),
            ('categoria_detail', {'pk': self.categoria.pk}),
            ('categoria_edit', {'pk': self.categoria.pk}),
            ('categoria_delete', {'pk': self.categoria.pk}),
            ('ingrediente_list', {}),
            ('ingrediente_create', {}),
            ('ingrediente_detail', {'pk': self.ingrediente.pk}),
            ('ingrediente_edit', {'pk': self.ingrediente.pk}),
            ('ingrediente_delete', {'pk': self.ingrediente.pk}),
            ('lista_recetas', {}),
            ('receta_create', {}),
            ('receta_detail', {'pk': self.receta.pk}),
            ('receta_edit', {'pk': self.receta.pk}),
            ('receta_delete', {'pk': self.receta.pk}),
            ('receta_ingrediente_list', {}),
            ('receta_ingrediente_create', {}),
            ('receta_ingrediente_detail', {'pk': relacion.pk}),
            ('receta_ingrediente_edit', {'pk': relacion.pk}),
            ('receta_ingrediente_delete', {'pk': relacion.pk}),
            ('historial_receta_list', {}),
            ('historial_receta_create', {}),
            ('historial_receta_detail', {'pk': historial.pk}),
            ('historial_receta_edit', {'pk': historial.pk}),
            ('historial_receta_delete', {'pk': historial.pk}),
        )
        anonymous_client = Client()

        for route_name, kwargs in protected_routes:
            with self.subTest(route=route_name):
                response = anonymous_client.get(reverse(route_name, kwargs=kwargs))
                self.assertEqual(response.status_code, 302)
                self.assertTrue(response['Location'].startswith('/login/?next='))

        self.assertEqual(anonymous_client.get('/').status_code, 200)
        api_response = anonymous_client.get(
            '/api_recetas/categorias/',
            HTTP_ACCEPT='application/json',
        )
        self.assertEqual(api_response.status_code, status.HTTP_200_OK)

    def test_operaciones_web_de_categoria_receta_e_ingrediente(self):
        self.assertEqual(
            self.client.get(reverse('categoria_detail', args=[self.categoria.pk])).status_code,
            status.HTTP_200_OK,
        )
        category_delete = reverse('categoria_delete', args=[self.categoria.pk])
        response = self.client.get(category_delete)
        self.assertContains(response, 'Confirmar eliminación')
        response = self.client.post(category_delete, follow=True)
        self.assertContains(response, 'No se puede eliminar este registro')
        self.assertTrue(Categoria.objects.filter(pk=self.categoria.pk).exists())

        ingredient_detail = reverse('ingrediente_detail', args=[self.ingrediente.pk])
        self.assertEqual(self.client.get(ingredient_detail).status_code, 200)
        ingredient_delete = reverse('ingrediente_delete', args=[self.ingrediente.pk])
        self.assertContains(self.client.get(ingredient_delete), 'Confirmar eliminación')
        response = self.client.post(ingredient_delete)
        self.assertRedirects(response, reverse('ingrediente_list'))
        self.assertFalse(Ingrediente.objects.filter(pk=self.ingrediente.pk).exists())

        recipe_delete = reverse('receta_delete', args=[self.receta.pk])
        self.assertContains(self.client.get(recipe_delete), 'Confirmar eliminación')
        response = self.client.post(recipe_delete)
        self.assertRedirects(response, reverse('lista_recetas'))
        self.assertFalse(Receta.objects.filter(pk=self.receta.pk).exists())

    def test_crud_web_de_ingrediente_de_receta(self):
        segundo_ingrediente = Ingrediente.objects.create(nombre='Queso de prueba')
        response = self.client.get(
            reverse('receta_ingrediente_create'),
            {'receta': self.receta.pk},
        )
        self.assertContains(response, 'Agregar otro ingrediente')

        response = self.client.post(reverse('receta_ingrediente_create'), {
            'receta': self.receta.pk,
            'ingredientes-TOTAL_FORMS': '2',
            'ingredientes-INITIAL_FORMS': '0',
            'ingredientes-0-ingrediente': self.ingrediente.pk,
            'ingredientes-0-cantidad': '2.50',
            'ingredientes-0-unidad': 'tazas',
            'ingredientes-1-ingrediente': segundo_ingrediente.pk,
            'ingredientes-1-cantidad': '1.00',
            'ingredientes-1-unidad': 'unidad',
        })
        self.assertRedirects(
            response,
            reverse('receta_detail', args=[self.receta.pk]),
        )
        relaciones = list(
            RecetaIngrediente.objects.filter(receta=self.receta).order_by('pk')
        )
        self.assertEqual(len(relaciones), 2)
        self.assertContains(
            self.client.get(reverse('receta_ingrediente_list')),
            '2.50 tazas',
        )
        self.assertContains(
            self.client.get(reverse('receta_ingrediente_list')),
            '1.00 unidad',
        )
        self.assertEqual(
            self.client.get(
                reverse('receta_ingrediente_detail', args=[relaciones[0].pk])
            ).status_code,
            200,
        )
        duplicate_response = self.client.post(reverse('receta_ingrediente_create'), {
            'receta': self.receta.pk,
            'ingredientes-TOTAL_FORMS': '1',
            'ingredientes-INITIAL_FORMS': '0',
            'ingredientes-0-ingrediente': self.ingrediente.pk,
            'ingredientes-0-cantidad': '3.00',
            'ingredientes-0-unidad': 'tazas',
        })
        self.assertContains(
            duplicate_response,
            'La receta ya tiene asociado este ingrediente',
        )
        self.assertEqual(
            RecetaIngrediente.objects.filter(receta=self.receta).count(),
            2,
        )

        delete_url = reverse('receta_ingrediente_delete', args=[relaciones[0].pk])
        self.assertContains(self.client.get(delete_url), 'Confirmar eliminación')
        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse('receta_ingrediente_list'))
        self.assertFalse(
            RecetaIngrediente.objects.filter(pk=relaciones[0].pk).exists()
        )

    def test_crud_web_de_historial_de_receta(self):
        response = self.client.post(reverse('historial_receta_create'), {
            'receta': self.receta.pk,
            'usuario': self.usuario.pk,
            'accion': 'Actualización',
            'descripcion': 'Se actualizó desde el formulario web.',
        })
        self.assertRedirects(response, reverse('historial_receta_list'))
        historial = HistorialReceta.objects.get(accion='Actualización')
        self.assertContains(
            self.client.get(reverse('historial_receta_list')),
            'Actualización',
        )
        self.assertEqual(
            self.client.get(reverse('historial_receta_detail', args=[historial.pk])).status_code,
            200,
        )
        delete_url = reverse('historial_receta_delete', args=[historial.pk])
        self.assertContains(self.client.get(delete_url), 'Confirmar eliminación')
        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse('historial_receta_list'))
        self.assertFalse(HistorialReceta.objects.filter(pk=historial.pk).exists())

    def test_grupos_y_permisos_configurados(self):
        esperados = {
            'Administrador': 20,
            'Editor': 15,
            'Lector': 5,
        }

        for nombre, cantidad in esperados.items():
            with self.subTest(grupo=nombre):
                grupo = Group.objects.get(name=nombre)
                self.assertEqual(grupo.permissions.count(), cantidad)

        self.assertTrue(
            Permission.objects.filter(
                content_type__app_label='api_recetas',
                codename='delete_receta',
            ).exists()
        )

    def test_lector_puede_ver_pero_no_crear_ni_eliminar(self):
        lector = get_user_model().objects.create_user(
            username='lector_prueba',
            password='clave-solo-para-pruebas',
        )
        lector.groups.add(Group.objects.get(name='Lector'))
        client = Client()
        client.force_login(lector)

        self.assertEqual(client.get(reverse('lista_recetas')).status_code, 200)
        self.assertEqual(client.get(reverse('categoria_list')).status_code, 200)
        self.assertEqual(client.get(reverse('categoria_create')).status_code, 403)
        self.assertEqual(
            client.get(reverse('receta_delete', args=[self.receta.pk])).status_code,
            403,
        )

    def test_editor_puede_crear_pero_no_eliminar(self):
        editor = get_user_model().objects.create_user(
            username='editor_prueba',
            password='clave-solo-para-pruebas',
        )
        editor.groups.add(Group.objects.get(name='Editor'))
        client = Client()
        client.force_login(editor)

        self.assertEqual(client.get(reverse('categoria_create')).status_code, 200)
        self.assertEqual(
            client.get(reverse('categoria_delete', args=[self.categoria.pk])).status_code,
            403,
        )

    def test_api_escritura_requiere_autenticacion(self):
        anonymous_client = Client()
        response = anonymous_client.post(
            '/api_recetas/categorias/',
            {'nombre': 'Categoria anonima', 'descripcion': 'No permitida'},
            content_type='application/json',
        )
        self.assertIn(response.status_code, (401, 403))
        self.assertFalse(Categoria.objects.filter(nombre='Categoria anonima').exists())

    def test_swagger_y_redoc_disponibles(self):
        response = self.client.get(reverse('swagger'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'swagger-ui')

        response = self.client.get(reverse('redoc'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'redoc')

        response = self.client.get(
            reverse('schema-json', kwargs={'format': '.json'}),
            {'format': 'openapi'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('application/json', response['Content-Type'])
