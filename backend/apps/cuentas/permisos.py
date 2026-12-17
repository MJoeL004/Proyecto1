"""Políticas de acceso para recursos de cuentas."""
from rest_framework.permissions import BasePermission


class EsPropietarioPerfil(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj == request.user
