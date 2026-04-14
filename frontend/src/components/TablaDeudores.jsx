import React from 'react';
import { formatCLP } from '../api';

const ETIQUETAS = {
  pendiente: 'Pendiente',
  llamado: 'Llamado',
  pagado: 'Pagado',
  sin_respuesta: 'Sin Respuesta',
  compromiso_pago: 'Compromiso Pago',
};

function claseMora(dias) {
  if (dias >= 60) return 'mora-alta';
  if (dias >= 30) return 'mora-media';
  return 'mora-baja';
}

export default function TablaDeudores({ deudores, seleccionado, onSeleccionar }) {
  if (!deudores.length) {
    return <div className="empty">No hay deudores que coincidan con los filtros.</div>;
  }
  return (
    <div style={{ maxHeight: 620, overflowY: 'auto' }}>
      <table>
        <thead>
          <tr>
            <th>Nombre</th>
            <th>Telefono</th>
            <th>Monto</th>
            <th>Mora</th>
            <th>Estado</th>
          </tr>
        </thead>
        <tbody>
          {deudores.map((d) => (
            <tr
              key={d.id}
              className={seleccionado && seleccionado.id === d.id ? 'selected' : ''}
              onClick={() => onSeleccionar(d)}
            >
              <td>{d.nombre}</td>
              <td>{d.telefono}</td>
              <td>{formatCLP(d.monto_clp)}</td>
              <td className={claseMora(d.dias_mora)}>{d.dias_mora} dias</td>
              <td>
                <span className={`badge ${d.estado}`}>{ETIQUETAS[d.estado] || d.estado}</span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
