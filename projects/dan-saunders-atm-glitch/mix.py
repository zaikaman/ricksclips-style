"""Build the short's local stereo soundtrack and retime captions from the chosen take."""
import json
import math
from pathlib import Path
import subprocess
import wave

import numpy as np

PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / 'Raw'
SOUNDS = PROJECT.parent / 'too-big-to-fire' / 'sounds'
FRAME_COUNT = json.loads((PROJECT/'Blender'/'project.json').read_text(encoding='utf-8-sig'))['frames']
RATE = 48000
LENGTH = FRAME_COUNT * RATE // 30
EFFECTS = [
    (0.00,'2364_hard_pop_click',-17,.26),
    (.15,'386_newspaper_falling_to_the_floor',-15,.30),
    (.49,'2364_hard_pop_click',-20,.12),
    (1.19,'2350_magic_sparkle_whoosh',-16,.58),
    (1.78,'2364_hard_pop_click',-21,.14),
    (3.13,'1489_air_woosh',-20,.27),
    (4.24,'600_achievement_bell',-13,.85),
    (5.58,'1993_clinking_coins',-19,.50),
    (6.71,'1489_air_woosh',-19,.29),
    (9.62,'931_service_bell',-20,.46),
    (11.67,'2364_hard_pop_click',-21,.16),
    (12.91,'153_mouth_sipping_a_hot_small_drink',-22,.37),
    (13.81,'1489_air_woosh',-21,.30),
    (15.14,'2364_hard_pop_click',-16,.24),
    (15.56,'386_newspaper_falling_to_the_floor',-15,.34),
    (17.17,'1489_air_woosh',-20,.25),
    (19.19,'386_newspaper_falling_to_the_floor',-15,.32),
    (20.96,'1714_fast_rocket_whoosh',-16,1.22),
    (23.15,'1492_cinematic_whoosh_fast_transition',-19,.54),
    (24.53,'2350_magic_sparkle_whoosh',-20,.46),
    (26.54,'386_newspaper_falling_to_the_floor',-14,.32),
    (27.49,'600_achievement_bell',-19,.42),
    (28.94,'386_newspaper_falling_to_the_floor',-16,.27),
    (30.28,'1993_clinking_coins',-16,.34),
    (31.34,'386_newspaper_falling_to_the_floor',-16,.33),
    (32.84,'675_cartoon_string_suspense',-19,1.75),
    (34.26,'1492_cinematic_whoosh_fast_transition',-20,.52),
    (36.27,'2182_wood_hard_hit',-23,.24),
    (37.25,'1489_air_woosh',-20,.27),
    (38.29,'109_home_standard_ding_dong',-11,1.01),
    (39.56,'2350_magic_sparkle_whoosh',-21,.48),
    (40.29,'386_newspaper_falling_to_the_floor',-19,.26),
    (41.77,'2364_hard_pop_click',-18,.20),
    (42.47,'1356_vintage_telephone_ringtone',-21,.47),
    (44.31,'1046_bell_tick_tock_timer',-20,.90),
    (46.67,'1133_camera_shutter_click',-16,.46),
    (47.79,'432_reporters_crowd_and_camera_flashes',-24,1.10),
    (50.13,'1485_metal_hit_woosh',-17,.56),
    (53.92,'2182_wood_hard_hit',-21,.29),
    (56.53,'1523_heavy_sliding_door',-15,.83),
    (57.39,'196_door_hard_shut',-9,.62),
    (57.50,'2858_gear_metallic_lock_sound',-16,.28),
]

def audio(path, filters=None):
    command = ['ffmpeg','-v','error','-i',str(path)]
    if filters:
        command += ['-af',filters]
    command += ['-ac','2','-ar',str(RATE),'-f','f32le','-']
    data = subprocess.run(command,stdout=subprocess.PIPE,check=True).stdout
    return np.frombuffer(data,dtype='<f4').reshape(-1,2).copy()

