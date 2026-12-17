import { apiFetch } from "./api";

export interface ItemFacturaInput {
  descripcion: string;
  cantidad: string;
  precio_unitario: string;
}

export interface CrearFacturaInput {
  numero: string;
  cliente_nombre: string;
  cliente_identificacion: string;
  estado?: "PENDIENTE" | "PAGADA" | "ANULADA";
  tasa_iva?: string;
  items: ItemFacturaInput[];
  comprobanteUri?: string | null;
  comprobanteNombre?: string;
  comprobanteTipo?: string;
}

function extraerError(data: any, fallback: string): string {
  if (!data) return fallback;
  if (typeof data === "string") return data;
  if (data.detail) return String(data.detail);
  const mensajes: string[] = [];
  for (const [campo, valor] of Object.entries(data)) {
    if (Array.isArray(valor)) {
      mensajes.push(`${campo}: ${valor.join(", ")}`);
    } else if (typeof valor === "string") {
      mensajes.push(`${campo}: ${valor}`);
    }
  }
  return mensajes.length > 0 ? mensajes.join("\n") : JSON.stringify(data);
}

export async function listarFacturas() {
  const res = await apiFetch("/facturas/");
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(extraerError(data, "No se pudieron cargar las facturas."));
  }
  return data;
}

export async function crearFactura(payload: CrearFacturaInput) {
  let body: BodyInit;

  if (payload.comprobanteUri) {
    const formData = new FormData();
    formData.append("numero", payload.numero);
    formData.append("cliente_nombre", payload.cliente_nombre);
    formData.append("cliente_identificacion", payload.cliente_identificacion);
    formData.append("estado", payload.estado || "PENDIENTE");
    formData.append("tasa_iva", payload.tasa_iva || "0.15");
    formData.append("items", JSON.stringify(payload.items));

    const nombreArchivo = payload.comprobanteNombre || "transferencia.jpg";
    const tipoMime = payload.comprobanteTipo || "image/jpeg";

    formData.append("comprobante", {
      uri: payload.comprobanteUri,
      name: nombreArchivo,
      type: tipoMime,
    } as any);

    body = formData;
  } else {
    body = JSON.stringify({
      numero: payload.numero,
      cliente_nombre: payload.cliente_nombre,
      cliente_identificacion: payload.cliente_identificacion,
      estado: payload.estado || "PENDIENTE",
      tasa_iva: payload.tasa_iva || "0.15",
      items: payload.items,
    });
  }

  const res = await apiFetch("/facturas/", {
    method: "POST",
    body,
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(extraerError(data, "No se pudo crear la factura."));
  }
  return data;
}

export async function actualizarEstadoFactura(
  facturaId: number,
  estado: "PENDIENTE" | "PAGADA" | "ANULADA",
  comprobanteUri?: string | null
) {
  let body: BodyInit;

  if (comprobanteUri) {
    const formData = new FormData();
    formData.append("estado", estado);
    formData.append("comprobante", {
      uri: comprobanteUri,
      name: `transferencia_${facturaId}.jpg`,
      type: "image/jpeg",
    } as any);
    body = formData;
  } else {
    body = JSON.stringify({ estado });
  }

  const res = await apiFetch(`/facturas/${facturaId}/`, {
    method: "PATCH",
    body,
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(extraerError(data, "No se pudo actualizar el estado."));
  }
  return data;
}

export async function eliminarFactura(facturaId: number) {
  const res = await apiFetch(`/facturas/${facturaId}/`, {
    method: "DELETE",
  });
  if (!res.ok && res.status !== 204) {
    const data = await res.json().catch(() => ({}));
    throw new Error(extraerError(data, "No se pudo eliminar la factura."));
  }
}