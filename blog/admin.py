from django.contrib import admin
from .models import Categoria, Post

# ============================
#   ADMIN DE CATEGORÍA
# ============================

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'creado', 'contar_posts')
    search_fields = ('nombre', 'descripcion')
    ordering = ('nombre',)

    def contar_posts(self, obj):
        """
        Muestra la cantidad de posts relacionados a esta categoría.
        """
        return obj.post_set.count()

    contar_posts.short_description = 'Número de posts'


# ============================
#   ADMIN DE POST
# ============================


# 4. Agregar acciones personalizadas a PostAdmin
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    # Campos a mostrar en la lista
    list_display = ('titulo', 'autor', 'categoria', 'publicado', 'creado')

    # Filtros
    list_filter = ('publicado', 'categoria', 'creado', 'autor')

    # Búsqueda
    search_fields = ('titulo', 'contenido')

    # Edición rápida
    list_editable = ('publicado',)

    # Solo lectura
    readonly_fields = ('creado', 'actualizado')

    # Organización del formulario
    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'slug', 'autor', 'categoria')
        }),
        ('Contenido', {
            'fields': ('contenido', 'publicado')
        }),
        ('Fechas', {
            'fields': ('creado', 'actualizado'),
            'classes': ('collapse',)
        }),
    )

    # Slug automático
    prepopulated_fields = {'slug': ('titulo',)}

    # Fecha jerárquica
    date_hierarchy = 'creado'

    # Orden por defecto
    ordering = ('-creado',)

    # Paginación
    list_per_page = 20

    # ============================
    #   ACCIONES PERSONALIZADAS
    # ============================

    actions = ['publicar_posts', 'despublicar_posts']

    def publicar_posts(self, request, queryset):
        updated = queryset.update(publicado=True)
        self.message_user(request, f'{updated} posts fueron publicados exitosamente.')
    publicar_posts.short_description = "Publicar posts seleccionados"

    def despublicar_posts(self, request, queryset):
        updated = queryset.update(publicado=False)
        self.message_user(request, f'{updated} posts fueron despublicados.')
    despublicar_posts.short_description = "Despublicar posts seleccionados"


# 3. Personalizar títulos en blog/admin.py
admin.site.site_header = "Administración de Mi Blog"
admin.site.site_title = "Mi Blog Admin"
admin.site.index_title = "Panel de Control"