def rms(samples):
    return math.sqrt(float(np.mean(samples ** 2)))

def gain(db):
    return 10 ** (db/20)

def fade_out(samples, seconds):
    width = min(len(samples),round(RATE*seconds))
    samples[-width:] *= np.linspace(1,0,width)[:,None]

def write_mix():
    narration = audio(RAW/'elevenlabs-narration.mp3',
                      'highpass=f=78,acompressor=threshold=-19dB:ratio=3:attack=6:release=70:makeup=2')
    length=min(len(narration),LENGTH)
    if len(narration)>LENGTH and rms(narration[LENGTH:])>.0005:
        raise ValueError('The requested cut would truncate active narration.')
    active = rms(narration[np.max(np.abs(narration),axis=1)>.014])
    voice_level = gain(-17)
    mix = np.zeros((LENGTH,2),dtype=np.float32)
    mix[:length] = narration[:length] * (voice_level/active)

    music = audio(SOUNDS/'Music'/'9_kidding_around.mp3','highpass=f=64')[:LENGTH]
    music *= voice_level*gain(-19.5)/rms(music)
    t = np.arange(len(music))/RATE
    edge = np.clip((t-32.4)/1.2,0,1)
    restore = np.clip((t-40.7)/2,0,1)
    music *= (1 - .72*edge + .23*restore)[:,None]
    fade_out(music,.52)
    mix[:len(music)] += music
    for time,name,level,duration in EFFECTS:
        offset = round(time*RATE)
        sample = audio(SOUNDS/'SFX'/f'{name}.mp3')[:min(round(duration*RATE),LENGTH-offset)]
        fade_out(sample,.035)
        mix[offset:offset+len(sample)] += sample * (gain(level-6)/max(np.max(np.abs(sample)),.001))

    intermediate=RAW/'pre-master.wav'
    with wave.open(str(intermediate),'wb') as output:
        output.setparams((2,2,RATE,0,'NONE','not compressed'))
        output.writeframes((np.clip(mix,-.998,.998)*32767).astype('<i2').tobytes())

    normal = 'loudnorm=I=-14:TP=-2:LRA=7'
    first = subprocess.run(['ffmpeg','-hide_banner','-i',str(intermediate),'-af',normal+':print_format=json','-f','null','-'],
                           capture_output=True,text=True,check=True)
    info=json.loads(first.stderr[first.stderr.rfind('{'):first.stderr.rfind('}')+1])
    filters = (normal + f":measured_I={info['input_i']}:measured_TP={info['input_tp']}"
                          f":measured_LRA={info['input_lra']}:measured_thresh={info['input_thresh']}"
                          f":offset={info['target_offset']}:linear=true,aresample={RATE},apad,atrim=end_sample={LENGTH}")
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(intermediate),'-af',filters,
                    '-c:a','pcm_s24le',str(RAW/'mix.wav')],check=True)

def time_captions():
    words = json.loads((RAW/'words-source.json').read_text(encoding='utf-8'))
    fixes = {('$1','.6'):'$1.6',('$90',',000'):'$90,000'}
    result=[]
    for word in words:
        previous = result[-1] if result else None
        pair=(previous['w'],word['w']) if previous else None
        if pair in fixes:
            previous.update(w=fixes[pair],e=round(word['e'],3))
        else:
            text = 'cancelled.' if word['w']=='canceled.' else word['w']
            result.append({'w':text,'s':round(word['s'],3),'e':round(word['e'],3)})
    # Whisper assigned a zero-length interval to "even". Its audible onset
    # is 31.028 seconds in the original take, before the next word at 31.16.
    for word in result:
        if word['w']=='even' and word['s']==word['e']:
            word['s']=31.028
    (RAW/'words.json').write_text(json.dumps(result,indent=1)+'\n',encoding='utf-8')

if __name__ == '__main__':
    time_captions()
    write_mix()

