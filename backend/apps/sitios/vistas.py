"""Endpoints REST para sitios patrimoniales del usuario autenticado."""
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.sitios.casos_de_uso import (
    ActualizarSitioPatrimonial,
    CrearSitioPatrimonial,
    EliminarSitioPatrimonial,
    ListarSitiosUsuario,
    ObtenerSitioUsuario,
)
from apps.sitios.permisos import EsPropietarioSitio
from apps.sitios.repositorio import RepositorioSitiosDjango
from apps.sitios.serializadores import SitioPatrimonialSerializer


class ListaCrearSitiosView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    @extend_schema(
        responses={200: SitioPatrimonialSerializer(many=True)},
        summary="Listar sitios patrimoniales del usuario autenticado",
    )
    def get(self, request):
        sitios = ListarSitiosUsuario(RepositorioSitiosDjango()).ejecutar(request.user.id)
        datos = SitioPatrimonialSerializer(sitios, many=True).data
        return Response(datos, status=status.HTTP_200_OK)

    @extend_schema(
        request=SitioPatrimonialSerializer,
        responses={
            201: SitioPatrimonialSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
        },
        summary="Crear un sitio patrimonial",
    )
    def post(self, request):
        serializador = SitioPatrimonialSerializer(data=request.data)
        serializador.is_valid(raise_exception=True)

        foto = serializador.validated_data.pop("foto", None)
        sitio = CrearSitioPatrimonial(RepositorioSitiosDjango()).ejecutar(
            usuario_id=request.user.id,
            datos=serializador.validated_data,
            foto=foto,
        )
        return Response(
            SitioPatrimonialSerializer(sitio).data, status=status.HTTP_201_CREATED
        )


class DetalleSitioView(APIView):
    permission_classes = [IsAuthenticated, EsPropietarioSitio]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def _obtener_sitio(self, request, sitio_id: int):
        sitio = ObtenerSitioUsuario(RepositorioSitiosDjango()).ejecutar(
            request.user.id, sitio_id
        )
        self.check_object_permissions(request, sitio)
        return sitio

    @extend_schema(
        responses={
            200: SitioPatrimonialSerializer,
            404: OpenApiResponse(description="Sitio no encontrado."),
        },
        summary="Obtener detalle de un sitio patrimonial",
    )
    def get(self, request, sitio_id: int):
        sitio = self._obtener_sitio(request, sitio_id)
        return Response(SitioPatrimonialSerializer(sitio).data, status=status.HTTP_200_OK)

    @extend_schema(
        request=SitioPatrimonialSerializer,
        responses={
            200: SitioPatrimonialSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            404: OpenApiResponse(description="Sitio no encontrado."),
        },
        summary="Actualizar un sitio patrimonial",
    )
    def put(self, request, sitio_id: int):
        self._obtener_sitio(request, sitio_id)
        serializador = SitioPatrimonialSerializer(data=request.data)
        serializador.is_valid(raise_exception=True)

        foto = serializador.validated_data.pop("foto", None)
        limpiar_foto = "foto" in request.data and request.data["foto"] in ("", None, "null")
        sitio = ActualizarSitioPatrimonial(RepositorioSitiosDjango()).ejecutar(
            usuario_id=request.user.id,
            sitio_id=sitio_id,
            datos=serializador.validated_data,
            foto=foto,
            limpiar_foto=limpiar_foto,
        )
        return Response(SitioPatrimonialSerializer(sitio).data, status=status.HTTP_200_OK)

    @extend_schema(
        request=SitioPatrimonialSerializer,
        responses={
            200: SitioPatrimonialSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            404: OpenApiResponse(description="Sitio no encontrado."),
        },
        summary="Actualizar parcialmente un sitio patrimonial",
    )
    def patch(self, request, sitio_id: int):
        self._obtener_sitio(request, sitio_id)
        serializador = SitioPatrimonialSerializer(data=request.data, partial=True)
        serializador.is_valid(raise_exception=True)

        foto = serializador.validated_data.pop("foto", None)
        limpiar_foto = "foto" in request.data and request.data["foto"] in ("", None, "null")
        sitio = ActualizarSitioPatrimonial(RepositorioSitiosDjango()).ejecutar(
            usuario_id=request.user.id,
            sitio_id=sitio_id,
            datos=serializador.validated_data,
            foto=foto,
            limpiar_foto=limpiar_foto,
        )
        return Response(SitioPatrimonialSerializer(sitio).data, status=status.HTTP_200_OK)

    @extend_schema(
        responses={
            204: OpenApiResponse(description="Eliminado correctamente."),
            404: OpenApiResponse(description="Sitio no encontrado."),
        },
        summary="Eliminar un sitio patrimonial",
    )
    def delete(self, request, sitio_id: int):
        self._obtener_sitio(request, sitio_id)
        EliminarSitioPatrimonial(RepositorioSitiosDjango()).ejecutar(
            usuario_id=request.user.id, sitio_id=sitio_id
        )
        return Response(status=status.HTTP_204_NO_CONTENT)

