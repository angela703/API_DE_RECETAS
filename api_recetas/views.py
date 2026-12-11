from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from rest_framework import viewsets
from rest_framework.permissions import DjangoModelPermissionsOrAnonReadOnly
from .models import (
    Categoria,
    Receta,
    Ingrediente,
    RecetaIngrediente,
    HistorialReceta
)
from .serializer import (
    CategoriaSerializer,
    RecetaSerializer,
    IngredienteSerializer,
    RecetaIngredienteSerializer,
    HistorialRecetaSerializer,
)
from .forms import (
    CategoriaForm,
    HistorialRecetaForm,
    IngredienteForm,
    RecetaCreateForm,
    RecetaForm,
    RecetaIngredienteForm,
    RecetaIngredienteFormSet,
    RecetaSeleccionForm,
)

# 1. Vista de inicio (Home con diseño personalizado)
def home(request):
    return render(request, 'api_recetas/home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            grupo_lector, _ = Group.objects.get_or_create(name='Lector')
            user.groups.add(grupo_lector)
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'api_recetas/registration/register.html', {'form': form})


class LoginYPermisoMixin(LoginRequiredMixin, PermissionRequiredMixin):
    """Exige sesión iniciada y el permiso de modelo configurado en cada vista."""

    raise_exception = False
    permission_denied_message = (
        'No tienes permisos suficientes para realizar esta acción.'
    )


# 2. Vistas Tradicionales basadas en Clases (CBV) para las plantillas HTML
class CategoriaListView(LoginYPermisoMixin, ListView):
    permission_required = 'api_recetas.view_categoria'
    model = Categoria
    template_name = 'api_recetas/categoria/categoria_list.html'
    context_object_name = 'categorias'


class CategoriaDetailView(LoginYPermisoMixin, DetailView):
    permission_required = 'api_recetas.view_categoria'
    model = Categoria
    template_name = 'api_recetas/categoria/categoria_detail.html'
    context_object_name = 'categoria'


class RecetaListView(LoginYPermisoMixin, ListView):
    permission_required = 'api_recetas.view_receta'
    model = Receta
    template_name = 'api_recetas/receta/receta_list.html'
    context_object_name = 'recetas'

    def get_queryset(self):
        queryset = super().get_queryset().select_related('categoria').prefetch_related(
            'recetaingrediente_set__ingrediente'
        )
        query = self.request.GET.get('q', '').strip()
        if query:
            queryset = queryset.filter(
                nombre__icontains=query
            ) | queryset.filter(
                descripcion__icontains=query
            )
        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_recetas'] = self.get_queryset().count()
        return context

class IngredienteListView(LoginYPermisoMixin, ListView):
    permission_required = 'api_recetas.view_ingrediente'
    model = Ingrediente
    template_name = 'api_recetas/ingredientes/ingrediente_list.html'
    context_object_name = 'ingredientes'


class IngredienteDetailView(LoginYPermisoMixin, DetailView):
    permission_required = 'api_recetas.view_ingrediente'
    model = Ingrediente
    template_name = 'api_recetas/ingredientes/ingrediente_detail.html'
    context_object_name = 'ingrediente'


class RecetaDetailView(LoginYPermisoMixin, DetailView):
    permission_required = 'api_recetas.view_receta'
    model = Receta
    template_name = 'api_recetas/receta/receta_detail.html'
    context_object_name = 'receta'


class RecetaIngredienteListView(LoginYPermisoMixin, ListView):
    permission_required = 'api_recetas.view_recetaingrediente'
    model = RecetaIngrediente
    template_name = 'api_recetas/receta_ingrediente/receta_ingrediente_list.html'
    context_object_name = 'relaciones'

    def get_queryset(self):
        return super().get_queryset().select_related('receta', 'ingrediente')


class RecetaIngredienteDetailView(LoginYPermisoMixin, DetailView):
    permission_required = 'api_recetas.view_recetaingrediente'
    model = RecetaIngrediente
    template_name = 'api_recetas/receta_ingrediente/receta_ingrediente_detail.html'
    context_object_name = 'relacion'


class HistorialRecetaListView(LoginYPermisoMixin, ListView):
    permission_required = 'api_recetas.view_historialreceta'
    model = HistorialReceta
    template_name = 'api_recetas/historial_receta/historial_receta_list.html'
    context_object_name = 'historiales'

    def get_queryset(self):
        return super().get_queryset().select_related('receta', 'usuario')


