
from django.db import models
from django.utils import timezone


# Clase Guia - Tabla Guide
class Guia(models.Model):
    id = models.AutoField(primary_key=True)
    trackingNumber = models.CharField(max_length=15, unique=True)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    createdAt = models.DateField(default=timezone.localdate)
    updatedAt = models.DateTimeField(auto_now=True)
    currentStatus = models.CharField(max_length=20)

    class Meta:
        db_table = 'Guide'

    def __str__(self):
        return self.trackingNumber


# Clase Estatus - Tabla StatusHistory
class Estatus(models.Model):
    id = models.AutoField(primary_key=True)
    guideId = models.ForeignKey(
        Guia,
        on_delete=models.CASCADE,
        db_column='guideId',
        related_name='historial'
    )
    status = models.CharField(max_length=20)
    timestamp = models.DateTimeField(default=timezone.now)
    updatedBy = models.CharField(max_length=20)

    class Meta:
        db_table = 'StatusHistory'

    def __str__(self):
        return f'{self.guideId} - {self.status}'


# Clase Usuario - Tabla User
class Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    password = models.CharField(max_length=128)
    createdAt = models.DateField(default=timezone.localdate)
    updatedAt = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'User'

    def __str__(self):
        return self.name
