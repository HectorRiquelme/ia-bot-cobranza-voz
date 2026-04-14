from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from .database import Base


class Deudor(Base):
    __tablename__ = "deudores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(200), nullable=False, index=True)
    telefono = Column(String(30), nullable=False)
    monto_clp = Column(Float, nullable=False)
    dias_mora = Column(Integer, nullable=False)
    script = Column(Text, nullable=True)
    audio_url = Column(String(300), nullable=True)
    estado = Column(String(30), nullable=False, default="pendiente")
    # pendiente | llamado | pagado | sin_respuesta | compromiso_pago
    ultima_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
