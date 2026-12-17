import React, { useEffect, useState } from "react";
import {
  ActivityIndicator,
  Image,
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  View,
} from "react-native";
import * as ImagePicker from "expo-image-picker";
import { router, useLocalSearchParams } from "expo-router";
import { apiFetch } from "../../services/api";
import { actualizarEstadoFactura, eliminarFactura } from "../../services/facturas";

export default function DetalleFacturaScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const [factura, setFactura] = useState<any>(null);
  const [cargando, setCargando] = useState(true);
  const [errorMsg, setErrorMsg] = useState("");
  const [procesando, setProcesando] = useState(false);

  const cargarDetalle = async () => {
    try {
      setErrorMsg("");
      setCargando(true);
      const res = await apiFetch(`/facturas/${id}/`);
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.detail || "No se encontró la factura.");
      setFactura(data);
    } catch (error: any) {
      setErrorMsg(error?.message || "No se pudo cargar la factura.");
    } finally {
      setCargando(false);
    }
  };

  useEffect(() => {
    if (id) cargarDetalle();
  }, [id]);

  const cambiarEstado = async (nuevoEstado: "PENDIENTE" | "PAGADA" | "ANULADA") => {
    try {
      setErrorMsg("");
      setProcesando(true);
      const actualizada = await actualizarEstadoFactura(Number(id), nuevoEstado);
      setFactura(actualizada);
    } catch (error: any) {
      setErrorMsg(error?.message || "No se pudo actualizar el estado.");
    } finally {
      setProcesando(false);
    }
  };

  const adjuntarTransferencia = async () => {
    try {
      setErrorMsg("");
      const permiso = await ImagePicker.requestMediaLibraryPermissionsAsync();
      if (!permiso.granted) {
        setErrorMsg("Error: permite el acceso a la galería para subir el comprobante.");
        return;
      }

      const resultado = await ImagePicker.launchImageLibraryAsync({
        mediaTypes: ["images"],
        allowsEditing: true,
        quality: 0.8,
      });

      if (!resultado.canceled && resultado.assets.length > 0) {
        setProcesando(true);
        const actualizada = await actualizarEstadoFactura(
          Number(id),
          factura?.estado || "PAGADA",
          resultado.assets[0].uri
        );
        setFactura(actualizada);
      }
    } catch (error: any) {
      setErrorMsg(error?.message || "No se pudo adjuntar la transferencia.");
    } finally {
      setProcesando(false);
    }
  };

  const handleEliminar = async () => {
    try {
      setErrorMsg("");
      setProcesando(true);
      await eliminarFactura(Number(id));
      router.back();
    } catch (error: any) {
      setErrorMsg(error?.message || "No se pudo eliminar la factura.");
      setProcesando(false);
    }
  };

  if (cargando) {
    return (
      <View style={styles.centrado}>
        <ActivityIndicator size="large" color="#1d4ed8" />
      </View>
    );
  }

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.titulo}>
        {factura ? `Factura ${factura.numero}` : "Detalle de Factura"}
      </Text>

      {errorMsg ? (
        <View style={styles.errorBox}>
          <Text style={styles.errorTexto}>{errorMsg}</Text>
        </View>
      ) : null}

      {factura ? (
        <>
          <View style={styles.card}>
            <Text style={styles.estado}>Estado: {factura.estado}</Text>
            <Text style={styles.dato}>Cliente: {factura.cliente_nombre}</Text>
            <Text style={styles.dato}>Cédula/RUC: {factura.cliente_identificacion || "-"}</Text>
            <Text style={styles.dato}>Subtotal: ${factura.subtotal}</Text>
            <Text style={styles.dato}>IVA: ${factura.impuesto}</Text>
            <Text style={styles.total}>Total: ${factura.total}</Text>

            {factura.comprobante_url ? (
              <Image
                source={{ uri: factura.comprobante_url }}
                style={styles.imagen}
                resizeMode="cover"
              />
            ) : (
              <Text style={styles.sinImg}>Sin imagen de transferencia adjunta</Text>
            )}
          </View>

          <View style={styles.acciones}>
            <Pressable
              style={styles.botonAzul}
              onPress={() => cambiarEstado("PAGADA")}
              disabled={procesando}
            >
              <Text style={styles.textoBlanco}>Marcar PAGADA</Text>
            </Pressable>

            <Pressable
              style={styles.botonNaranja}
              onPress={() => cambiarEstado("ANULADA")}
              disabled={procesando}
            >
              <Text style={styles.textoBlanco}>Marcar ANULADA</Text>
            </Pressable>

            <Pressable
              style={styles.botonSecundario}
              onPress={adjuntarTransferencia}
              disabled={procesando}
            >
              <Text style={styles.textoAzul}>Subir comprobante / transferencia</Text>
            </Pressable>

            <Pressable
              style={styles.botonRojo}
              onPress={handleEliminar}
              disabled={procesando}
            >
              <Text style={styles.textoBlanco}>Eliminar factura</Text>
            </Pressable>

            <Pressable style={styles.botonGris} onPress={() => router.back()}>
              <Text style={styles.textoGris}>Volver</Text>
            </Pressable>
          </View>
        </>
      ) : (
        <Pressable style={styles.botonGris} onPress={() => router.back()}>
          <Text style={styles.textoGris}>Volver</Text>
        </Pressable>
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flexGrow: 1,
    padding: 16,
    gap: 12,
    backgroundColor: "#f1f5f9",
  },
  centrado: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
  },
  titulo: {
    fontSize: 22,
    fontWeight: "800",
    marginTop: 8,
    color: "#0f172a",
  },
  errorBox: {
    backgroundColor: "#fef2f2",
    borderWidth: 1,
    borderColor: "#ef4444",
    borderRadius: 10,
    padding: 10,
  },
  errorTexto: {
    color: "#b91c1c",
    fontWeight: "700",
    fontSize: 13,
  },
  card: {
    padding: 16,
    borderRadius: 14,
    backgroundColor: "#ffffff",
    gap: 6,
    elevation: 2,
  },
  estado: {
    fontWeight: "800",
    color: "#1d4ed8",
    fontSize: 15,
  },
  dato: {
    color: "#1e293b",
    fontSize: 14,
  },
  total: {
    fontWeight: "800",
    fontSize: 17,
    color: "#0f172a",
    marginTop: 4,
  },
  imagen: {
    width: "100%",
    height: 180,
    borderRadius: 10,
    marginTop: 8,
  },
  sinImg: {
    color: "#64748b",
    fontStyle: "italic",
    marginTop: 6,
  },
  acciones: {
    gap: 10,
  },
  botonAzul: {
    backgroundColor: "#1d4ed8",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  botonNaranja: {
    backgroundColor: "#d97706",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  botonSecundario: {
    backgroundColor: "#eff6ff",
    borderWidth: 1,
    borderColor: "#1d4ed8",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  botonRojo: {
    backgroundColor: "#dc2626",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  botonGris: {
    backgroundColor: "#e2e8f0",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  textoBlanco: {
    color: "#ffffff",
    fontWeight: "700",
    fontSize: 14,
  },
  textoAzul: {
    color: "#1d4ed8",
    fontWeight: "700",
    fontSize: 14,
  },
  textoGris: {
    color: "#334155",
    fontWeight: "700",
    fontSize: 14,
  },
});