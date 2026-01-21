from django.contrib import admin
from .models import Autor, Categoria, Post 

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email")
    search_fields = ("nombre",)


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "categoria", "fecha_publicacion")
    list_filter = ("categoria", "autor")
    search_fields = ("titulo", "contenido")
    date_hierarchy = "fecha_publicacion"


