
from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    ESTADOS = [
        ('borrador', 'Borrador'),
        ('publicado', 'Publicado'),
        ('archivado', 'Archivado'),
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    categoria = models.CharField(max_length=100)

    imagen = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='borrador'
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.titulo
