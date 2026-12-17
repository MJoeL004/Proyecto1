"""Permisos de propiedad sobre facturas."""
from rest_framework.permissions import BasePermission


class EsPropietarioFactura(BasePermission):
    def has_object_permission(self, request, view, obj):
        return getattr(obj, "propietario_id", None) == request.user.id
