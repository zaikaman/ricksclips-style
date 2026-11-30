# Blender stage, part 4a: set registry + story events.  (THE 11-DAY FIRING)
# Every set file (d1_*.py, d2_*.py, ...) registers itself here:
#   SET_X['hq'] = 0; G = grp('set_hq', (0, 0, 0)); SETS['hq'] = G; SET_LOOK['hq'] = (sky_hex, sky_strength, sun_energy, sun_rgb[, extra_dict])
#   ANIM['hq'] = my_anim_fn            # called every frame while the set is on screen: my_anim_fn(f)
#   PREVIEW_CAMS['hq'] = [{'pos': [...], 'look': [...], 'fov': 40}, ...]   # world coords (incl. the set's X offset)
# extra_dict keys (all optional): 'sun_rot': (x_deg, y_deg, z_deg), 'fill': area-fill energy, 'exposure': view exposure
# Story events: EV['name'] = frame number, exported from story.js (data/events.json). ev('name') returns 1e9 if missing (= never).
# Preview overrides:  --ev lock=10,crash=0   and  --pf 40  (the frame used for animation in --preview mode)
SETS = {}; SET_X = {}; SET_LOOK = {}; ANIM = {}; PREVIEW_CAMS = {}
EV = {}
_evp = os.path.join(DATA, 'events.json')
if os.path.exists(_evp): EV.update(json.load(open(_evp)))
for _kv in arg('--ev', '').split(','):
    if '=' in _kv: _k, _v = _kv.split('='); EV[_k.strip()] = int(_v)
def ev(name, default=1e9): return EV.get(name, default)
def since(f, name):            # frames since the event (negative before it)
    return f - ev(name)
def prog(f, name, dur):        # 0..1 progress of an event that lasts `dur` frames
    return clamp01((f - ev(name)) / float(max(1, dur)))
def clamp01(x): return max(0.0, min(1.0, x))
def smooth01(t): t = clamp01(t); return t * t * t * (t * (t * 6 - 15) + 10)
def text_mat(name, fallback='#e9e1d2'):
    """Material from web/tex_*.js texture `name` (exported to data/tex/name.png). Unlit so signs stay readable."""
    p = os.path.join(DATA, 'tex', name + '.png')
    return mat_tex(name, unlit=True) if os.path.exists(p) else mat_toon(fallback)
def text_mat_alpha(name, fallback='#e9e1d2'):
    p = os.path.join(DATA, 'tex', name + '.png')
    return mat_tex(name, alpha=True, unlit=True) if os.path.exists(p) else mat_toon(fallback)
def animate_sets(f, setname):
    fn = ANIM.get(setname)
    if fn: fn(f)
