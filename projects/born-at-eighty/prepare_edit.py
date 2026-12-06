"""Trim the measured quiet centers in the chosen take and carry forward its word timings."""
import json
from pathlib import Path
import re
import subprocess

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
RATE = 48000
CUTS = [(2.650, 2.760), (6.044, 6.154), (9.830, 9.950), (12.877, 12.987),
        (15.688, 15.808), (18.173, 18.293),
        (32.730, 32.850), (35.651, 35.771)]


def tokens(word):
    return re.findall(r"[a-z]+(?:['’][a-z]+)?|\d+", word.lower().replace('’', "'"))


def align(approved, recognized):
    offset = 0
    result = []
    numbers = {'80': 'eighty', '40': 'forty', '10': 'ten'}
    for word in approved:
        matched = []
        observed = []
        expected = tokens(word)
        while len(observed) < len(expected) and offset < len(recognized):
            item = recognized[offset]
            matched.append(item)
            observed.extend(numbers.get(part, part) for part in tokens(item['w']))
            offset += 1
        if observed != expected:
            raise ValueError(f'Check the spoken wording at {word!r}: {observed!r}')
        start, end = matched[0]['s'], matched[-1]['e']
        if any(start < right and end > left for left, right in CUTS):
            raise ValueError(f'A quiet cut overlaps {word!r} at {start}–{end}')
        moved = lambda t: round(t - sum(right - left for left, right in CUTS if right <= t), 3)
        result.append({'w': word, 's': moved(start), 'e': moved(end)})
    if offset != len(recognized):
        raise ValueError('Check additional words at the end of the take.')
    return result


def main():
    script = re.sub(r'\[[^\]\r\n]+\]', '', (PROJECT / 'script.txt').read_text(encoding='utf-8')).split()
    recognized = json.loads((RAW / 'source-alignment/words.json').read_text(encoding='utf-8'))
    words = align(script, recognized)
    narration = RAW / 'elevenlabs-narration.mp3'
    audio = np.frombuffer(subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', str(narration), '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'
    ]), dtype='<f4')
    boundaries = [0, *(round(at * RATE) for gap in CUTS for at in gap), len(audio)]
    chunks = [audio[start:end].copy() for start, end in zip(boundaries[::2], boundaries[1::2])]
    fade = np.linspace(0, 1, RATE // 250)
    for before, after in zip(chunks, chunks[1:]):
        before[-len(fade):] *= fade[::-1]
        after[:len(fade)] *= fade
    edited = np.concatenate(chunks)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(RATE), '-i', '-',
                    '-c:a', 'pcm_s24le', str(RAW / 'narration-tightened.wav')], input=edited.tobytes(), check=True)
    (RAW / 'alignment').mkdir(exist_ok=True)
    (RAW / 'alignment/words.json').write_text(json.dumps(words, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Verified {len(words)} narrated words. Trimmed {(len(audio)-len(edited))/RATE:.3f}s. '
          f'Edited voice {len(edited)/RATE:.3f}s.')


if __name__ == '__main__':
    main()
