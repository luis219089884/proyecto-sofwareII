from django.db import models
from docente.models import Docente

class Maestria(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    coordinador = models.ForeignKey(Docente, on_delete=models.SET_NULL, null=True, blank=True, related_name="maestrias_coordinadas")
    duracion_meses = models.IntegerField(default=0)   # ✅ faltaba este campo
    estado = models.CharField(max_length=20, default="Activo")  # ✅ consistencia

    def __str__(self):
        return self.nombre
