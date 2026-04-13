from django.contrib import admin
from .models import Artigo, Comentario

@admin.register(Artigo)
class ArtigoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'data_publicacao']

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['artigo', 'data_criacao']

# Register your models here.
