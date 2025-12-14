from django.db import models
from estudiante.models import Estudiante
from modulosInscritos.models import ModuloInscrito

class Nota(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name="notas", null=True, blank=True)
    modulo_inscrito = models.ForeignKey(ModuloInscrito, on_delete=models.CASCADE, related_name="notas", null=True, blank=True)
    calificacion = models.FloatField(null=True, blank=True)   # ✅ cambiado a FloatField
    estado = models.CharField(max_length=20, default="Cursando")

    def __str__(self):
        est = self.estudiante.nombre if self.estudiante else "Sin estudiante"
        mod = self.modulo_inscrito.id if self.modulo_inscrito else "Sin módulo"
        return f"{est} - {mod}: {self.calificacion if self.calificacion is not None else 'Cursando'}"
