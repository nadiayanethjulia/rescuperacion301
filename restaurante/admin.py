from django.contrib import admin
from .models import Plato

@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
 list_display = ('nombre', 'precio', 'disponible')
 search_fields = ('nombre',)
 list_filter = ('disponible',)
