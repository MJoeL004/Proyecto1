"""Modelo ORM para sitios patrimoniales."""
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class SitioPatrimonialModelo(models.Model):
    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sitios_patrimoniales",
    )
    nombre = models.CharField(max_length=160)
    categoria = models.CharField(max_length=80)
    descripcion = models.TextField(blank=True)
    latitud = models.FloatField(
        validators=[MinValueValidator(-90.0), MaxValueValidator(90.0)]
    )
    longitud = models.FloatField(
        validators=[MinValueValidator(-180.0), MaxValueValidator(180.0)]
    )
    foto = models.ImageField(upload_to="sitios/%Y/%m/", blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "sitios_patrimoniales"
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.nombre} ({self.categoria})"
