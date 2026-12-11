"""
URL configuration for motor_django project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework.permissions import AllowAny

from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from api_recetas import views
from api_recetas.views import page_not_found

schema_view = get_schema_view(
    openapi.Info(
        title="API Recetas",
        default_version="v1.0.0",
        description="API para la gestión de recetas de cocina",
        contact=openapi.Contact(name="angela", email="const7563@gmail.com"),
    ),
    public=True,
    permission_classes=[AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('api_recetas.urls')),

    path('cuentas/', include('django.contrib.auth.urls')),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='api_recetas/registration/login.html',
        ),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),

    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
]


handler404 = page_not_found