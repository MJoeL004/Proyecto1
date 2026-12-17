import React, { useCallback, useState } from "react";
import {
  ActivityIndicator,
  Alert,
  FlatList,
  Pressable,
  RefreshControl,
  StyleSheet,
  Text,
  View,
} from "react-native";
import { router, useFocusEffect } from "expo-router";
import { listarFacturas } from "../services/facturas";
import { logoutUsuario } from "../services/auth";
import { Boton } from "../shared/components/Boton";
import { colores } from "../shared/theme/colores";

interface FacturaItem {
  id: number;
  numero: string;
  cliente_nombre: string;
  estado: "PENDIENTE" | "PAGADA" | "ANULADA";
  subtotal: string;
  impuesto: string;
  total: string;
}

export default function FacturasListScreen() {
  const [facturas, setFacturas] = useState<FacturaItem[]>([]);
  const [cargando, setCargando] = useState(true);
  const [refrescando, setRefrescando] = useState(false);

  const cargar = async (esRefresh = false) => {
    try {
      if (esRefresh) setRefrescando(true);
      else setCargando(true);

      const data = await listarFacturas();
      setFacturas(Array.isArray(data) ? data : data.results || []);
    } catch (error: any) {
      Alert.alert("Error", error?.message || "No se pudieron cargar las facturas.");
    } finally {
      setCargando(false);
      setRefrescando(false);
    }
  };

  useFocusEffect(
    useCallback(() => {
      cargar(false);
    }, [])
  );

  const handleLogout = async () => {
    await logoutUsuario();
    router.replace("/");
  };

  if (cargando) {
    return (
      <View style={styles.centrado}>
        <ActivityIndicator size="large" />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.titulo}>Mis Facturas</Text>
        <Pressable onPress={handleLogout}>
          <Text style={styles.salir}>Salir</Text>
        </Pressable>
      </View>

      <Boton
        titulo="+ Nueva factura"
        onPress={() => router.push("/facturas/nuevo")}
      />

      <FlatList
        data={facturas}
        keyExtractor={(item) => String(item.id)}
        contentContainerStyle={styles.lista}
        refreshControl={
          <RefreshControl refreshing={refrescando} onRefresh={() => cargar(true)} />
        }
        ListEmptyComponent={
          <Text style={styles.vacio}>Aún no tienes facturas registradas.</Text>
        }
        renderItem={({ item }) => (
          <Pressable
            style={styles.itemCard}
            onPress={() => router.push(`/facturas/${item.id}`)}
          >
            <View style={styles.fila}>
              <Text style={styles.numero}>{item.numero}</Text>
              <Text style={styles.estado}>{item.estado}</Text>
            </View>
            <Text style={styles.cliente}>{item.cliente_nombre}</Text>
            <Text style={styles.total}>Total: ${item.total}</Text>
          </Pressable>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 16,
    gap: 12,
    backgroundColor: colores?.fondo || "#f8fafc",
  },
  centrado: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
  },
  header: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginTop: 8,
  },
  titulo: {
    fontSize: 22,
    fontWeight: "700",
    color: colores?.texto || "#0f172a",
  },
  salir: {
    color: "#dc2626",
    fontWeight: "600",
  },
  lista: {
    gap: 10,
    paddingBottom: 24,
  },
  vacio: {
    textAlign: "center",
    marginTop: 32,
    color: "#64748b",
  },
  itemCard: {
    padding: 14,
    borderRadius: 10,
    backgroundColor: "#ffffff",
    gap: 4,
    elevation: 1,
  },
  fila: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
  },
  numero: {
    fontWeight: "700",
    fontSize: 15,
  },
  estado: {
    fontSize: 12,
    fontWeight: "700",
    color: "#2563eb",
  },
  cliente: {
    color: "#334155",
  },
  total: {
    fontWeight: "700",
    marginTop: 4,
  },
});
