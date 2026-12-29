import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

from audio_input import prepare_audio
from subtitle_core import export


class AudioInputTests(unittest.TestCase):
    def test_pcm16_and_fallback(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'test.wav'
            for rate in [16000, 44100]:
                with wave.open(str(path), 'wb') as out:
                    out.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
                    out.writeframes(np.array([-32768, 0, 16384], dtype='<i2').tobytes())
                result = prepare_audio(path)
                if rate == 16000:
                    self.assertEqual(result.dtype, np.float32)
                    np.testing.assert_array_equal(result, [-1, 0, 0.5])
                else:
                    self.assertEqual(result, str(path))

    def test_txt_preserves_segments(self):
        rows = [dict(start=0, end=1, text='Good morning.'),
                dict(start=1, end=2, text='Testing.')]
        self.assertEqual(export(rows, 'txt'), 'Good morning.\nTesting.')
