from django.db import models

# Create your models here.

class Programa(models.Model):
    descripcion = models.CharField(max_length=200)
    cod_prog = models.CharField(max_length=50)
    estado = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.cod_prog} - {self.descripcion}"
