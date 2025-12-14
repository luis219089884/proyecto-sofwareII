from django.db import models

# Creacion del modelo .

class EntidadAcademica(models.Model):
    id_ea = models.AutoField(primary_key=True)
    id_dependiente = models.IntegerField(null=True, blank=True)
    id_alt = models.IntegerField(null=True, blank=True)
    tipo = models.IntegerField()
    lugar = models.IntegerField()
    nombre = models.CharField(max_length=255)
    sigla = models.CharField(max_length=255)
    sem_creacion = models.CharField(max_length=1)
    ano_creacion = models.SmallIntegerField()
    fecha_creacion = models.DateField()
    n_resol_creacion = models.CharField(max_length=255)
    id_contable = models.IntegerField()
    sem_fin = models.SmallIntegerField(null=True, blank=True)
    ano_fin = models.SmallIntegerField(null=True, blank=True)
    fecha_baja = models.DateField(null=True, blank=True)
    n_resol_baja = models.CharField(max_length=255, null=True, blank=True)
    estado = models.IntegerField()  # 1 = Activo, 0 = Inactivo

    def __str__(self):
        return self.nombre
