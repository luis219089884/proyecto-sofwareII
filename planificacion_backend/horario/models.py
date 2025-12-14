from django.db import models
from docente.models import Docente

class Horario(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE, related_name="horarios", null=True, blank=True)
    dia = models.CharField(max_length=20)
    hora_inicio = models.TimeField(null=True, blank=True)
    hora_fin = models.TimeField(null=True, blank=True)
    aula = models.CharField(max_length=50, null=True, blank=True)
    estado = models.CharField(max_length=20, default="Activo")

    def __str__(self):
        return f"{self.docente.nombre if self.docente else 'Sin docente'} - {self.dia} {self.hora_inicio}-{self.hora_fin}"
