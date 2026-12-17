import React, { useState } from "react";
import { Alert, ScrollView, StyleSheet, Text, View } from "react-native";
import { router } from "expo-router";
import { crearFactura } from "../../services/facturas";
import { Boton } from "../../shared/components/Boton";
import { CampoTexto } from "../../shared/components/CampoTexto";
import { colores } from "../../shared/theme/colores";

export default function NuevaFacturaScreen() {
  const [numero, setNumero] = useState("");
  const [clienteNombre, setClienteNombre] = useState("");
  const [clienteIdentificacion, setClienteIdentificacion] = useState("");
  const [descripcion, setDescripcion] = useState("");
  const [cantidad, setCantidad] = useState("1");
  const [precioUnitario, setPrecioUnitario] = useState("");
  const [tasaIva, setTasaIva] = useState("0.15");
  const [guardando, setGuardando] = useState(false);

  const handleGuardar = async () => {
    if (!numero.trim() || !clienteNombre.trim() || !descripcion.trim() || !precioUnitario.trim()) {
      Alert.alert("Datos incompletos", "Completa número, cliente, ítem y precio unitario.");
      return;
    }

    try {
      setGuardando(true);
      await crearFactura({
        numero: numero.trim(),
        cliente_nombre: clienteNombre.trim(),
        cliente_identificacion: clienteIdentificacion.trim(),
        tasa_iva: tasaIva.trim() || "0.15",
        items: [
          {
            descripcion: descripcion.trim(),
            cantidad: cantidad.trim() || "1",
            precio_unitario: precioUnitario.trim(),
          },
        ],
      });
      router.back();
    } catch (error: any) {
      Alert.alert("Error al crear", error?.message || "No se pudo guardar la factura.");
    } finally {
      setGuardando(false);
    }
  };

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.titulo}>Nueva Factura</Text>

      <View style={styles.card}>
        <CampoTexto
          label="Número de factura"
          value={numero}
          onChangeText={setNumero}
          placeholder="FAC-001-000002"
        />
        <CampoTexto
          label="Cliente"
          value={clienteNombre}
          onChangeText={setClienteNombre}
          placeholder="Consumidor Final"
        />
        <CampoTexto
          label="RUC / Cédula (opcional)"
          value={clienteIdentificacion}
          onChangeText={setClienteIdentificacion}
          placeholder="9999999999999"
        />
        <CampoTexto
          label="Descripción del ítem"
          value={descripcion}
          onChangeText={setDescripcion}
          placeholder="Producto o servicio"
        />
        <CampoTexto
          label="Cantidad"
          value={cantidad}
          onChangeText={setCantidad}
          keyboardType="decimal-pad"
        />
        <CampoTexto
          label="Precio unitario"
          value={precioUnitario}
          onChangeText={setPrecioUnitario}
          keyboardType="decimal-pad"
          placeholder="25.00"
        />
        <CampoTexto
          label="Tasa IVA (ej. 0.15)"
          value={tasaIva}
          onChangeText={setTasaIva}
          keyboardType="decimal-pad"
        />

        <Boton
          titulo={guardando ? "Guardando..." : "Guardar factura"}
          onPress={handleGuardar}
          disabled={guardando}
        />
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flexGrow: 1,
    padding: 16,
    gap: 12,
    backgroundColor: colores?.fondo || "#f8fafc",
  },
  titulo: {
    fontSize: 22,
    fontWeight: "700",
    marginTop: 8,
    color: colores?.texto || "#0f172a",
  },
  card: {
    gap: 12,
    padding: 16,
    borderRadius: 12,
    backgroundColor: "#ffffff",
  },
});
