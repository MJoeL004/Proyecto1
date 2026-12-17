import React, { useState } from "react";
import {
  Pressable,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  View,
} from "react-native";
import { router } from "expo-router";
import { API_BASE_URL, guardarTokens } from "../services/api";
import { loginUsuario } from "../services/auth";

export default function LoginScreen() {
  const [modoRegistro, setModoRegistro] = useState(false);

  // Campos de login y registro
  const [username, setUsername] = useState("");
  const [cedula, setCedula] = useState("");
  const [nombre, setNombre] = useState("");
  const [correo, setCorreo] = useState("");
  const [password, setPassword] = useState("");

  const [errorMsg, setErrorMsg] = useState("");
  const [cargando, setCargando] = useState(false);

  const handleIngresar = async () => {
    setErrorMsg("");
    if (!username.trim() || !password) {
      setErrorMsg("Error: debes llenar usuario y contraseña.");
      return;
    }

    try {
      setCargando(true);
      await loginUsuario(username.trim(), password);
      router.replace("/facturas");
    } catch (error: any) {
      setErrorMsg(error?.message || "No se pudo iniciar sesión.");
    } finally {
      setCargando(false);
    }
  };

  const handleCrearCuenta = async () => {
    setErrorMsg("");

    if (!cedula.trim() || !nombre.trim() || !correo.trim() || !password.trim()) {
      setErrorMsg("Error: debes llenar Cédula, Nombre, Correo y Contraseña.");
      return;
    }

    if (!correo.includes("@")) {
      setErrorMsg("Error: ingresa un correo electrónico válido.");
      return;
    }

    const usuarioGenerado =
      username.trim() || correo.trim().split("@")[0].replace(/[^a-zA-Z0-9_]/g, "_") || `user_${cedula.trim()}`;

    try {
      setCargando(true);
      const res = await fetch(`${API_BASE_URL}/cuentas/registro/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          username: usuarioGenerado,
          email: correo.trim(),
          password,
          first_name: nombre.trim(),
          cedula: cedula.trim(),
        }),
      });

      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        throw new Error(data.detail || JSON.stringify(data) || "No se pudo crear la cuenta.");
      }

      if (data.access) {
        await guardarTokens(data.access, data.refresh);
      } else {
        await loginUsuario(usuarioGenerado, password);
      }

      router.replace("/facturas");
    } catch (error: any) {
      setErrorMsg(error?.message || "Error al crear la cuenta.");
    } finally {
      setCargando(false);
    }
  };

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <View style={styles.encabezado}>
        <Text style={styles.titulo}>LOGIN</Text>
        <Text style={styles.subtitulo}>
          {modoRegistro
            ? "Completa Cédula, Nombre, Correo y Contraseña para crear tu cuenta"
            : "Ingresa con tu cuenta o crea una nueva"}
        </Text>
      </View>

      <View style={styles.card}>
        {errorMsg ? (
          <View style={styles.errorBox}>
            <Text style={styles.errorTexto}>{errorMsg}</Text>
          </View>
        ) : null}

        {!modoRegistro ? (
          <>
            <Text style={styles.label}>Usuario</Text>
            <TextInput
              style={styles.input}
              value={username}
              onChangeText={setUsername}
              placeholder="Ej. admin_facturas"
              placeholderTextColor="#94a3b8"
              autoCapitalize="none"
            />

            <Text style={styles.label}>Contraseña</Text>
            <TextInput
              style={styles.input}
              value={password}
              onChangeText={setPassword}
              placeholder="Ingresa tu contraseña"
              placeholderTextColor="#94a3b8"
              secureTextEntry
            />

            <Pressable
              style={[styles.botonPrimario, cargando && styles.botonDeshabilitado]}
              onPress={handleIngresar}
              disabled={cargando}
            >
              <Text style={styles.textoBotonPrimario}>
                {cargando ? "Ingresando..." : "Ingresar"}
              </Text>
            </Pressable>

            <Pressable
              style={styles.botonSecundario}
              onPress={() => {
                setErrorMsg("");
                setModoRegistro(true);
              }}
              disabled={cargando}
            >
              <Text style={styles.textoBotonSecundario}>
                Crear cuenta (Cédula, Nombre, Correo y Contraseña)
              </Text>
            </Pressable>
          </>
        ) : (
          <>
            <Text style={styles.label}>Cédula *</Text>
            <TextInput
              style={styles.input}
              value={cedula}
              onChangeText={setCedula}
              placeholder="Ej. 1712345678"
              placeholderTextColor="#94a3b8"
              keyboardType="numeric"
            />

            <Text style={styles.label}>Nombre *</Text>
            <TextInput
              style={styles.input}
              value={nombre}
              onChangeText={setNombre}
              placeholder="Ej. Juan Pérez"
              placeholderTextColor="#94a3b8"
            />

            <Text style={styles.label}>Correo *</Text>
            <TextInput
              style={styles.input}
              value={correo}
              onChangeText={setCorreo}
              placeholder="Ej. juan@correo.com"
              placeholderTextColor="#94a3b8"
              keyboardType="email-address"
              autoCapitalize="none"
            />

            <Text style={styles.label}>Contraseña *</Text>
            <TextInput
              style={styles.input}
              value={password}
              onChangeText={setPassword}
              placeholder="Crea una contraseña"
              placeholderTextColor="#94a3b8"
              secureTextEntry
            />

            <Pressable
              style={[styles.botonPrimario, cargando && styles.botonDeshabilitado]}
              onPress={handleCrearCuenta}
              disabled={cargando}
            >
              <Text style={styles.textoBotonPrimario}>
                {cargando ? "Creando cuenta..." : "Crear cuenta"}
              </Text>
            </Pressable>

            <Pressable
              style={styles.botonSecundario}
              onPress={() => {
                setErrorMsg("");
                setModoRegistro(false);
              }}
              disabled={cargando}
            >
              <Text style={styles.textoBotonSecundario}>
                Ya tengo cuenta — Volver a Ingresar
              </Text>
            </Pressable>
          </>
        )}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flexGrow: 1,
    justifyContent: "center",
    padding: 20,
    backgroundColor: "#1d4ed8",
  },
  encabezado: {
    alignItems: "center",
    marginBottom: 20,
  },
  titulo: {
    fontSize: 34,
    fontWeight: "800",
    letterSpacing: 3,
    color: "#ffffff",
  },
  subtitulo: {
    fontSize: 13,
    color: "#dbeafe",
    marginTop: 6,
    textAlign: "center",
  },
  card: {
    gap: 10,
    padding: 20,
    borderRadius: 16,
    backgroundColor: "#ffffff",
    elevation: 4,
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
  label: {
    fontSize: 13,
    fontWeight: "700",
    color: "#0f172a",
    marginTop: 2,
  },
  input: {
    borderWidth: 1,
    borderColor: "#cbd5e1",
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 10,
    fontSize: 15,
    color: "#0f172a",
    backgroundColor: "#f8fafc",
  },
  botonPrimario: {
    marginTop: 8,
    backgroundColor: "#1d4ed8",
    paddingVertical: 13,
    borderRadius: 10,
    alignItems: "center",
  },
  botonDeshabilitado: {
    opacity: 0.6,
  },
  textoBotonPrimario: {
    color: "#ffffff",
    fontWeight: "700",
    fontSize: 15,
  },
  botonSecundario: {
    marginTop: 4,
    backgroundColor: "#eff6ff",
    borderWidth: 1,
    borderColor: "#1d4ed8",
    paddingVertical: 11,
    borderRadius: 10,
    alignItems: "center",
    paddingHorizontal: 10,
  },
  textoBotonSecundario: {
    color: "#1d4ed8",
    fontWeight: "700",
    fontSize: 13,
    textAlign: "center",
  },
});