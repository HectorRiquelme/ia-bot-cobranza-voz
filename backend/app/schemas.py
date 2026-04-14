from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DeudorBase(BaseModel):
    nombre: str
    telefono: str
    monto_clp: float
    dias_mora: int


class DeudorCreate(DeudorBase):
    pass


class DeudorOut(DeudorBase):
    id: int
    script: Optional[str] = None
    audio_url: Optional[str] = None
    estado: str
    ultima_actualizacion: Optional[datetime] = None
    fecha_creacion: Optional[datetime] = None

    class Config:
        from_attributes = True


class EstadoUpdate(BaseModel):
    estado: str


class Metricas(BaseModel):
    total_deudores: int
    total_deuda_clp: float
    porcentaje_contactados: float
    porcentaje_compromisos: float
    porcentaje_pagados: float
    pendientes: int
    llamados: int
    pagados: int
    sin_respuesta: int
    compromisos_pago: int
