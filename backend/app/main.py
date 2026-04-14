import csv
import io
import os
from typing import Optional, List

from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from . import models, schemas
from .script_generator import generar_script
from .tts_mock import generar_audio_mock
from .seed_data import generar_deudores_mock

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, "static")

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bot Cobranza Voz - Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


ESTADOS_VALIDOS = {
    "pendiente",
    "llamado",
    "pagado",
    "sin_respuesta",
    "compromiso_pago",
}


def _procesar_deudor(db: Session, deudor: models.Deudor):
    """Genera script y audio mock para un deudor."""
    script = generar_script(deudor)
    deudor.script = script
    audio_file = generar_audio_mock(deudor.id, script)
    deudor.audio_url = f"/static/audio/{audio_file}"
    db.commit()
    db.refresh(deudor)


@app.on_event("startup")
def seed_if_empty():
    from .database import SessionLocal
    db = SessionLocal()
    try:
        if db.query(models.Deudor).count() == 0:
            for d in generar_deudores_mock(50):
                deudor = models.Deudor(**d, estado="pendiente")
                db.add(deudor)
            db.commit()
            for deudor in db.query(models.Deudor).all():
                _procesar_deudor(db, deudor)
    finally:
        db.close()


@app.get("/")
def root():
    return {"mensaje": "API Bot Cobranza Voz activa", "version": "1.0.0"}


@app.get("/api/deudores", response_model=List[schemas.DeudorOut])
def listar_deudores(
    estado: Optional[str] = Query(None),
    nombre: Optional[str] = Query(None),
    mora_min: Optional[int] = Query(None),
    mora_max: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    q = db.query(models.Deudor)
    if estado and estado != "todos":
        q = q.filter(models.Deudor.estado == estado)
    if nombre:
        q = q.filter(models.Deudor.nombre.ilike(f"%{nombre}%"))
    if mora_min is not None:
        q = q.filter(models.Deudor.dias_mora >= mora_min)
    if mora_max is not None:
        q = q.filter(models.Deudor.dias_mora <= mora_max)
    return q.order_by(models.Deudor.dias_mora.desc()).all()


@app.get("/api/deudores/{deudor_id}", response_model=schemas.DeudorOut)
def obtener_deudor(deudor_id: int, db: Session = Depends(get_db)):
    deudor = db.query(models.Deudor).filter(models.Deudor.id == deudor_id).first()
    if not deudor:
        raise HTTPException(status_code=404, detail="Deudor no encontrado")
    return deudor


@app.post("/api/deudores/{deudor_id}/estado", response_model=schemas.DeudorOut)
def actualizar_estado(
    deudor_id: int,
    payload: schemas.EstadoUpdate,
    db: Session = Depends(get_db),
):
    if payload.estado not in ESTADOS_VALIDOS:
        raise HTTPException(
            status_code=400,
            detail=f"Estado invalido. Validos: {sorted(ESTADOS_VALIDOS)}",
        )
    deudor = db.query(models.Deudor).filter(models.Deudor.id == deudor_id).first()
    if not deudor:
        raise HTTPException(status_code=404, detail="Deudor no encontrado")
    deudor.estado = payload.estado
    db.commit()
    db.refresh(deudor)
    return deudor


@app.post("/api/deudores/{deudor_id}/regenerar", response_model=schemas.DeudorOut)
def regenerar_audio(deudor_id: int, db: Session = Depends(get_db)):
    deudor = db.query(models.Deudor).filter(models.Deudor.id == deudor_id).first()
    if not deudor:
        raise HTTPException(status_code=404, detail="Deudor no encontrado")
    _procesar_deudor(db, deudor)
    return deudor


@app.post("/api/deudores/cargar-csv", response_model=List[schemas.DeudorOut])
async def cargar_csv(
    archivo: UploadFile = File(...),
    reemplazar: bool = Query(False),
    db: Session = Depends(get_db),
):
    contenido = (await archivo.read()).decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(contenido))
    requeridos = {"nombre", "telefono", "monto_clp", "dias_mora"}
    if not requeridos.issubset({c.strip() for c in (reader.fieldnames or [])}):
        raise HTTPException(
            status_code=400,
            detail=f"CSV debe contener columnas: {sorted(requeridos)}",
        )

    if reemplazar:
        db.query(models.Deudor).delete()
        db.commit()

    creados = []
    for fila in reader:
        try:
            deudor = models.Deudor(
                nombre=fila["nombre"].strip(),
                telefono=fila["telefono"].strip(),
                monto_clp=float(fila["monto_clp"]),
                dias_mora=int(fila["dias_mora"]),
                estado="pendiente",
            )
        except (ValueError, KeyError) as e:
            raise HTTPException(status_code=400, detail=f"Fila invalida: {e}")
        db.add(deudor)
        db.commit()
        db.refresh(deudor)
        _procesar_deudor(db, deudor)
        creados.append(deudor)
    return creados


@app.post("/api/deudores/generar-mock", response_model=List[schemas.DeudorOut])
def generar_mock(reemplazar: bool = Query(True), db: Session = Depends(get_db)):
    if reemplazar:
        db.query(models.Deudor).delete()
        db.commit()
    for d in generar_deudores_mock(50):
        deudor = models.Deudor(**d, estado="pendiente")
        db.add(deudor)
    db.commit()
    todos = db.query(models.Deudor).all()
    for deudor in todos:
        _procesar_deudor(db, deudor)
    return todos


@app.get("/api/metricas", response_model=schemas.Metricas)
def metricas(db: Session = Depends(get_db)):
    total = db.query(models.Deudor).count()
    if total == 0:
        return schemas.Metricas(
            total_deudores=0,
            total_deuda_clp=0.0,
            porcentaje_contactados=0.0,
            porcentaje_compromisos=0.0,
            porcentaje_pagados=0.0,
            pendientes=0,
            llamados=0,
            pagados=0,
            sin_respuesta=0,
            compromisos_pago=0,
        )

    deudores = db.query(models.Deudor).all()
    total_deuda = sum(d.monto_clp for d in deudores)

    estados = {"pendiente": 0, "llamado": 0, "pagado": 0, "sin_respuesta": 0, "compromiso_pago": 0}
    for d in deudores:
        if d.estado in estados:
            estados[d.estado] += 1

    contactados = estados["llamado"] + estados["pagado"] + estados["compromiso_pago"] + estados["sin_respuesta"]

    return schemas.Metricas(
        total_deudores=total,
        total_deuda_clp=total_deuda,
        porcentaje_contactados=round(100.0 * contactados / total, 2),
        porcentaje_compromisos=round(100.0 * estados["compromiso_pago"] / total, 2),
        porcentaje_pagados=round(100.0 * estados["pagado"] / total, 2),
        pendientes=estados["pendiente"],
        llamados=estados["llamado"],
        pagados=estados["pagado"],
        sin_respuesta=estados["sin_respuesta"],
        compromisos_pago=estados["compromiso_pago"],
    )