class HistorialRecetaDetailView(LoginYPermisoMixin, DetailView):
    permission_required = 'api_recetas.view_historialreceta'
    model = HistorialReceta
    template_name = 'api_recetas/historial_receta/historial_receta_detail.html'
    context_object_name = 'historial'


class CategoriaCreateView(LoginYPermisoMixin, CreateView):
    permission_required = 'api_recetas.add_categoria'
    model = Categoria
    form_class = CategoriaForm
    template_name = 'api_recetas/crear_registro.html'
    success_url = reverse_lazy('categoria_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Agregar categoría',
            'cancel_url': reverse_lazy('categoria_list'),
        })
        return context


class IngredienteCreateView(LoginYPermisoMixin, CreateView):
    permission_required = 'api_recetas.add_ingrediente'
    model = Ingrediente
    form_class = IngredienteForm
    template_name = 'api_recetas/crear_registro.html'
    success_url = reverse_lazy('ingrediente_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Agregar ingrediente',
            'cancel_url': reverse_lazy('ingrediente_list'),
        })
        return context


class RecetaCreateView(LoginYPermisoMixin, CreateView):
    permission_required = 'api_recetas.add_receta'
    model = Receta
    form_class = RecetaCreateForm
    template_name = 'api_recetas/crear_registro.html'
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Agregar receta',
            'cancel_url': reverse_lazy('lista_recetas'),
        })
        return context


class RecetaIngredienteCreateView(LoginYPermisoMixin, CreateView):
    permission_required = 'api_recetas.add_recetaingrediente'
    model = RecetaIngrediente
    form_class = RecetaSeleccionForm
    template_name = 'api_recetas/receta_ingrediente/receta_ingrediente_create.html'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.pop('instance', None)
        return kwargs

    def get_initial(self):
        initial = super().get_initial()
        receta_pk = self.request.GET.get('receta')
        if receta_pk:
            initial['receta'] = receta_pk
        return initial

    def get_formset(self, data=None, receta=None):
        return RecetaIngredienteFormSet(
            data=data,
            prefix='ingredientes',
            receta=receta,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Agregar ingredientes a receta',
            'cancel_url': reverse_lazy('receta_ingrediente_list'),
        })
        context.setdefault('formset', self.get_formset())
        return context

    def post(self, request, *args, **kwargs):
        self.object = None
        form = self.get_form()
        form_is_valid = form.is_valid()
        receta = form.cleaned_data.get('receta') if form_is_valid else None
        formset = self.get_formset(data=request.POST, receta=receta)
        formset_is_valid = formset.is_valid()

        if form_is_valid and formset_is_valid:
            with transaction.atomic():
                for ingredient_form in formset.forms:
                    datos = ingredient_form.cleaned_data
                    if datos.get('DELETE') or not datos.get('ingrediente'):
                        continue
                    relacion = ingredient_form.save(commit=False)
                    relacion.receta = receta
                    relacion.save()
            return redirect('receta_detail', pk=receta.pk)

        return self.render_to_response(
            self.get_context_data(form=form, formset=formset)
        )


class HistorialRecetaCreateView(LoginYPermisoMixin, CreateView):
    permission_required = 'api_recetas.add_historialreceta'
    model = HistorialReceta
    form_class = HistorialRecetaForm
    template_name = 'api_recetas/crear_registro.html'
    success_url = reverse_lazy('historial_receta_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Agregar registro al historial',
            'cancel_url': reverse_lazy('historial_receta_list'),
        })
        return context


class CategoriaUpdateView(LoginYPermisoMixin, UpdateView):
    permission_required = 'api_recetas.change_categoria'
    model = Categoria
    form_class = CategoriaForm
    template_name = 'api_recetas/categoria/categoria_edit.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('categoria_list')


class IngredienteUpdateView(LoginYPermisoMixin, UpdateView):
    permission_required = 'api_recetas.change_ingrediente'
    model = Ingrediente
    form_class = IngredienteForm
    template_name = 'api_recetas/ingredientes/ingrediente_edit.html'
    context_object_name = 'ingrediente'
    success_url = reverse_lazy('ingrediente_list')


