
from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'autor',
        'categoria',
        'estado',
        'fecha_creacion'
    )

    list_filter = ('estado', 'categoria')
    search_fields = ('titulo', 'contenido')
