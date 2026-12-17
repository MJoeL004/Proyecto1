"""Serializadores para sitios patrimoniales."""
from django.conf import settings
from rest_framework import serializers


class SitioPatrimonialSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    propietario_id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=160)
    categoria = serializers.CharField(max_length=80)
    descripcion = serializers.CharField(required=False, allow_blank=True, default="")
    latitud = serializers.FloatField(min_value=-90.0, max_value=90.0)
    longitud = serializers.FloatField(min_value=-180.0, max_value=180.0)
    foto = serializers.ImageField(required=False, allow_null=True, write_only=True)
    foto_url = serializers.CharField(read_only=True, allow_null=True)
    creado_en = serializers.CharField(read_only=True, allow_null=True)
    actualizado_en = serializers.CharField(read_only=True, allow_null=True)

    def validate_foto(self, archivo):
        if archivo is None:
            return archivo
        max_bytes = getattr(settings, "FOTO_MAX_BYTES", 2 * 1024 * 1024)
        if archivo.size > max_bytes:
            raise serializers.ValidationError(
                f"La imagen supera el tamaño máximo permitido de {max_bytes // (1024 * 1024)} MB."
            )
        return archivo
