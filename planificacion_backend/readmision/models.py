from django.db import models
from estudiante.models import Estudiante
from maestria.models import Maestria

class Readmision(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name="readmisiones", null=True, blank=True)
    maestria = models.ForeignKey(Maestria, on_delete=models.CASCADE, related_name="readmisiones", null=True, blank=True)
    motivo_abandono = models.TextField(null=True, blank=True)
    requisitos = models.TextField(null=True, blank=True)
    estado = models.CharField(
        max_length=20,
        choices=[
            ("solicitud", "Solicitud"),
            ("revision", "Revisión"),
            ("aceptado", "Aceptado"),
            ("rechazado", "Rechazado")
        ],
        default="solicitud"
    )
    fecha_solicitud = models.DateField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"Readmisión de {self.estudiante.nombre if self.estudiante else 'Sin estudiante'} en {self.maestria.nombre if self.maestria else 'N/A'}"
