"""Rutas del módulo de sitios patrimoniales."""
from django.urls import path

from apps.sitios.vistas import DetalleSitioView, ListaCrearSitiosView

urlpatterns = [
    path("", ListaCrearSitiosView.as_view(), name="sitios-lista-crear"),
    path("<int:sitio_id>/", DetalleSitioView.as_view(), name="sitios-detalle"),
]
