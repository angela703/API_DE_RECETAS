from django import forms
from django.core.exceptions import ValidationError
from django.forms import BaseFormSet, formset_factory

from .models import Categoria, HistorialReceta, Ingrediente, Receta, RecetaIngrediente


class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = (
            'nombre',
            'descripcion',
            'instrucciones',
            'tiempo_preparacion',
            'porciones',
            'estado',
            'categoria',
        )
        labels = {
            'nombre': 'Nombre de la receta',
            'descripcion': 'Descripción',
            'instrucciones': 'Instrucciones',
            'tiempo_preparacion': 'Tiempo de preparación (minutos)',
            'porciones': 'Porciones',
            'estado': 'Estado',
            'categoria': 'Categoría',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'instrucciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'tiempo_preparacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'porciones': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
        }


class RecetaCreateForm(RecetaForm):
    class Meta(RecetaForm.Meta):
        fields = (*RecetaForm.Meta.fields, 'creador')
        labels = {
            **RecetaForm.Meta.labels,
            'creador': 'Creador',
        }
        widgets = {
            **RecetaForm.Meta.widgets,
            'creador': forms.Select(attrs={'class': 'form-select'}),
        }


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ('nombre', 'descripcion')
        labels = {
            'nombre': 'Nombre de la categoría',
            'descripcion': 'Descripción',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = ('nombre',)
        labels = {'nombre': 'Nombre del ingrediente'}
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
        }


class RecetaIngredienteForm(forms.ModelForm):
    class Meta:
        model = RecetaIngrediente
        fields = ('receta', 'ingrediente', 'cantidad', 'unidad')
        labels = {
            'receta': 'Receta',
            'ingrediente': 'Ingrediente',
            'cantidad': 'Cantidad',
            'unidad': 'Unidad',
        }
        widgets = {
            'receta': forms.Select(attrs={'class': 'form-select'}),
            'ingrediente': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'unidad': forms.TextInput(attrs={'class': 'form-control'}),
        }


class RecetaSeleccionForm(forms.Form):
    receta = forms.ModelChoiceField(
        queryset=Receta.objects.order_by('nombre'),
        label='Receta',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )


class RecetaIngredienteFilaForm(forms.ModelForm):
    class Meta:
        model = RecetaIngrediente
        fields = ('ingrediente', 'cantidad', 'unidad')
        labels = {
            'ingrediente': 'Ingrediente',
            'cantidad': 'Cantidad',
            'unidad': 'Unidad',
        }
        widgets = {
            'ingrediente': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'step': '0.01',
            }),
            'unidad': forms.TextInput(attrs={'class': 'form-control'}),
        }


class BaseRecetaIngredienteFormSet(BaseFormSet):
    def __init__(self, *args, receta=None, **kwargs):
        self.receta = receta
        super().__init__(*args, **kwargs)

    def clean(self):
        super().clean()
        if any(self.errors):
            return

        ingredientes = []
        vistos = set()
        for form in self.forms:
            datos = form.cleaned_data
            if datos.get('DELETE'):
                continue
            ingrediente = datos.get('ingrediente')
            if ingrediente is None:
                continue
            if ingrediente.pk in vistos:
                raise ValidationError(
                    f'El ingrediente «{ingrediente}» aparece más de una vez.'
                )
            vistos.add(ingrediente.pk)
            ingredientes.append(ingrediente)

        if self.receta and ingredientes:
            existentes = RecetaIngrediente.objects.filter(
                receta=self.receta,
                ingrediente__in=ingredientes,
            ).values_list('ingrediente__nombre', flat=True)
            if existentes:
                nombres = ', '.join(existentes)
                raise ValidationError(
                    f'La receta ya tiene asociado este ingrediente: {nombres}.'
                )


RecetaIngredienteFormSet = formset_factory(
    RecetaIngredienteFilaForm,
    formset=BaseRecetaIngredienteFormSet,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True,
)


class HistorialRecetaForm(forms.ModelForm):
    class Meta:
        model = HistorialReceta
        fields = ('receta', 'usuario', 'accion', 'descripcion')
        labels = {
            'receta': 'Receta',
            'usuario': 'Usuario',
            'accion': 'Acción',
            'descripcion': 'Descripción',
        }
        widgets = {
            'receta': forms.Select(attrs={'class': 'form-select'}),
            'usuario': forms.Select(attrs={'class': 'form-select'}),
            'accion': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
class generalForm(forms.Form):
    nombre = forms.CharField(
        label='angela',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    descripcion = forms.CharField(
        label='Descripción',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
    )