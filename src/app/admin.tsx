import { useRouter } from "expo-router";
import React from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";

export default function AdminRouteScreen() {
  const router = useRouter();

  return (
    <View style={styles.container}>
      <View style={styles.card}>
        <Text style={styles.tag}>RUTA: /admin</Text>
        <Text style={styles.title}>Panel de Administrador Contable</Text>
        <Text style={styles.subtitle}>
          Gestión de cuentas, cierre contable, auditoría de asientos y roles.
        </Text>

        <View style={styles.statsRow}>
          <View style={styles.statBox}>
            <Text style={styles.statLabel}>Debe</Text>
            <Text style={styles.statValue}>$48,920.00</Text>
          </View>
          <View style={styles.statBox}>
            <Text style={styles.statLabel}>Haber</Text>
            <Text style={styles.statValue}>$48,920.00</Text>
          </View>
        </View>

        <Pressable style={styles.backBtn} onPress={() => router.push("/")}>
          <Text style={styles.backBtnText}>← Volver al login (index)</Text>
        </Pressable>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#F3F6FA",
    justifyContent: "center",
    alignItems: "center",
    padding: 20,
  },
  card: {
    width: "100%",
    maxWidth: 460,
    backgroundColor: "#FFFFFF",
    borderRadius: 16,
    padding: 24,
    borderWidth: 1,
    borderColor: "#E2E8F0",
  },
  tag: {
    alignSelf: "flex-start",
    backgroundColor: "#0F2942",
    color: "#34D399",
    fontSize: 12,
    fontWeight: "700",
    paddingHorizontal: 10,
    paddingVertical: 4,
    borderRadius: 6,
    marginBottom: 12,
  },
  title: {
    fontSize: 22,
    fontWeight: "700",
    color: "#0F2942",
  },
  subtitle: {
    fontSize: 13,
    color: "#64748B",
    marginTop: 6,
    marginBottom: 18,
  },
  statsRow: {
    flexDirection: "row",
    gap: 12,
    marginBottom: 20,
  },
  statBox: {
    flex: 1,
    backgroundColor: "#F8FAFC",
    borderWidth: 1,
    borderColor: "#E2E8F0",
    borderRadius: 12,
    padding: 14,
  },
  statLabel: {
    fontSize: 12,
    color: "#64748B",
    fontWeight: "600",
  },
  statValue: {
    fontSize: 16,
    color: "#0F766E",
    fontWeight: "700",
    marginTop: 4,
  },
  backBtn: {
    backgroundColor: "#0F2942",
    paddingVertical: 12,
    borderRadius: 10,
    alignItems: "center",
  },
  backBtnText: {
    color: "#FFFFFF",
    fontWeight: "700",
    fontSize: 14,
  },
});
