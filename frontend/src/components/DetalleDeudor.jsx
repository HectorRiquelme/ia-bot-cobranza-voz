import React from 'react';
import { formatCLP } from '../api';

export default function DetalleDeudor({ deudor, onCambioEstado, onRegenerar }) {
  if (!deudor) {
    return (
      <div className="card detail-panel">
        <h2>Detalle del deudor</h2>
        <div className="empty">Seleccione un deudor de la tabla para ver su script y audio.</div>
      </div>
    );
  }

  return (
    <div className="card detail-panel">
      <h2>{deudor.nombre}</h2>
      <div style={{ fontSize: 13, color: '#6b7280' }}>
        {deudor.telefono} &middot; {formatCLP(deudor.monto_clp)} &middot; {deudor.dias_mora} dias de mora
      </div>

      <h3>Script generado</h3>
      <div className="script-text">{deudor.script || 'Script no generado aun.'}</div>

      <h3>Audio (TTS mock)</h3>
      {deudor.audio_url ? (
        <audio key={deudor.audio_url} controls src={deudor.audio_url}>
          Su navegador no soporta el elemento audio.
        </audio>
      ) : (
        <div className="empty" style={{ padding: 12 }}>Audio no disponible.</div>
      )}

      <h3>Marcar resultado de llamada</h3>
      <div className="actions">
        <button className="success" onClick={() => onCambioEstado(deudor.id, 'pagado')}>
          Pagado
        </button>
        <button className="warning" onClick={() => onCambioEstado(deudor.id, 'compromiso_pago')}>
          Compromiso de pago
        </button>
        <button onClick={() => onCambioEstado(deudor.id, 'llamado')}>
          Contactado
        </button>
        <button className="danger" onClick={() => onCambioEstado(deudor.id, 'sin_respuesta')}>
          Sin respuesta
        </button>
        <button className="secondary" onClick={() => onCambioEstado(deudor.id, 'pendiente')}>
          Reabrir
        </button>
      </div>

      <div className="actions" style={{ marginTop: 16 }}>
        <button className="secondary" onClick={() => onRegenerar(deudor.id)}>
          Regenerar script y audio
        </button>
      </div>
    </div>
  );
}
