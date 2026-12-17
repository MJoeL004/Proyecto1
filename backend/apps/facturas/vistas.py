"""Endpoints REST para facturas del usuario autenticado."""
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.facturas.casos_de_uso import (
    ActualizarFactura,
    CrearFactura,
    EliminarFactura,
    ListarFacturasUsuario,
    ObtenerFacturaUsuario,
)
from apps.facturas.permisos import EsPropietarioFactura
from apps.facturas.repositorio import RepositorioFacturasDjango
from apps.facturas.serializadores import FacturaEntradaSerializer, FacturaSalidaSerializer


class ListaCrearFacturasView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    @extend_schema(
        responses={200: FacturaSalidaSerializer(many=True)},
        summary="Listar facturas del usuario autenticado",
    )
    def get(self, request):
        facturas = ListarFacturasUsuario(RepositorioFacturasDjango()).ejecutar(
            request.user.id
        )
        return Response(
            FacturaSalidaSerializer(facturas, many=True).data,
            status=status.HTTP_200_OK,
        )

    @extend_schema(
        request=FacturaEntradaSerializer,
        responses={
            201: FacturaSalidaSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            409: OpenApiResponse(description="Número de factura duplicado."),
        },
        summary="Crear una factura con sus ítems",
    )
    def post(self, request):
        serializador = FacturaEntradaSerializer(data=request.data)
        serializador.is_valid(raise_exception=True)

        comprobante = serializador.validated_data.pop("comprobante", None)
        factura = CrearFactura(RepositorioFacturasDjango()).ejecutar(
            usuario_id=request.user.id,
            datos=serializador.validated_data,
            comprobante=comprobante,
        )
        return Response(
            FacturaSalidaSerializer(factura).data, status=status.HTTP_201_CREATED
        )


class DetalleFacturaView(APIView):
    permission_classes = [IsAuthenticated, EsPropietarioFactura]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def _obtener(self, request, factura_id: int):
        factura = ObtenerFacturaUsuario(RepositorioFacturasDjango()).ejecutar(
            request.user.id, factura_id
        )
        self.check_object_permissions(request, factura)
        return factura

    @extend_schema(
        responses={
            200: FacturaSalidaSerializer,
            404: OpenApiResponse(description="Factura no encontrada."),
        },
        summary="Obtener detalle de una factura",
    )
    def get(self, request, factura_id: int):
        factura = self._obtener(request, factura_id)
        return Response(
            FacturaSalidaSerializer(factura).data, status=status.HTTP_200_OK
        )

    @extend_schema(
        request=FacturaEntradaSerializer,
        responses={
            200: FacturaSalidaSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            404: OpenApiResponse(description="Factura no encontrada."),
        },
        summary="Actualizar una factura",
    )
    def put(self, request, factura_id: int):
        self._obtener(request, factura_id)
        serializador = FacturaEntradaSerializer(data=request.data)
        serializador.is_valid(raise_exception=True)

        comprobante = serializador.validated_data.pop("comprobante", None)
        factura = ActualizarFactura(RepositorioFacturasDjango()).ejecutar(
            usuario_id=request.user.id,
            factura_id=factura_id,
            datos=serializador.validated_data,
            comprobante=comprobante,
        )
        return Response(
            FacturaSalidaSerializer(factura).data, status=status.HTTP_200_OK
        )

    @extend_schema(
        request=FacturaEntradaSerializer,
        responses={
            200: FacturaSalidaSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            404: OpenApiResponse(description="Factura no encontrada."),
        },
        summary="Actualizar parcialmente una factura",
    )
    def patch(self, request, factura_id: int):
        self._obtener(request, factura_id)
        serializador = FacturaEntradaSerializer(data=request.data, partial=True)
        serializador.is_valid(raise_exception=True)

        comprobante = serializador.validated_data.pop("comprobante", None)
        factura = ActualizarFactura(RepositorioFacturasDjango()).ejecutar(
            usuario_id=request.user.id,
            factura_id=factura_id,
            datos=serializador.validated_data,
            comprobante=comprobante,
        )
        return Response(
            FacturaSalidaSerializer(factura).data, status=status.HTTP_200_OK
        )

    @extend_schema(
        responses={
            204: OpenApiResponse(description="Eliminada correctamente."),
            404: OpenApiResponse(description="Factura no encontrada."),
        },
        summary="Eliminar una factura",
    )
    def delete(self, request, factura_id: int):
        self._obtener(request, factura_id)
        EliminarFactura(RepositorioFacturasDjango()).ejecutar(
            usuario_id=request.user.id, factura_id=factura_id
        )
        return Response(status=status.HTTP_204_NO_CONTENT)
