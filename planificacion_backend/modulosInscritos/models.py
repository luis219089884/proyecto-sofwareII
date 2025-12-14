from django.db import models
from estudiante.models import Estudiante
from maestria.models import Maestria
from docente.models import Docente
from horario.models import Horario

class ModuloInscrito(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name="modulos", null=True, blank=True)
    maestria = models.ForeignKey(Maestria, on_delete=models.CASCADE, related_name="modulos", null=True, blank=True)
    docente = models.ForeignKey(Docente, on_delete=models.SET_NULL, null=True, blank=True, related_name="modulos")
    horario = models.ForeignKey(Horario, on_delete=models.SET_NULL, null=True, blank=True, related_name="modulos")
    aula = models.CharField(max_length=50, null=True, blank=True)
    fecha_inscripcion = models.DateField(null=True, blank=True)
    progreso = models.FloatField(default=0, null=True, blank=True)   # ✅ cambiado a FloatField
    estado = models.CharField(max_length=20, default="Activo")

    def __str__(self):
        return f"{self.estudiante.nombre if self.estudiante else 'Sin estudiante'} inscrito en {self.maestria.nombre if self.maestria else 'Sin maestría'}"