class RecetaIngredienteUpdateView(LoginYPermisoMixin, UpdateView):
    permission_required = 'api_recetas.change_recetaingrediente'
    model = RecetaIngrediente
    form_class = RecetaIngredienteForm
    template_name = 'api_recetas/receta_ingrediente/receta_ingrediente_edit.html'
    context_object_name = 'relacion'
    success_url = reverse_lazy('receta_ingrediente_list')


class HistorialRecetaUpdateView(LoginYPermisoMixin, UpdateView):
    permission_required = 'api_recetas.change_historialreceta'
    model = HistorialReceta
    form_class = HistorialRecetaForm
    template_name = 'api_recetas/historial_receta/historial_receta_edit.html'
    context_object_name = 'historial'
    success_url = reverse_lazy('historial_receta_list')


class RecetaUpdateView(LoginYPermisoMixin, UpdateView):
    permission_required = 'api_recetas.change_receta'
    model = Receta
    form_class = RecetaForm
    template_name = 'api_recetas/receta/receta_edit.html'
    context_object_name = 'receta'

    def get_success_url(self):
        return reverse('receta_detail', kwargs={'pk': self.object.pk})


class ProtectedDeleteView(LoginYPermisoMixin, DeleteView):
    protected_error_message = (
        'No se puede eliminar este registro porque otros datos dependen de él.'
    )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Confirmar eliminación',
            'cancel_url': self.success_url,
        })
        return context

    def post(self, request, *args, **kwargs):
        try:
            return super().post(request, *args, **kwargs)
        except ProtectedError:
            messages.error(request, self.protected_error_message)
            return redirect(self.success_url)


class CategoriaDeleteView(ProtectedDeleteView):
    permission_required = 'api_recetas.delete_categoria'
    model = Categoria
    template_name = 'api_recetas/eliminar_registro.html'
    success_url = reverse_lazy('categoria_list')


class IngredienteDeleteView(ProtectedDeleteView):
    permission_required = 'api_recetas.delete_ingrediente'
    model = Ingrediente
    template_name = 'api_recetas/eliminar_registro.html'
    success_url = reverse_lazy('ingrediente_list')


class RecetaDeleteView(ProtectedDeleteView):
    permission_required = 'api_recetas.delete_receta'
    model = Receta
    template_name = 'api_recetas/eliminar_registro.html'
    success_url = reverse_lazy('lista_recetas')



class RecetaIngredienteDeleteView(ProtectedDeleteView):
    permission_required = 'api_recetas.delete_recetaingrediente'
    model = RecetaIngrediente
    template_name = 'api_recetas/eliminar_registro.html'
    success_url = reverse_lazy('receta_ingrediente_list')


class HistorialRecetaDeleteView(ProtectedDeleteView):
    permission_required = 'api_recetas.delete_historialreceta'
    model = HistorialReceta
    template_name = 'api_recetas/eliminar_registro.html'
    success_url = reverse_lazy('historial_receta_list')


# 3. ViewSets para la API REST (Django Rest Framework)
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]


class IngredienteViewSet(viewsets.ModelViewSet):
    queryset = Ingrediente.objects.all()
    serializer_class = IngredienteSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]


class RecetaViewSet(viewsets.ModelViewSet):
    queryset = Receta.objects.all()
    serializer_class = RecetaSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]


def recetas_endpoint(request):
    accept_header = request.headers.get('Accept', '')
    if (
        request.method in ('GET', 'HEAD')
        and 'text/html' in accept_header
        and 'application/json' not in accept_header
    ):
        return RecetaListView.as_view()(request)

    return RecetaViewSet.as_view({'get': 'list', 'post': 'create'})(request)

class RecetaIngredienteViewSet(viewsets.ModelViewSet):
    queryset = RecetaIngrediente.objects.all()
    serializer_class = RecetaIngredienteSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]

class HistorialRecetaViewSet(viewsets.ModelViewSet):
    queryset = HistorialReceta.objects.all()
    serializer_class = HistorialRecetaSerializer
    permission_classes = [DjangoModelPermissionsOrAnonReadOnly]

# 4. Manejador de error 404 personalizado
def page_not_found(request, exception=None):
    return render(request, 'api_recetas/404.html', status=404)