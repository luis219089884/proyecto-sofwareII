from django.db import models

class Docente(models.Model):
    nombre = models.CharField(max_length=100)
    formacion = models.TextField(blank=True, null=True)
    curriculum = models.TextField(blank=True, null=True)
    experiencia = models.TextField(blank=True, null=True)
    publicaciones = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=20, default="Activo")

    def __str__(self):
        return self.nombre
