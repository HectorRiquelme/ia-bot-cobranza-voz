# Bot de Cobranza con Voz Sintetica (Mock)

Sistema de cobranza automatizada con voz sintetica simulada. Permite al
administrador cargar una lista de deudores, generar scripts de cobranza
personalizados por deudor, simular la generacion de audio con un servicio
TTS mock, y gestionar el resultado de cada llamada desde un panel.


## Pantallas

![bot-cobranza-tabla](docs/screenshots/bot-cobranza-tabla.png)

**Autor:** Hector Riquelme (GitHub: [HectorRiquelme](https://github.com/HectorRiquelme))

## Caracteristicas

- Backend Python + FastAPI con SQLite (SQLAlchemy).
- Frontend React (Vite).
- 50 deudores ficticios chilenos precargados con montos en CLP.
- Generador de scripts de cobranza personalizado segun dias de mora
  (tono amistoso / formal / urgente / prejuridico).
- Servicio TTS mock: genera un archivo WAV simulado por deudor (beep con
  frecuencia derivada del id) sin dependencias externas.
- Panel admin con:
  - Tabla de deudores con filtros (nombre, estado, rango de mora).
  - Player de audio integrado.
  - Botones para marcar resultado de llamada
    (Pagado / Compromiso de pago / Contactado / Sin respuesta / Reabrir).
  - Metricas: total deudores, deuda total, % contactados, % compromisos,
    % pagados, pendientes.
- Carga de deudores via CSV (columnas: `nombre,telefono,monto_clp,dias_mora`).

## Estructura del proyecto

```
01_bot_cobranza_voz_ia/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app + endpoints
│   │   ├── database.py          # Conexion SQLite + SQLAlchemy
│   │   ├── models.py            # Modelo Deudor
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── script_generator.py  # Generador de scripts personalizados
│   │   ├── tts_mock.py          # Servicio TTS mock (genera WAV)
│   │   └── seed_data.py         # 50 deudores chilenos mock
│   ├── data/
│   │   └── deudores_ejemplo.csv # CSV de ejemplo para carga
│   ├── static/audio/            # Audios WAV generados
│   ├── requirements.txt
│   └── run.py
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── main.jsx
    │   ├── api.js
    │   ├── styles.css
    │   └── components/
    │       ├── Metricas.jsx
    │       ├── Toolbar.jsx
    │       ├── TablaDeudores.jsx
    │       └── DetalleDeudor.jsx
    ├── index.html
    ├── vite.config.js
    └── package.json
```

## Requisitos

- Python 3.10+
- Node.js 18+ y npm

## Instalacion y ejecucion

### 1. Backend

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate
# Linux / Mac
source .venv/bin/activate

pip install -r requirements.txt
python run.py
```

El backend queda disponible en `http://localhost:8000`.
Documentacion interactiva (Swagger): `http://localhost:8000/docs`.

La base de datos SQLite y los 50 deudores mock se crean automaticamente
la primera vez que se levanta el servidor. Los archivos de audio WAV
quedan en `backend/static/audio/`.

### 2. Frontend

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

El frontend queda disponible en `http://localhost:5173`. Las rutas
`/api` y `/static` estan proxy-eadas al backend via Vite.

## Uso

1. Abrir `http://localhost:5173`.
2. Los 50 deudores mock aparecen precargados. Usar los filtros de la
   barra superior (nombre, estado, rango de dias de mora).
3. Hacer click en un deudor para ver su script generado y reproducir
   el audio simulado.
4. Marcar el resultado de la llamada con los botones
   (Pagado / Compromiso de pago / Contactado / Sin respuesta).
5. Las metricas en la parte superior se actualizan automaticamente.
6. Opcional: subir un CSV propio con el boton **Cargar CSV**
   (ver `backend/data/deudores_ejemplo.csv`).
7. Opcional: **Regenerar 50 mock** reemplaza todos los deudores por un
   nuevo set ficticio.

## Formato de CSV

```csv
nombre,telefono,monto_clp,dias_mora
Juan Perez Soto,+569 1234 5678,350000,12
Maria Lopez Araya,+569 8765 4321,1250000,45
```

## Endpoints principales

| Metodo | Ruta                                 | Descripcion                   |
|--------|--------------------------------------|-------------------------------|
| GET    | `/api/deudores`                      | Listar deudores (filtros)     |
| GET    | `/api/deudores/{id}`                 | Obtener deudor                |
| POST   | `/api/deudores/{id}/estado`          | Actualizar estado             |
| POST   | `/api/deudores/{id}/regenerar`       | Regenerar script y audio      |
| POST   | `/api/deudores/cargar-csv`           | Cargar CSV                    |
| POST   | `/api/deudores/generar-mock`         | Regenerar 50 deudores mock    |
| GET    | `/api/metricas`                      | Metricas agregadas            |

## Notas

- El servicio TTS es **simulado**: produce un WAV con un beep sintetizado
  localmente (sin llamadas a servicios externos).
- Todos los datos son ficticios. Los nombres, telefonos, RUTs y montos
  no corresponden a personas reales.
