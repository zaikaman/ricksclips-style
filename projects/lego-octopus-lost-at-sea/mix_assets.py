"""Synthesize the original score and Foley for the LEGO octopus Short."""
from pathlib import Path
import json
import math
import wave

import numpy as np


RATE = 48000
DESTINATION = Path(__file__).parent
AUDIO = DESTINATION / 'Raw' / 'foley'
AUDIO.mkdir(parents=True, exist_ok=True)
GENERATOR = np.random.default_rng(1997)


def span(seconds):
    return np.arange(round(seconds * RATE)) / RATE


def noise(t, lower, upper):
    f = np.fft.rfftfreq(len(t), 1 / RATE)
    source = np.fft.rfft(GENERATOR.standard_normal(len(t)))
    response = (f / (f + lower)) ** 2 / (1 + (f / upper) ** 3)
    tinted = np.fft.irfft(source * response, n=len(t))
    return tinted / np.max(np.abs(tinted))


def save(name, samples):
    if samples.ndim == 1:
        samples = np.column_stack((samples, samples))
    signal = (samples * (.87 / np.max(np.abs(samples))) * 32767).astype('<i2')
    path = AUDIO / f'{name}.wav'
    with wave.open(str(path), 'wb') as target:
        target.setnchannels(2)
        target.setsampwidth(2)
        target.setframerate(RATE)
        target.writeframes(signal.tobytes())
    return str(path.relative_to(DESTINATION)).replace('\\','/')


def tick(t, pitch, duration):
    onset = 1 - np.exp(-t * 672)
    return onset * (np.sin(t * math.tau * pitch) + .27 * np.sin(t * math.tau * pitch * 1.72)) * np.exp(-t / duration)


def stretch(name, seconds, lower, upper, swell):
    t = span(seconds)
    envelope = np.sin(math.pi*t/seconds)**.55 * (.74 + .25*np.cos(t*math.tau*swell))
    left = noise(t,lower,upper) * envelope
    right = np.roll(left,177) * .76 + .24 * noise(t,lower,upper) * envelope
    return save(name,np.column_stack((left,right)))


def rock_scrape():
    t = span(.62)
    track = .33 * noise(t,900,5800) * np.sin(math.pi*t/.62)**1.8
    for at,pitch in ((.037,1800),(.132,1230),(.191,1370),(.270,985),(.38,780),(.45,1460)):
        mask=t>=at
        track[mask] += .33*tick(t[mask]-at,pitch,.029)
    return save('shingle',track)


def metal_slide():
    t = span(1.31)
    noise_track=noise(t,300,2900)*np.sin(math.pi*t/1.31)**.47
    tracks=np.sin(math.tau*(185*t-45*t*t))+.31*np.sin(math.tau*(650*t-88*t*t))
    pulse=np.minimum(1,t*18)*np.exp(-t*.80)
    return save('steel slide', .48*noise_track + .21*tracks*pulse)


def impact():
    t=span(1.39)
    boom=(1-np.exp(-28*t))*np.sin(math.tau*(42*t+19*(1-np.exp(-8*t))/8))*np.exp(-3.7*t)
    wash=noise(t,180,4600)*(1-np.exp(-36*t))*np.exp(-3.1*t)
    return save('freight splash', .86*boom + .48*wash)


def mixed_score():
    track=np.zeros((round(RATE*46),2))
    step=.365
    storm=[(50,57,65),(46,53,62),(48,55,64),(45,52,61)]
    coast=[(53,60,69),(48,55,64),(50,57,65),(46,53,65)]
    for bar in range(16):
        if bar*8*step>=45.27:
            break
        bass,fifth,lead=(storm if bar<8 else coast)[bar%4]
        notes=[(0,bass,.75,-.17),(1.5,lead,.47,.42),(2.5,fifth+12,.35,-.32),
               (3,fifth,.44,.25),(4,bass,.66,.08),(5,lead if bar%2 else lead-3,.37,.30),
               (6.5,fifth+12,.37,-.39),(7.5,lead,.27,.24)]
        for offset,note,amplitude,pan in notes:
            start=round((bar*8+offset)*step*RATE)
            if start>=len(track):
                continue
            t=np.arange(min(round(1.05*RATE),len(track)-start))/RATE
            frequency=440*2**((note-69)/12)
            envelope=(1-np.exp(-t*380))*np.exp(-t*(5.2 if note>58 else 4.0))
            signal=(.74*np.sin(math.tau*frequency*t)+.22*np.sin(math.tau*2*frequency*t)*np.exp(-t*8)
                    +.08*np.sin(math.tau*3.01*frequency*t)*np.exp(-t*13))*envelope*amplitude
            track[start:start+len(t),0]+=signal*math.sqrt(.5-.5*pan)
            track[start:start+len(t),1]+=signal*math.sqrt(.5+.5*pan)
    delay=round(.142*RATE)
    track[delay:] += .14 * track[:-delay,::-1].copy()
    return save('original plucked score',track)


stone = rock_scrape()
sea = stretch('open sea',6.4,50,650,.68)
soft_surf = stretch('shore runoff',4.3,150,4200,.48)
water = stretch('underwater movement',5.5,43,680,.45)
litter = stretch('paper rustle',.47,780,4800,5.20)
slide = metal_slide()
splash = impact()
bottom = span(.32)
plastic = save('small plastic tap',.75*tick(bottom,850,.043) + .27*noise(bottom,300,3800)*np.exp(-bottom*19))
frame = save('walnut frame settles',.70*tick(bottom,173,.061) + .26*tick(bottom,365,.018))
bubble_times=span(.59)
bubbles=save('small bubbles',sum(.37*tick(np.clip(bubble_times-at,0,None),note,.04)
                                for at,note in ((.01,321),(.10,410),(.20,537),(.31,625))))
score=mixed_score()


def cue(file, at, seconds, peak):
    return {'file':file,'at':at,'seconds':seconds,'peak_db':peak}


config = {
    'music': {'file':score,'level_db':-30.5,
              'gain': [[0,0],[.3,.93],[8.9,1],[10.65,.38],[12.15,.29],[13.38,.86],
                       [23.95,.94],[26.75,.70],[32.9,.88],[35.47,.40],[36.35,.32],
                       [38.03,.75],[42.18,1.05],[44.64,.75],[45.266,0]]},
    'effects': [cue(stone,.28,.62,-20),cue(sea,1.31,2.72,-24),cue(slide,2.63,1.31,-21),
                cue(stone,5.87,.62,-22),cue(sea,7.57,5.72,-22),cue(slide,10.52,1.31,-17.5),
                cue(splash,12.22,1.15,-14),cue(water,13.02,5.50,-25),
                cue(bubbles,16.23,.59,-26),cue(bubbles,17.62,.59,-25),
                cue(bubbles,19.60,.59,-27),cue(water,20.10,4.29,-27),cue(soft_surf,24.17,4.10,-25),
                cue(litter,27.82,.47,-23),cue(litter,28.89,.43,-25),
                cue(plastic,29.66,.24,-23),cue(plastic,30.79,.24,-24),cue(plastic,31.90,.24,-25),
                cue(stone,34.06,.57,-17.5),cue(stone,34.82,.41,-20),
                cue(plastic,36.34,.29,-21),cue(plastic,37.33,.22,-25),cue(frame,44.09,.31,-23)],
}
(DESTINATION/'sound-cues.json').write_text(json.dumps(config,indent=2)+'\n',encoding='utf-8')
