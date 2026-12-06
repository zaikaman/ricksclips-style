"""Tighten verified quiet gaps while preserving the selected take at full speed."""
import json
import math
from pathlib import Path
import re
import subprocess

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
RATE = 48_000


def align_words():
    expected = re.sub(r'\[[^\]\r\n]+\]', '', (PROJECT / 'script.txt').read_text(encoding='utf-8')).split()
    recognized = json.loads((RAW / 'source-alignment/words.json').read_text(encoding='utf-8'))

    def letters(value):
        return re.sub(r'[^a-z0-9]', '', value.lower())

    words = []
    cursor = 0
    for word in expected:
        wanted = letters(word).replace('fourthousandeuro', '4000euro')
        start = recognized[cursor]['s']
        seen = ''
        while len(seen) < len(wanted) and cursor < len(recognized):
            seen += letters(recognized[cursor]['w'])
            cursor += 1
        if wanted != seen:
            raise ValueError(f'Check the spoken wording near {word!r}: heard {seen!r}')
        words.append({'w': word, 's': start, 'e': recognized[cursor - 1]['e']})
    if cursor != len(recognized):
        raise ValueError('Check the spoken words at the end of the take.')
    return words


def main():
    source = RAW / 'elevenlabs-narration.mp3'
    words = align_words()
    audio = np.frombuffer(subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', str(source), '-ac', '1', '-ar', str(RATE), '-f', 'f32le', '-'
    ]), dtype='<f4')
    log = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(source), '-af',
                          'silencedetect=n=-43dB:d=0.20', '-f', 'null', '-'],
                         capture_output=True, text=True, check=True).stderr
    silent = zip(re.findall(r'silence_start: ([\d.]+)', log), re.findall(r'silence_end: ([\d.]+)', log))
    cuts = []
    for quiet_start, quiet_end in silent:
        for before, after in zip(words, words[1:]):
            left = max(float(quiet_start) + .048, before['e'] + .021)
            right = min(float(quiet_end) - .048, after['s'] - .021)
            if right - left >= .062:
                cuts.append((round(left * RATE), round(right * RATE)))
    cuts.sort()
    assert all(right < next_left for (_, right), (next_left, _) in zip(cuts, cuts[1:]))
    stop = min(len(audio), round((words[-1]['e'] + .32) * RATE))
    boundaries = [0, *(at for gap in cuts for at in gap), stop]
    chunks = [audio[left:right].copy() for left, right in zip(boundaries[::2], boundaries[1::2])]
    fade = np.linspace(0, 1, RATE // 250)
    for before, after in zip(chunks, chunks[1:]):
        before[-len(fade):] *= fade[::-1]
        after[:len(fade)] *= fade
    chunks[-1][-len(fade):] *= fade[::-1]
    edited = np.concatenate(chunks)

    def moved(time):
        return round(time - sum(end - start for start, end in cuts if end <= round(time * RATE)) / RATE, 3)

    for word in words:
        word['s'], word['e'] = moved(word['s']), moved(word['e'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar',
                    str(RATE), '-i', '-', '-c:a', 'pcm_s24le', str(RAW / 'narration-tightened.wav')],
                   input=edited.tobytes(), check=True)
    (RAW / 'alignment').mkdir(exist_ok=True)
    (RAW / 'alignment/words.json').write_text(json.dumps(words, indent=2) + '\n', encoding='utf-8')
    spec_path = PROJECT / 'Blender/project.json'
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    spec['frames'] = math.ceil(len(edited) * 30 / RATE)
    spec_path.write_text(json.dumps(spec, indent=2) + '\n', encoding='utf-8')
    print(f"Verified {len(words)} words, cut {(len(audio)-len(edited))/RATE:.3f}s, picture {spec['frames']/30:.3f}s.")


if __name__ == '__main__':
    main()
