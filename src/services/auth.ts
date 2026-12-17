import { API_BASE_URL, guardarTokens, limpiarTokens } from "./api";

export async function loginUsuario(username: string, password: string) {
  const res = await fetch(`${API_BASE_URL}/cuentas/token/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });

  const data = await res.json();
  if (!res.ok) {
    throw new Error(data.detail || "Credenciales inválidas.");
  }

  await guardarTokens(data.access, data.refresh);
  return data;
}

export async function logoutUsuario() {
  await limpiarTokens();
}
