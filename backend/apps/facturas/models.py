"""Modelos ORM para facturas y sus líneas de detalle."""
from decimal import Decimal

from django.conf import settings
from django.db import models


class FacturaModelo(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        PAGADA = "PAGADA", "Pagada"
        ANULADA = "ANULADA", "Anulada"

    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="facturas",
    )
    numero = models.CharField(max_length=40)
    cliente_nombre = models.CharField(max_length=160)
    cliente_identificacion = models.CharField(max_length=30, blank=True)
    estado = models.CharField(
        max_length=15, choices=Estado.choices, default=Estado.PENDIENTE
    )
    tasa_iva = models.DecimalField(
        max_digits=5, decimal_places=4, default=Decimal("0.1500")
    )
    subtotal = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    impuesto = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    total = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    comprobante = models.ImageField(
        upload_to="facturas/%Y/%m/", blank=True, null=True
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "facturas"
        ordering = ["-creado_en"]
        constraints = [
            models.UniqueConstraint(
                fields=["propietario", "numero"],
                name="uq_factura_propietario_numero",
            )
        ]

    def __str__(self):
        return f"Factura {self.numero} - {self.cliente_nombre}"


class ItemFacturaModelo(models.Model):
    factura = models.ForeignKey(
        FacturaModelo,
        on_delete=models.CASCADE,
        related_name="items",
    )
    descripcion = models.CharField(max_length=200)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = "factura_items"
        ordering = ["id"]

    def __str__(self):
        return f"{self.descripcion} ({self.cantidad})"
