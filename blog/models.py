from django.db import models
from django.contrib.auth.models import User

# -----------------------------
# MODELO CATEGORÍA
# -----------------------------
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']


# -----------------------------
# MODELO ETIQUETA
# -----------------------------
class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default="#007bff")  # color HEX

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"


# -----------------------------
# MODELO PERFIL DE USUARIO
# -----------------------------
class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    biografia = models.TextField(max_length=500, blank=True)
    ubicacion = models.CharField(max_length=30, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    sitio_web = models.URLField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"


# -----------------------------
# MODELO POST
# -----------------------------
class Post(models.Model):
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True
    )

    etiquetas = models.ManyToManyField(
        Etiqueta,
        blank=True,
        related_name='posts'
    )

    contenido = models.TextField()
    publicado = models.BooleanField(default=False)
    destacado = models.BooleanField(default=False)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    meta_descripcion = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['-creado']
        verbose_name = "Post"
        verbose_name_plural = "Posts"


# -----------------------------
# MODELO COMENTARIO
# -----------------------------
class Comentario(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    contenido = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    # Comentarios anidados
    padre = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='respuestas'
    )

    def __str__(self):
        return f"Comentario de {self.autor.username} en {self.post.titulo}"

    class Meta:
        ordering = ['creado']
