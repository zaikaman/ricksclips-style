"""Mix the supplied take, licensed score, and on-action effects."""
import json
from pathlib import Path
import subprocess
import wave

import numpy as np


PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
SFX = PROJECT.parent / 'too-big-to-fire' / 'sounds' / 'SFX'
RATE = 48000

# Time, local effect, peak dBFS, maximum duration.
CUES = [
    (.47, '386_newspaper_falling_to_the_floor', -27, .31),
    (.95, '1489_air_woosh', -28, .29),
    (1.64, '2364_hard_pop_click', -29, .13),
    (1.96, '1991_casino_jackpot_alarm_and_coins', -23, .68),
    (3.45, '1993_clinking_coins', -28, .38),
    (5.09, '1490_fast_whoosh_transition', -31, .31),
    (7.88, '2364_hard_pop_click', -31, .15),
    (10.98, '386_newspaper_falling_to_the_floor', -27, .35),
    (11.44, '1489_air_woosh', -31, .32),
    (12.07, '2364_hard_pop_click', -31, .14),
    (13.32, '386_newspaper_falling_to_the_floor', -26, .22),
    (13.98, '386_newspaper_falling_to_the_floor', -24, .27),
    (14.41, '2364_hard_pop_click', -28, .14),
    (15.26, '3005_explainer_video_pops_whoosh_light_pop', -28, .30),
    (16.12, '2364_hard_pop_click', -30, .14),
    (17.94, '2350_magic_sparkle_whoosh', -27, .37),
    (18.80, '1046_bell_tick_tock_timer', -33, .42),
    (20.15, '386_newspaper_falling_to_the_floor', -27, .28),
    (20.71, '1489_air_woosh', -28, .37),
    (21.28, '2364_hard_pop_click', -28, .13),
    (21.57, '1993_clinking_coins', -28, .30),
    (22.36, '1993_clinking_coins', -24, .38),
    (23.02, '2364_hard_pop_click', -28, .17),
    (24.87, '675_cartoon_string_suspense', -32, .73),
    (25.72, '2364_hard_pop_click', -30, .16),
    (27.95, '2858_gear_metallic_lock_sound', -31, .31),
    (28.40, '2364_hard_pop_click', -29, .23),
    (28.76, '2364_hard_pop_click', -30, .12),
    (29.22, '2364_hard_pop_click', -33, .14),
    (30.09, '600_achievement_bell', -24, .48),
    (31.62, '386_newspaper_falling_to_the_floor', -27, .43),
    (32.26, '1133_camera_shutter_click', -29, .22),
    (33.04, '1133_camera_shutter_click', -32, .22),
    (34.04, '1133_camera_shutter_click', -32, .20),
    (35.18, '1489_air_woosh', -29, .33),
    (37.04, '1993_clinking_coins', -26, .44),
    (39.52, '675_cartoon_string_suspense', -26, .91),
    (42.88, '2364_hard_pop_click', -28, .15),
    (44.23, '1046_bell_tick_tock_timer', -29, .77),
    (46.74, '386_newspaper_falling_to_the_floor', -26, .33),
    (47.20, '1133_camera_shutter_click', -30, .24),
    (48.79, '1489_air_woosh', -30, .25),
    (49.76, '2182_wood_hard_hit', -20, .22),
    (50.08, '931_service_bell', -32, .58),
]


def amplitude(db):
    return 10**(db/20)


def decode(path, filters='anull'):
    data = subprocess.check_output(['ffmpeg','-v','error','-i',str(path),
        '-af',filters,'-ar',str(RATE),'-ac','2','-f','f32le','-'])
    return np.frombuffer(data,dtype='<f4').reshape(-1,2).copy()


def level(samples):
    return np.sqrt(np.mean(np.square(samples)))


def fade(samples,start,end):
    for seconds,edge in ((start,samples),(end,samples[::-1])):
        size = min(len(edge),round(seconds*RATE))
        edge[:size] *= np.linspace(0,1,size)[:,None]


def main():
    frames = json.loads((PROJECT/'Blender/project.json').read_text(encoding='utf-8-sig'))['frames']
    length = frames*RATE//30
    voice = decode(RAW/'elevenlabs-narration.mp3',
                   'highpass=f=74,acompressor=threshold=-19dB:ratio=3:attack=6:release=70:makeup=2')
    if len(voice)>length:
        raise ValueError('The narration extends past the frame count.')
    mix = np.zeros((length,2),dtype=np.float32)
    voice_rms = amplitude(-17)
    voiced = np.max(np.abs(voice),axis=1)>.012
    mix[:len(voice)] = voice*voice_rms/level(voice[voiced])

    score = decode(RAW/'deadly-roulette.mp3','highpass=f=75')[:length]
    score *= voice_rms*amplitude(-20)/level(score)
    fade(score,.13,.43)
    time = np.arange(len(score))/RATE
    score *= (1-.72*np.clip((time-38.84)/.66,0,1)+.59*np.clip((time-44.14)/1.24,0,1))[:,None]
    mix[:len(score)] += score
    for at,name,peak,limit in CUES:
        start = round(at*RATE)
        effect = decode(SFX/(name+'.mp3'))[:min(length-start,round(limit*RATE))]
        fade(effect,.006,.055)
        mix[start:start+len(effect)] += effect*amplitude(peak)/max(np.max(np.abs(effect)),.001)
    intermediate = RAW/'pre-master.wav'
    with wave.open(str(intermediate),'wb') as out:
        out.setparams((2,2,RATE,0,'NONE','uncompressed'))
        out.writeframes((32767*np.clip(mix,-.999,.999)).astype('<i2').tobytes())

    loudness = 'loudnorm=I=-14:TP=-2:LRA=7'
    scan = subprocess.run(['ffmpeg','-hide_banner','-i',str(intermediate),'-af',
        loudness+':print_format=json','-f','null','-'],check=True,capture_output=True,text=True)
    stats = json.loads(scan.stderr[scan.stderr.rfind('{'):scan.stderr.rfind('}')+1])
    filters = (loudness+f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
               f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
               f":offset={stats['target_offset']}:linear=true,aresample={RATE},apad,atrim=end_sample={length}")
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(intermediate),
        '-af',filters,'-c:a','pcm_s24le',str(RAW/'mix.wav')], check=True)


if __name__=='__main__':
    main()

