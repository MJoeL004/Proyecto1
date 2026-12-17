"""Registro del módulo nucleo y conexión de RLS tras migrate."""
from django.apps import AppConfig
from django.db.models.signals import post_migrate


class NucleoConfig(AppConfig):
    name = "apps.nucleo"
    verbose_name = "Núcleo compartido"

    def ready(self):
        from apps.nucleo.seguridad_rls import activar_rls_en_todas_las_tablas

        post_migrate.connect(
            activar_rls_en_todas_las_tablas,
            sender=self,
            dispatch_uid="nucleo_activar_rls",
        )
