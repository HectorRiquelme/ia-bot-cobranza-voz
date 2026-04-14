import React from 'react';
import { formatCLP } from '../api';

export default function Metricas({ data }) {
  if (!data) return null;
  return (
    <div className="metrics">
      <div className="metric-card">
        <h3>Total Deudores</h3>
        <div className="value">{data.total_deudores}</div>
      </div>
      <div className="metric-card accent-red">
        <h3>Deuda Total</h3>
        <div className="value">{formatCLP(data.total_deuda_clp)}</div>
      </div>
      <div className="metric-card accent-amber">
        <h3>% Contactados</h3>
        <div className="value">{data.porcentaje_contactados}%</div>
      </div>
      <div className="metric-card accent-purple">
        <h3>% Compromisos de Pago</h3>
        <div className="value">{data.porcentaje_compromisos}%</div>
      </div>
      <div className="metric-card accent-green">
        <h3>% Pagados</h3>
        <div className="value">{data.porcentaje_pagados}%</div>
      </div>
      <div className="metric-card">
        <h3>Pendientes</h3>
        <div className="value">{data.pendientes}</div>
      </div>
    </div>
  );
}
