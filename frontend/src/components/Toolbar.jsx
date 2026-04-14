import React, { useRef } from 'react';

export default function Toolbar({ filtros, setFiltros, onCargarCSV, onRegenerarMock, loading }) {
  const fileRef = useRef();

  return (
    <div className="toolbar">
      <label>Buscar:</label>
      <input
        placeholder="Nombre..."
        value={filtros.nombre}
        onChange={(e) => setFiltros({ ...filtros, nombre: e.target.value })}
      />

      <label>Estado:</label>
      <select
        value={filtros.estado}
        onChange={(e) => setFiltros({ ...filtros, estado: e.target.value })}
      >
        <option value="todos">Todos</option>
        <option value="pendiente">Pendiente</option>
        <option value="llamado">Llamado</option>
        <option value="compromiso_pago">Compromiso Pago</option>
        <option value="pagado">Pagado</option>
        <option value="sin_respuesta">Sin Respuesta</option>
      </select>

      <label>Mora min:</label>
      <input
        type="number"
        style={{ width: 80 }}
        value={filtros.mora_min}
        onChange={(e) => setFiltros({ ...filtros, mora_min: e.target.value })}
      />
      <label>Mora max:</label>
      <input
        type="number"
        style={{ width: 80 }}
        value={filtros.mora_max}
        onChange={(e) => setFiltros({ ...filtros, mora_max: e.target.value })}
      />

      <div style={{ flex: 1 }} />

      <input
        ref={fileRef}
        type="file"
        accept=".csv"
        style={{ display: 'none' }}
        onChange={(e) => {
          if (e.target.files[0]) {
            onCargarCSV(e.target.files[0]);
            e.target.value = '';
          }
        }}
      />
      <button
        className="secondary"
        disabled={loading}
        onClick={() => fileRef.current && fileRef.current.click()}
      >
        Cargar CSV
      </button>
      <button disabled={loading} onClick={onRegenerarMock}>
        Regenerar 50 mock
      </button>
    </div>
  );
}
