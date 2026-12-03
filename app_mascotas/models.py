from django.db import models

class Cita(models.Model):
    SERVICIOS = [('consulta', 'Consulta general'), ('vacunacion', 'Vacunación'), ('urgencia', 'Urgencia'), ('control', 'Control preventivo')]
    mascota = models.CharField(max_length=100)
    servicio = models.CharField(max_length=20, choices=SERVICIOS)
    fecha = models.DateField()
    hora = models.TimeField()
    creada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.mascota} · {self.get_servicio_display()} · {self.fecha}'
