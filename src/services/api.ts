import AsyncStorage from "@react-native-async-storage/async-storage";

// Cambia esta IP por la IPv4 de tu PC en la red local (o usa EXPO_PUBLIC_API_URL)
export const API_BASE_URL =
  process.env.EXPO_PUBLIC_API_URL || "http://192.168.1.50:8000/api";

const ACCESS_KEY = "auth_access_token";
const REFRESH_KEY = "auth_refresh_token";

export async function guardarTokens(access: string, refresh?: string) {
  await AsyncStorage.setItem(ACCESS_KEY, access);
  if (refresh) {
    await AsyncStorage.setItem(REFRESH_KEY, refresh);
  }
}

export async function limpiarTokens() {
  await AsyncStorage.multiRemove([ACCESS_KEY, REFRESH_KEY]);
}

export async function obtenerAccessToken() {
  return AsyncStorage.getItem(ACCESS_KEY);
}

async function refrescarAccessToken(): Promise<string | null> {
  const refresh = await AsyncStorage.getItem(REFRESH_KEY);
  if (!refresh) return null;

  const res = await fetch(`${API_BASE_URL}/cuentas/token/refresh/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh }),
  });

  if (!res.ok) {
    await limpiarTokens();
    return null;
  }

  const data = await res.json();
  if (data.access) {
    await AsyncStorage.setItem(ACCESS_KEY, data.access);
    return data.access;
  }
  return null;
}

export async function apiFetch(path: string, options: RequestInit = {}, reintento = true) {
  const token = await obtenerAccessToken();
  const headers = new Headers(options.headers || {});

  if (!(options.body instanceof FormData) && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  let response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers,
  });

  if (response.status === 401 && reintento) {
    const nuevoToken = await refrescarAccessToken();
    if (nuevoToken) {
      headers.set("Authorization", `Bearer ${nuevoToken}`);
      response = await fetch(`${API_BASE_URL}${path}`, {
        ...options,
        headers,
      });
    }
  }

  return response;
}
