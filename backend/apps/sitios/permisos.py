"""Permisos de propiedad para sitios patrimoniales."""
from rest_framework.permissions import BasePermission


class EsPropietarioSitio(BasePermission):
    def has_object_permission(self, request, view, obj):
        propietario_id = getattr(obj, "propietario_id", None)
        return propietario_id == request.user.id
