const BASE = '';

async function req(url, opts = {}) {
  const res = await fetch(BASE + url, opts);
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`${res.status}: ${text}`);
  }
  return res.json();
}

export const api = {
  listarDeudores(filtros = {}) {
    const qs = new URLSearchParams();
    if (filtros.estado && filtros.estado !== 'todos') qs.set('estado', filtros.estado);
    if (filtros.nombre) qs.set('nombre', filtros.nombre);
    if (filtros.mora_min != null && filtros.mora_min !== '') qs.set('mora_min', filtros.mora_min);
    if (filtros.mora_max != null && filtros.mora_max !== '') qs.set('mora_max', filtros.mora_max);
    const q = qs.toString();
    return req('/api/deudores' + (q ? '?' + q : ''));
  },
  obtenerDeudor(id) {
    return req(`/api/deudores/${id}`);
  },
  actualizarEstado(id, estado) {
    return req(`/api/deudores/${id}/estado`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ estado }),
    });
  },
  regenerar(id) {
    return req(`/api/deudores/${id}/regenerar`, { method: 'POST' });
  },
  metricas() {
    return req('/api/metricas');
  },
  generarMock() {
    return req('/api/deudores/generar-mock?reemplazar=true', { method: 'POST' });
  },
  async cargarCSV(file, reemplazar = false) {
    const fd = new FormData();
    fd.append('archivo', file);
    const res = await fetch(`/api/deudores/cargar-csv?reemplazar=${reemplazar}`, {
      method: 'POST',
      body: fd,
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  },
};

export function formatCLP(monto) {
  return '$' + Math.round(monto).toLocaleString('es-CL') + ' CLP';
}
