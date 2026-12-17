"""Serializadores para facturas y líneas de detalle."""
from django.conf import settings
from rest_framework import serializers

from apps.facturas.dominio import IVA_DEFECTO
from apps.facturas.models import FacturaModelo, ItemFacturaModelo


class ItemFacturaEntradaSerializer(serializers.Serializer):
    descripcion = serializers.CharField(max_length=200)
    cantidad = serializers.DecimalField(max_digits=10, decimal_places=2)
    precio_unitario = serializers.DecimalField(max_digits=12, decimal_places=2)


class ItemFacturaSalidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemFacturaModelo
        fields = ["id", "descripcion", "cantidad", "precio_unitario", "subtotal"]


class FacturaEntradaSerializer(serializers.Serializer):
    numero = serializers.CharField(max_length=40)
    cliente_nombre = serializers.CharField(max_length=160)
    cliente_identificacion = serializers.CharField(
        max_length=30, required=False, allow_blank=True, default=""
    )
    estado = serializers.ChoiceField(
        choices=FacturaModelo.Estado.choices,
        required=False,
        default=FacturaModelo.Estado.PENDIENTE,
    )
    tasa_iva = serializers.DecimalField(
        max_digits=5,
        decimal_places=4,
        required=False,
        default=IVA_DEFECTO,
    )
    items = ItemFacturaEntradaSerializer(many=True, required=False)
    comprobante = serializers.ImageField(required=False, allow_null=True, write_only=True)

    def validate_comprobante(self, archivo):
        if archivo is None:
            return archivo
        max_bytes = getattr(settings, "FOTO_MAX_BYTES", 2 * 1024 * 1024)
        if archivo.size > max_bytes:
            raise serializers.ValidationError(
                f"La imagen supera el tamaño máximo permitido de {max_bytes // (1024 * 1024)} MB."
            )
        return archivo


class FacturaSalidaSerializer(serializers.ModelSerializer):
    items = ItemFacturaSalidaSerializer(many=True, read_only=True)
    comprobante_url = serializers.SerializerMethodField()

    class Meta:
        model = FacturaModelo
        fields = [
            "id",
            "propietario_id",
            "numero",
            "cliente_nombre",
            "cliente_identificacion",
            "estado",
            "tasa_iva",
            "subtotal",
            "impuesto",
            "total",
            "comprobante_url",
            "items",
            "creado_en",
            "actualizado_en",
        ]

    def get_comprobante_url(self, obj):
        return obj.comprobante.url if obj.comprobante else None
