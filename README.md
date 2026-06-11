# Mario Bros — Computer Vision

Controla un juego con gestos de mano usando la cámara web. Detecta landmarks con [MediaPipe Hand Landmarker](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker) y envía teclas al sistema con `pynput`.

## Requisitos

- [uv](https://docs.astral.sh/uv/) (gestor de entornos y dependencias)
- Python 3.13 (definido en `.python-version`)
- Cámara web
- Windows, macOS o Linux

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd mario-bros-computer-vision
```

### 2. Instalar dependencias con uv

```bash
uv sync
```

Esto crea el entorno virtual (`.venv`) e instala las dependencias definidas en `pyproject.toml`.

### 3. Descargar el modelo

El modelo de MediaPipe no se versiona en git. Descárgalo a la carpeta `models/`:

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force -Path models
Invoke-WebRequest `
  -Uri "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task" `
  -OutFile "models/hand_landmarker.task"
```

**macOS / Linux:**

```bash
mkdir -p models
curl -L -o models/hand_landmarker.task \
  https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

## Uso

Ejecuta la aplicación desde la carpeta `src` (los imports del proyecto asumen ese directorio como raíz):

```bash
cd src
uv run python main.py
```

Se abrirá una ventana con la imagen de la cámara y los landmarks de las manos. Pulsa `q` para salir.

### Controles (mano izquierda — mantener)

| Gesto | Tecla |
|-------|-------|
| Dedo índice arriba | ↑ |
| Dedo índice a la derecha | → |
| Puño | ↓ |

### Controles (mano derecha — pulsación)

| Gesto | Teclas |
|-------|--------|
| Pinch (pulgar + índice) | `X` (salto) |
| Power pinch | `X` + `Z` (salto + correr) |

## Estructura del proyecto

```
mario-bros-computer-vision/
├── models/              # Modelo MediaPipe (descargar localmente)
├── src/
│   ├── main.py          # Punto de entrada
│   ├── hands/           # Detección y reconocimiento de gestos
│   └── input/           # Mapeo de gestos a teclas
├── pyproject.toml
└── uv.lock
```
