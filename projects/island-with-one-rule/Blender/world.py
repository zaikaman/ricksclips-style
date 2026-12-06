from pathlib import Path

SETS = {}
SET_LIGHT = {}
MOVING_OBJECTS = []

for part in ('performance.py', 'environment.py', 'shore.py', 'sets.py'):
    source = Path('Blender') / part
    exec(compile(source.read_text(encoding='utf-8'), str(source), 'exec'))
