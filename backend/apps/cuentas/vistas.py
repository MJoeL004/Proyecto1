"""Endpoints HTTP para registro y perfil de usuario."""
from django.contrib.auth import get_user_model
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import status
from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.cuentas.casos_de_uso import RegistrarUsuario
from apps.cuentas.dominio import DatosRegistro
from apps.cuentas.permisos import EsPropietarioPerfil
from apps.cuentas.repositorio import RepositorioUsuariosDjango
from apps.cuentas.serializadores import RegistroSerializer, UsuarioSerializer

Usuario = get_user_model()


class RegistroView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "registro"

    @extend_schema(
        request=RegistroSerializer,
        responses={
            201: UsuarioSerializer,
            400: OpenApiResponse(description="Datos no válidos."),
            409: OpenApiResponse(description="El nombre de usuario ya existe."),
        },
        summary="Registrar una cuenta nueva",
    )
    def post(self, request):
        serializador = RegistroSerializer(data=request.data)
        serializador.is_valid(raise_exception=True)

        caso_uso = RegistrarUsuario(RepositorioUsuariosDjango())
        usuario = caso_uso.ejecutar(
            DatosRegistro(
                username=serializador.validated_data["username"],
                email=serializador.validated_data["email"],
                password=serializador.validated_data["password"],
            )
        )
        salida = UsuarioSerializer(usuario)
        return Response(salida.data, status=status.HTTP_201_CREATED)


class PerfilView(RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated, EsPropietarioPerfil]

    def get_object(self):
        return self.request.user
