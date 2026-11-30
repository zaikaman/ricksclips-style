# Joins blender/parts/*.py (in name order) into one scene file that Blender runs.
#   python build.py                       -> scene.py from ALL parts
#   python build.py scene_a.py d1_a.py    -> scene_a.py from the core parts (a,b,c,d0,e,f) + only the listed set parts (d1_a.py ...)
import glob, os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'scene.py')
if not os.path.isabs(out): out = os.path.join(here, out)
only = sys.argv[2:]
parts = sorted(glob.glob(os.path.join(here, 'parts', '*.py')))
if only:
    parts = [p for p in parts if not re.match(r'd[1-9]', os.path.basename(p)) or os.path.basename(p) in only]
open(out, 'w', encoding='utf-8').write('\n'.join(open(p, encoding='utf-8').read() for p in parts))
print('built', out, 'from', [os.path.basename(p) for p in parts])
