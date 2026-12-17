"""Rutas del módulo de facturas."""
from django.urls import path

from apps.facturas.vistas import DetalleFacturaView, ListaCrearFacturasView

urlpatterns = [
    path("", ListaCrearFacturasView.as_view(), name="facturas-lista-crear"),
    path("<int:factura_id>/", DetalleFacturaView.as_view(), name="facturas-detalle"),
]
