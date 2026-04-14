import React, { useEffect, useState, useCallback } from 'react';
import { api } from './api';
import Metricas from './components/Metricas';
import TablaDeudores from './components/TablaDeudores';
import DetalleDeudor from './components/DetalleDeudor';
import Toolbar from './components/Toolbar';

export default function App() {
  const [deudores, setDeudores] = useState([]);
  const [metricas, setMetricas] = useState(null);
  const [seleccionado, setSeleccionado] = useState(null);
  const [filtros, setFiltros] = useState({
    nombre: '',
    estado: 'todos',
    mora_min: '',
    mora_max: '',
  });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState(null);

  const mostrarToast = (msg) => {
    setToast(msg);
    setTimeout(() => setToast(null), 2500);
  };

  const cargar = useCallback(async () => {
    setLoading(true);
    try {
      const [lista, met] = await Promise.all([
        api.listarDeudores(filtros),
        api.metricas(),
      ]);
      setDeudores(lista);
      setMetricas(met);
      if (seleccionado) {
        const actualizado = lista.find((d) => d.id === seleccionado.id);
        if (actualizado) setSeleccionado(actualizado);
      }
    } catch (e) {
      mostrarToast('Error al cargar datos: ' + e.message);
    } finally {
      setLoading(false);
    }
  }, [filtros, seleccionado]);

  useEffect(() => {
    cargar();
  }, [filtros]);

  const handleCambioEstado = async (id, estado) => {
    try {
      const actualizado = await api.actualizarEstado(id, estado);
      setSeleccionado(actualizado);
      mostrarToast('Estado actualizado');
      cargar();
    } catch (e) {
      mostrarToast('Error: ' + e.message);
    }
  };

  const handleRegenerar = async (id) => {
    try {
      const actualizado = await api.regenerar(id);
      setSeleccionado(actualizado);
      mostrarToast('Script y audio regenerados');
    } catch (e) {
      mostrarToast('Error: ' + e.message);
    }
  };

  const handleCargarCSV = async (file) => {
    setLoading(true);
    try {
      await api.cargarCSV(file, false);
      mostrarToast('CSV cargado correctamente');
      cargar();
    } catch (e) {
      mostrarToast('Error al cargar CSV: ' + e.message);
    } finally {
      setLoading(false);
    }
  };

  const handleRegenerarMock = async () => {
    if (!confirm('Esto reemplazara todos los deudores con 50 nuevos mocks. Continuar?')) return;
    setLoading(true);
    try {
      await api.generarMock();
      setSeleccionado(null);
      mostrarToast('50 deudores mock generados');
      cargar();
    } catch (e) {
      mostrarToast('Error: ' + e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="top">
        <h1>Panel de Cobranza Automatizada</h1>
        <p>Sistema con voz sintetica simulada (TTS mock) - Contexto chileno, montos en CLP</p>
      </header>

      <Metricas data={metricas} />

      <Toolbar
        filtros={filtros}
        setFiltros={setFiltros}
        onCargarCSV={handleCargarCSV}
        onRegenerarMock={handleRegenerarMock}
        loading={loading}
      />

      <div className="layout">
        <div className="card">
          <h2>Deudores ({deudores.length})</h2>
          <TablaDeudores
            deudores={deudores}
            seleccionado={seleccionado}
            onSeleccionar={setSeleccionado}
          />
        </div>

        <DetalleDeudor
          deudor={seleccionado}
          onCambioEstado={handleCambioEstado}
          onRegenerar={handleRegenerar}
        />
      </div>

      {toast && <div className="toast">{toast}</div>}
    </div>
  );
}
