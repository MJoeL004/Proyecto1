"""Rutas del módulo de cuentas."""
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.cuentas.vistas import PerfilView, RegistroView

urlpatterns = [
    path("registro/", RegistroView.as_view(), name="cuenta-registro"),
    path("token/", TokenObtainPairView.as_view(), name="token-obtener"),
    path("token/refrescar/", TokenRefreshView.as_view(), name="token-refrescar"),
    path("perfil/", PerfilView.as_view(), name="cuenta-perfil"),
]
