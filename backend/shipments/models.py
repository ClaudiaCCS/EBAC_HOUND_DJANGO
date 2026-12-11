
from django.db import models


class Guide(models.Model):
    ESTADOS = [
        (0, 'Cancelada'),
        (1, 'Pendiente'),
        (2, 'En tránsito'),
        (3, 'Entregada'),
    ]

    guia = models.CharField(max_length=50, unique=True)
    origen = models.CharField(max_length=150)
    destino = models.CharField(max_length=150)
    destinatario = models.CharField(max_length=150)
    fecha = models.DateField()
    estado = models.IntegerField(choices=ESTADOS, default=1)

    def __str__(self):
        return self.guia


class HistoryEntry(models.Model):
    guia = models.ForeignKey(
        Guide,
        on_delete=models.CASCADE,
        related_name='historial'
    )
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.IntegerField(choices=Guide.ESTADOS)

    def __str__(self):
        return f'{self.guia.guia} - {self.get_estado_display()}'
