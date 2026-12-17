"""Seguridad a nivel de fila (RLS) en Supabase."""
from django.db import connections

TABLAS_EXCLUIDAS = {"spatial_ref_sys"}


def activar_rls_en_todas_las_tablas(sender, using="default", **kwargs):
    conexion = connections[using]
    if conexion.vendor != "postgresql":
        return

    with conexion.cursor() as cursor:
        for tabla in conexion.introspection.table_names(cursor):
            if tabla in TABLAS_EXCLUIDAS:
                continue
            cursor.execute(
                f"ALTER TABLE {conexion.ops.quote_name(tabla)} ENABLE ROW LEVEL SECURITY"
            )
