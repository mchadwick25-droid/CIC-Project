"""Word timings for a brief's audio, run locally: python align.py AUDIO.mp3 words.json"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', sys.argv[1], '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
model = WhisperModel('small.en', device='cpu', compute_type='int8')
segments, _ = model.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False)
words = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segments for w in s.words]
json.dump(words, open(sys.argv[2], 'w'))
print(len(words), 'words')
