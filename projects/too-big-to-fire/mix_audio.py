"""Mix voice_tight.wav + real Mixkit music + ~66 timed real Mixkit SFX -> blender/mix.wav (-14 LUFS, -2 dBTP).
Targets (RULEBOOK C14-C17):
- Voice compressed ~3:1 (5-6 dB loudness range), zero clipped words
- Music bed continuous (2_comical -> mood shift at 59.4s to 644_upbeat_jazz), ~20 dB under voice
- SFX ~7.8 hits/10s, peaking ~12 dB under voice
- Ends 0.32s after last word ("directors." at 84.74s -> 85.067s = 2552 frames @ 30fps)
"""
import os, subprocess, wave, re, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
TOTAL_FRAMES = 2552
DUR = TOTAL_FRAMES / 30.0
N = int(round(DUR * SR))

def load_audio(path, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    if af: cmd += ["-af", af]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def rms_db(x):
    return 20.0 * np.log10(float(np.sqrt(np.mean(x ** 2))) + 1e-12)

def peak_db(x):
    return 20.0 * np.log10(float(np.max(np.abs(x))) + 1e-12)

# 1. Load & compress voice (~3:1, highpass 80 Hz)
v_raw = load_audio(
    os.path.join(HERE, "Raw", "voice_tight.wav"),
    af="highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=60:makeup=3"
)
voice = np.zeros((N, 2), np.float32)
voice[:min(N, len(v_raw))] = v_raw[:N]
# Normalize voice active RMS to -18 dBFS
active = np.abs(voice[:, 0]) > 0.01
v_rms = rms_db(voice[active])
voice *= 10 ** ((-18.0 - v_rms) / 20.0)
v_active_rms = rms_db(voice[active])
v_peak = peak_db(voice)
print(f"Voice active RMS: {v_active_rms:.2f} dBFS, peak: {v_peak:.2f} dBFS")

# 2. Music bed: 2_comical (0..59.4s) crossfading into 644_upbeat_jazz (59.4..85.07s)
m1 = load_audio(os.path.join(HERE, "sounds", "Music", "2_comical.mp3"))
m2 = load_audio(os.path.join(HERE, "sounds", "Music", "644_upbeat_jazz.mp3"))
# Match both music tracks to same RMS before mixing
m1 *= 10 ** ((-18.0 - rms_db(m1[:min(len(m1), SR * 60)])) / 20.0)
m2 *= 10 ** ((-18.0 - rms_db(m2[:min(len(m2), SR * 30)])) / 20.0)

def tile(arr, n):
    out = np.zeros((n, 2), np.float32)
    pos = 0
    while pos < n:
        c = min(len(arr), n - pos)
        out[pos:pos + c] = arr[:c]
        pos += c
    return out

music = np.zeros((N, 2), np.float32)
sw = int(59.4 * SR); xf = int(0.8 * SR)
m1_full = tile(m1, N); m2_full = tile(m2, N)
music[:sw] = m1_full[:sw]
fade = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
music[sw - xf:sw] = m1_full[sw - xf:sw] * (1 - fade) + m2_full[:xf] * fade
music[sw:] = m2_full[xf:xf + (N - sw)]
# Target music ~20 dB under voice active RMS (-38 dBFS)
music *= 10 ** (((v_active_rms - 20.0) - rms_db(music)) / 20.0)
# Subtle envelope ducking (-2 dB on speech peaks)
env = np.abs(voice[:, 0])
k = int(0.08 * SR)
env = np.convolve(env, np.ones(k, np.float32) / k, "same")
duck = 1.0 - 0.22 * np.clip(env / (np.percentile(env[active], 80) + 1e-6), 0, 1)
music *= duck[:, None]
# Smooth ending fade
ef = int(0.25 * SR)
music[-ef:] *= np.linspace(1, 0, ef, dtype=np.float32)[:, None]
print(f"Music RMS: {rms_db(music):.2f} dBFS  ({v_active_rms - rms_db(music):.1f} dB under voice)")

# 3. Real Mixkit SFX cues (~66 hits across 85s = 7.8 hits/10s), locked to Whisper word timestamps
SFX_DIR = os.path.join(HERE, "sounds", "SFX")
SFX_CACHE = {}
def get_sfx(fname, max_dur=None, trim_start=0.0):
    key = (fname, max_dur, trim_start)
    if key not in SFX_CACHE:
        a = load_audio(os.path.join(SFX_DIR, fname))
        i0 = int(trim_start * SR)
        if i0 < len(a): a = a[i0:]
        if max_dur is not None:
            m = int(max_dur * SR)
            if len(a) > m:
                a = a[:m].copy()
                f = min(m // 4, int(0.12 * SR))
                a[-f:] *= np.linspace(1, 0, f, np.float32)[:, None]
        pk = float(np.max(np.abs(a))) + 1e-9
        a = a / pk  # peak normalized to 0 dBFS
        SFX_CACHE[key] = a
    return SFX_CACHE[key]

sfx = np.zeros((N, 2), np.float32)
# (time_s, filename, rel_db_below_voice_peak, max_dur_s)
CUES = [
    # Hook: boots CEO out front door, 11 days later strolls back in
    (0.05,  "1492_cinematic_whoosh_fast_transition.mp3", -14, 0.7),
    (0.76,  "2149_cartoon_punch.mp3",                    -10, 0.8),  # "boots"
    (1.25,  "395_cartoon_falling_whistle.mp3",           -13, 1.1),  # flying down stairs
    (2.58,  "194_slamming_a_door.mp3",                   -11, 1.0),  # "door."
    (3.48,  "1489_air_woosh.mp3",                        -15, 0.7),  # "And 11 days later"
    (4.86,  "109_home_standard_ding_dong.mp3",           -14, 1.0),  # "strolls right back in"
    (5.70,  "931_service_bell.mp3",                      -14, 0.8),  # "in."
    # You see: Jensen Huang makes chips, leather jacket everywhere
    (6.40,  "2350_magic_sparkle_whoosh.mp3",             -14, 1.0),  # "You see" -> stage chip macro
    (8.06,  "600_achievement_bell.mp3",                  -13, 0.9),  # "chips"
    (9.30,  "939_christmas_magic_bell_hit.mp3",          -15, 0.9),  # "Earth runs on"
    (10.75, "1490_fast_whoosh_transition.mp3",           -15, 0.7),  # "wears one black leather jacket"
    (11.95, "2364_hard_pop_click.mp3",                   -14, 0.5),  # "leather jacket"
    (13.86, "1133_camera_shutter_click.mp3",             -13, 0.6),  # "Keynotes"
    (14.58, "3005_explainer_video_pops_whoosh_light_pop.mp3", -14, 0.7), # "Dinners"
    (15.65, "2889_funny_cartoon_fast_splat.mp3",         -13, 0.7),  # "shower"
    # Headlines hit: scandal, affair, staff, suspected spies
    (16.70, "432_reporters_crowd_and_camera_flashes.mp3",-14, 1.8),  # "Then the headlines hit"
    (17.32, "386_newspaper_falling_to_the_floor.mp3",    -12, 1.0),  # "hit."
    (18.38, "1133_camera_shutter_click.mp3",             -13, 0.6),  # "affair"
    (19.15, "675_cartoon_string_suspense.mp3",           -14, 1.4),  # "relationships with staff"
    (21.40, "1485_metal_hit_woosh.mp3",                  -14, 0.7),  # "U.S. intelligence"
    (22.10, "2182_wood_hard_hit.mp3",                    -11, 0.8),  # "suspected" stamp slam!
    (23.60, "2876_funny_fail_low_tone.mp3",              -13, 0.9),  # "Chinese spies"
    # Board panics, officially steps down, unofficially shoe in his back
    (25.02, "458_angry_male_crowd_ambience.mp3",         -15, 1.8),  # "The board panics"
    (25.44, "2880_clown_funny_sound.mp3",                -14, 0.9),  # "panics"
    (27.58, "2364_hard_pop_click.mp3",                   -15, 0.5),  # "steps down"
    (29.12, "1492_cinematic_whoosh_fast_transition.mp3", -14, 0.7),  # "Unofficially"
    (30.20, "395_cartoon_falling_whistle.mp3",           -13, 1.1),  # "down the front stairs"
    (31.84, "2149_cartoon_punch.mp3",                    -10, 0.7),  # "shoe in his back!"
    (32.34, "746_cartoon_dazzle_hit_and_birds.mp3",      -13, 1.0),  # impact stars
    # Never come back! Lock, chain, vending machine
    (33.10, "196_door_hard_shut.mp3",                    -11, 0.9),  # "And never come back!"
    (34.64, "2842_door_key_in_door_lock.mp3",            -12, 0.9),  # "lock the door"
    (35.48, "2858_gear_metallic_lock_sound.mp3",         -12, 0.9),  # "chain it"
    (36.12, "1523_heavy_sliding_door.mp3",               -12, 1.3),  # "shove a vending machine"
    (37.24, "2182_wood_hard_hit.mp3",                    -11, 0.7),  # vending machine thud
    # Stock chart drops so fast it literally catches fire! Below $4T. Yachts!
    (38.24, "1490_fast_whoosh_transition.mp3",           -14, 0.7),  # "Meanwhile"
    (39.08, "395_cartoon_falling_whistle.mp3",           -13, 1.0),  # "drops so fast"
    (40.68, "1343_fire_explosion.mp3",                   -11, 1.4),  # "catches fire!"
    (41.20, "1331_big_fire_flame_burning.mp3",           -15, 2.2),  # burning chart crackle
    (42.18, "759_glass_break_with_hammer_thud.mp3",      -11, 1.1),  # "Below 4 trillion" beam snap!
    (43.90, "1489_air_woosh.mp3",                        -15, 0.7),  # "Investors" -> marina
    (44.90, "744_trombone_disappoint.mp3",               -13, 1.1),  # "selling their yachts"
    (45.82, "2894_boing_hit_sound.mp3",                  -13, 0.8),  # "smaller yachts"
    # Giant red phone rings in boardroom. Wait, the president calls?
    (47.30, "1492_cinematic_whoosh_fast_transition.mp3", -14, 0.7),  # "Then a giant red phone"
    (48.20, "1357_old_telephone_ring.mp3",               -11, 1.6),  # "rings in the boardroom"
    (50.18, "2359_silly_pop_cluster.mp3",                -13, 0.6),  # "Wait,"
    (51.02, "1356_vintage_telephone_ringtone.mp3",       -13, 1.0),  # "president calls the board?"
    # Trump dials right into the meeting
    (52.30, "1490_fast_whoosh_transition.mp3",           -14, 0.7),  # "Trump dials" -> Oval
    (53.50, "2364_hard_pop_click.mp3",                   -14, 0.5),  # "meeting"
    (54.22, "2151_soft_quick_punch.mp3",                 -14, 0.6),  # "Spies?"
    (55.16, "2894_boing_hit_sound.mp3",                  -14, 0.7),  # "National security?"
    (56.40, "1489_air_woosh.mp3",                        -13, 0.6),  # "Forget it" wave off
    (57.20, "600_achievement_bell.mp3",                  -13, 0.9),  # "tremendous chip guy"
    (58.20, "2182_wood_hard_hit.mp3",                    -13, 0.7),  # "Bring him back"
    # Day 1, Day 5, Day 11, vending machine rolls away
    (59.52, "1046_bell_tick_tock_timer.mp3",             -13, 0.8),  # "Day 1"
    (60.40, "1046_bell_tick_tock_timer.mp3",             -13, 0.8),  # "Day 5"
    (61.50, "931_service_bell.mp3",                      -12, 0.8),  # "Day 11"
    (62.80, "1523_heavy_sliding_door.mp3",               -12, 1.3),  # "vending machine rolls away"
    # Jensen strolls through front doors, waves, "My bad"
    (65.04, "109_home_standard_ding_dong.mp3",           -13, 1.0),  # "Jensen strolls through front doors"
    (67.00, "424_crowd_laugh.mp3",                       -15, 1.3),  # "waves at the stunned staff"
    (68.66, "153_mouth_sipping_a_hot_small_drink.mp3",   -13, 0.7),  # "My bad" casual coffee sip
    (69.58, "2894_boing_hit_sound.mp3",                  -14, 0.7),  # "whole apology"
    # Stock shoots up 30%, straight through the ceiling!
    (70.95, "1714_fast_rocket_whoosh.mp3",               -11, 1.4),  # "stock shoots up"
    (71.76, "1991_casino_jackpot_alarm_and_coins.mp3",   -13, 1.6),  # "30%"
    (73.16, "759_glass_break_with_hammer_thud.mp3",      -10, 1.1),  # "through the ceiling!"
    (73.50, "403_stone_debris_falling.mp3",              -13, 1.2),  # ceiling tile debris
    # You see, kid who owns the only football
    (74.40, "1489_air_woosh.mp3",                        -14, 0.7),  # "You see" -> playground
    (76.22, "2894_boing_hit_sound.mp3",                  -13, 0.7),  # "football"
    (77.62, "2364_hard_pop_click.mp3",                   -14, 0.5),  # "rule"
    (79.24, "744_trombone_disappoint.mp3",               -14, 1.0),  # "nobody plays without his ball"
    # Finale: AI economy, one leather jacket outranks an entire board of directors
    (80.42, "2350_magic_sparkle_whoosh.mp3",             -13, 1.1),  # "AI economy" -> jacket throne
    (82.20, "939_christmas_magic_bell_hit.mp3",          -12, 1.1),  # "one leather jacket"
    (83.10, "1993_clinking_coins.mp3",                   -14, 1.6),  # coins rain
    (83.90, "518_small_group_cheer_and_applause.mp3",    -14, 1.1),  # "board of directors" finale!
]

for t0, fn, rel_db, mdur in CUES:
    clip = get_sfx(fn, max_dur=mdur)
    gain = 10 ** ((v_peak + rel_db) / 20.0)
    i = int(round(t0 * SR))
    j = min(N, i + len(clip))
    if i < N and j > i:
        sfx[i:j] += clip[:j - i] * gain

print(f"SFX cues placed: {len(CUES)} ({len(CUES)/(DUR/10):.1f} / 10s), SFX peak: {peak_db(sfx):.2f} dBFS ({v_peak - peak_db(sfx):.1f} dB under voice peak)")

raw_mix = voice + music + sfx
# Soft safety limiter before loudnorm
raw_mix = np.tanh(raw_mix * 0.92) / np.tanh(0.92)
raw_path = os.path.join(HERE, "Raw", "mix_pre.wav")
pcm = (np.clip(raw_mix, -1, 1) * 32767).astype(np.int16)
with wave.open(raw_path, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# 4. Master to -14 LUFS, true peak -2 dBTP (two-pass ffmpeg loudnorm)
out_path = os.path.join(HERE, "blender", "mix.wav")
p1 = subprocess.run([
    "ffmpeg", "-v", "info", "-i", raw_path,
    "-af", "loudnorm=I=-14:TP=-2:LRA=7:print_format=json", "-f", "null", "-"
], capture_output=True, text=True).stderr
m = re.search(r"\{[^{}]+\}", p1, re.S)
import json
st = json.loads(m.group(0))
af = (
    f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
    f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
)
p2 = subprocess.run([
    "ffmpeg", "-y", "-v", "info", "-i", raw_path, "-af", af, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", out_path
], capture_output=True, text=True)
# Verify final LUFS
vfy = subprocess.run([
    "ffmpeg", "-v", "info", "-i", out_path,
    "-af", "loudnorm=I=-14:TP=-2:LRA=7:print_format=json", "-f", "null", "-"
], capture_output=True, text=True).stderr
st2 = json.loads(re.search(r"\{[^{}]+\}", vfy, re.S).group(0))
print(f"FINAL {out_path} ({DUR:.2f}s / {TOTAL_FRAMES}f): I={st2['input_i']} LUFS, TP={st2['input_tp']} dBTP, LRA={st2['input_lra']} LU")
