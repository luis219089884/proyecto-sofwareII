from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    registro = models.IntegerField(unique=True)
    carrera = models.CharField(max_length=100, default="Sin carrera")   # ✅ default
    correo = models.EmailField(unique=True, default="sin_correo@example.com")  # ✅ default
    telefono = models.CharField(max_length=20, blank=True, null=True, default="")  # opcional
    estado = models.CharField(max_length=20, default="Activo")   # ✅ default

    def __str__(self):
        return f"{self.nombre} (Reg: {self.registro}, Carrera: {self.carrera})"
