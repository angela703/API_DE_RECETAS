from django.urls import path, include
from rest_framework import routers
from api_recetas import views

# Enrutador para la API REST de Django Rest Framework
router = routers.DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet)
router.register(r'ingredientes', views.IngredienteViewSet)
router.register(r'recetas', views.RecetaViewSet)
router.register(r'recetas_ingredientes', views.RecetaIngredienteViewSet)
router.register(r'historial_recetas', views.HistorialRecetaViewSet)

urlpatterns = [
    # Página de inicio (Home)
    path('', views.home, name='home'),

    # Vistas Tradicionales basadas en Clases (HTML)
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/nueva/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_edit'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),
    path('recetas/', views.RecetaListView.as_view(), name='receta-list'),
    path('recetas/', views.RecetaListView.as_view(), name='lista_recetas'),
    path('recetas/nueva/', views.RecetaCreateView.as_view(), name='receta_create'),
    path('buscar/', views.RecetaListView.as_view(), name='search'),
    path('recetas/<int:pk>/editar/', views.RecetaUpdateView.as_view(), name='receta_edit'),
    path('recetas/<int:pk>/eliminar/', views.RecetaDeleteView.as_view(), name='receta_delete'),
    path('recetas/<int:pk>/', views.RecetaDetailView.as_view(), name='receta_detail'),
    path('ingredientes/', views.IngredienteListView.as_view(), name='ingrediente_list'),
    path('ingredientes/nuevo/', views.IngredienteCreateView.as_view(), name='ingrediente_create'),
    path('ingredientes/<int:pk>/', views.IngredienteDetailView.as_view(), name='ingrediente_detail'),
    path('ingredientes/<int:pk>/editar/', views.IngredienteUpdateView.as_view(), name='ingrediente_edit'),
    path('ingredientes/<int:pk>/eliminar/', views.IngredienteDeleteView.as_view(), name='ingrediente_delete'),
    path('recetas-ingredientes/', views.RecetaIngredienteListView.as_view(), name='receta_ingrediente_list'),
    path('recetas-ingredientes/nueva/', views.RecetaIngredienteCreateView.as_view(), name='receta_ingrediente_create'),
    path('recetas-ingredientes/<int:pk>/', views.RecetaIngredienteDetailView.as_view(), name='receta_ingrediente_detail'),
    path('recetas-ingredientes/<int:pk>/editar/', views.RecetaIngredienteUpdateView.as_view(), name='receta_ingrediente_edit'),
    path('recetas-ingredientes/<int:pk>/eliminar/', views.RecetaIngredienteDeleteView.as_view(), name='receta_ingrediente_delete'),
    path('historial-recetas/', views.HistorialRecetaListView.as_view(), name='historial_receta_list'),
    path('historial-recetas/nuevo/', views.HistorialRecetaCreateView.as_view(), name='historial_receta_create'),
    path('historial-recetas/<int:pk>/', views.HistorialRecetaDetailView.as_view(), name='historial_receta_detail'),
    path('historial-recetas/<int:pk>/editar/', views.HistorialRecetaUpdateView.as_view(), name='historial_receta_edit'),
    path('historial-recetas/<int:pk>/eliminar/', views.HistorialRecetaDeleteView.as_view(), name='historial_receta_delete'),

    # Inclusión de los endpoints de la API REST
    path('api_recetas/recetas/', views.recetas_endpoint, name='api-recetas-list'),
    path('api_recetas/', include(router.urls)),
]