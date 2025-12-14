
# Create your models here.
from django.db import models
from programa.models import Programa

class AccionCortoPlazo(models.Model):
    programa = models.ForeignKey(Programa, on_delete=models.CASCADE, related_name="acciones")
    descripcion = models.CharField(max_length=200)
    estado = models.IntegerField(default=1)

    def __str__(self):
        return self.descripcion
