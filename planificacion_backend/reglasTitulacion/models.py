from django.db import models

# Create your models here.

class ReglaTitulacion(models.Model):
    id_rt = models.AutoField(primary_key=True)
    fecha_ini = models.DateField()
    fecha_fin = models.DateField()
    denominacion_titulo_academico = models.CharField(max_length=255)
    denominacion_provision_nacional = models.CharField(max_length=255)
    cred_o = models.SmallIntegerField()
    ht_o = models.SmallIntegerField()
    hp_o = models.SmallIntegerField()
    estado = models.IntegerField()
    tiene_acta = models.BooleanField()
    tiene_readmision = models.BooleanField()
    cred_normales = models.SmallIntegerField()
    cred_actualizacion = models.SmallIntegerField()
    tiempo_defensa = models.TimeField()

    def __str__(self):
        return self.denominacion_titulo_academico
