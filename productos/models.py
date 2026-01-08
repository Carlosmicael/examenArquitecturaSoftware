from django.db import models

# Create your models here.
from django.db import models

class Artesana(models.Model):
    nombre = models.CharField(max_length=100)
    comunidad = models.CharField(max_length=100, blank=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre


class TipoArtesania(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    tipo = models.ForeignKey(TipoArtesania, on_delete=models.PROTECT)
    nombre = models.CharField(max_length=100)
    diseno = models.TextField()
    materiales = models.TextField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField()
    artesana = models.ForeignKey(Artesana, on_delete=models.PROTECT)
    destacado = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre
