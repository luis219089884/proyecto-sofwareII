from django.db import models

# Create your models here.

class Cargo(models.Model):
    cargo = models.CharField(max_length=100)
    especificarCargo = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return f"{self.cargo} ({self.especificarCargo})" if self.especificarCargo else self.cargo
