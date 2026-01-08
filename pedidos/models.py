# Create your models here.
from django.db import models
from productos.models import Producto

class Cliente(models.Model):
    TIPO_CLIENTE = [('local', 'Local'), ('turista', 'Turista')]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CLIENTE)

    def __str__(self):
        return self.nombre


class Pedido(models.Model):
    ESTADO_PEDIDO = [('pendiente', 'Pendiente'), ('enviado', 'Enviado'), ('entregado', 'Entregado')]

    FORMA_PAGO = [('efectivo', 'Efectivo'), ('transferencia', 'Transferencia')]

    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADO_PEDIDO)
    forma_pago = models.CharField(max_length=15, choices=FORMA_PAGO)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Pedido #{self.id}"


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)

    def subtotal(self):
        return self.cantidad * self.precio_unitario
