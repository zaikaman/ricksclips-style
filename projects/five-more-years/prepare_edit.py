"""Prepare the revised mix from the original take with silence-only trims."""
import json
import math
from pathlib import Path
import runpy
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'Raw'
CLOCK = runpy.run_path(str(ROOT / 'Blender/edit_clock.py'))
EDITED = CLOCK['edited_time']
RATE = 48000

original = RAW / 'alignment/source-words.json'
alignment = RAW / 'alignment/words.json'
if not original.exists():
    original.write_bytes(alignment.read_bytes())
words = json.loads(original.read_text(encoding='utf-8-sig'))
samples = np.frombuffer(subprocess.check_output([
    'ffmpeg', '-v', 'error', '-i', str(RAW/'elevenlabs-narration.mp3'),
    '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-',
]), dtype='<f4').copy()
chunks = []
cursor = 0
fade = np.linspace(0, 1, round(.004 * RATE), dtype=np.float32)
for start, end in CLOCK['cut_intervals']():
    if any(start < word['s'] < word['e'] < end for word in words):
        raise ValueError(f'Pause edit {start:.3f}–{end:.3f} contains an entire aligned word.')
    first, last = round(start*RATE), round(end*RATE)
    if np.max(np.abs(samples[first:last])) > .012:
        raise ValueError(f'Pause edit at {start:.3f} crosses audible signal.')
    samples[first-len(fade):first] *= fade[::-1]
    samples[last:last+len(fade)] *= fade
    chunks.append(samples[cursor:first])
    cursor = last
take = np.concatenate([*chunks, samples[cursor:]])
destination = RAW / 'narration-tightened.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(RATE),
                '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', str(destination)],
               input=take.tobytes(), check=True)
for word in words:
    for key in ('s', 'e'):
        word[key] = round(EDITED(word[key]), 5)
alignment.write_text(json.dumps(words, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
spec_path = ROOT / 'Blender/project.json'
spec = json.loads(spec_path.read_text(encoding='utf-8-sig'))
spec['frames'] = math.ceil(len(take)*30/RATE)
spec_path.write_text(json.dumps(spec, indent=2)+'\n', encoding='utf-8')
subprocess.run([sys.executable, str(ROOT/'mix_assets.py')], check=True)
subprocess.run([sys.executable, str(ROOT.parents[1]/'tools/prepare_cinematic_audio.py'),
                str(ROOT), '--narration-edit', str(destination)], check=True)
print(f'{len(samples)/RATE:.3f}s original take, {len(take)/RATE:.3f}s edited take.')

