"""Servicio TTS mock que genera un archivo WAV con un beep simple.

No usa librerias externas: escribe manualmente un WAV PCM de 16-bit mono.
Cada deudor recibe un archivo distinto con una frecuencia derivada de su id.
"""

import math
import os
import struct
import wave

AUDIO_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "static",
    "audio",
)
os.makedirs(AUDIO_DIR, exist_ok=True)


def _generar_beep_wav(path: str, freq: float = 440.0, dur_seg: float = 2.0, sample_rate: int = 22050):
    n_samples = int(dur_seg * sample_rate)
    amplitude = 16000
    with wave.open(path, "w") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        frames = bytearray()
        for i in range(n_samples):
            # Envolvente simple (fade in/out) para evitar clics
            env = 1.0
            fade = int(sample_rate * 0.05)
            if i < fade:
                env = i / fade
            elif i > n_samples - fade:
                env = (n_samples - i) / fade
            val = int(amplitude * env * math.sin(2 * math.pi * freq * i / sample_rate))
            frames += struct.pack("<h", val)
        wav.writeframes(bytes(frames))


def generar_audio_mock(deudor_id: int, script: str) -> str:
    """Genera un archivo WAV simulado para un deudor. Retorna el nombre del archivo."""
    filename = f"deudor_{deudor_id}.wav"
    path = os.path.join(AUDIO_DIR, filename)
    # Frecuencia pseudo-aleatoria segun id y largo del script para variedad
    base = 300 + ((deudor_id * 37) % 500)
    dur = min(2.5, 1.2 + (len(script) % 80) / 100.0)
    _generar_beep_wav(path, freq=float(base), dur_seg=dur)
    return filename


def ruta_audio(filename: str) -> str:
    return os.path.join(AUDIO_DIR, filename)
