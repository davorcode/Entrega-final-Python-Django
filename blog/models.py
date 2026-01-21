from django.db import models
from django.conf import settings

class Autor (models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
     
    def __str__(self):
        return f"{self.nombre}"

class Categoria (models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    
    def __str__(self):
        return f"{self.nombre}"
    
class Post(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    imagen = models.ImageField(upload_to="posts/", blank=True, null=True)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts"
    )

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo





 


