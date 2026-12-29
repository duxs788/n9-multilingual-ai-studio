import wave
import numpy as np

def prepare_audio(path):
    """Pass 16 kHz mono PCM16 directly to Whisper. Delegate other media to PyAV."""
    if str(path).lower().endswith('.wav'):
        try:
            with wave.open(str(path), 'rb') as source:
                if source.getparams()[:3] == (1, 2, 16000) and source.getcomptype() == 'NONE':
                    raw = source.readframes(source.getnframes())
                    return np.frombuffer(raw, dtype='<i2').astype(np.float32) / np.float32(32768)
        except (wave.Error, EOFError):
            pass
    return str(path)
