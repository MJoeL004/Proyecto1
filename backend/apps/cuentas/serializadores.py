"""Serializadores de entrada y salida para cuentas."""
from django.contrib.auth import get_user_model
from rest_framework import serializers

Usuario = get_user_model()


class RegistroSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ["id", "username", "email", "date_joined"]
        read_only_fields = ["id", "username", "email", "date_joined"]
