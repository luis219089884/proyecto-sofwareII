from django.db import models

# Create your models here.

class Historico(models.Model):
    id_om = models.IntegerField()
    id_convalidacion = models.IntegerField()
    id_persona = models.IntegerField()
    id_oe = models.IntegerField()
    id_materia = models.IntegerField()
    id_origen = models.IntegerField()
    id_grupo = models.IntegerField()
    estado_nota = models.CharField(max_length=50)
    nota = models.FloatField()

    def __str__(self):
        return f"Histórico {self.id}"
