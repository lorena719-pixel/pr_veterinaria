from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    telefono = models.CharField(max_length=30)
    correo = models.EmailField(unique=True)
    direccion = models.CharField(max_length=220)
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre
