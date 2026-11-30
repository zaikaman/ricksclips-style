"""Decode a cinematic export and make shot and contact review sheets."""

import argparse
import json
import math
from pathlib import Path
import runpy
import subprocess

from PIL import Image, ImageDraw


WIDTH, HEIGHT = 144, 256
FRAME_BYTES = WIDTH * HEIGHT * 3
CAPTION_HEIGHT = 23
BACKGROUND = '#222029'
FPS = 30


def probe(video):
    command = ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)]
    return json.loads(subprocess.check_output(command))


def verify_export(video, count, max_seconds):
    metadata = probe(video)
    pictures = [stream for stream in metadata['streams'] if stream['codec_type'] == 'video']
    audio = [stream for stream in metadata['streams'] if stream['codec_type'] == 'audio']
    if len(pictures) != 1 or len(audio) != 1:
        raise ValueError('The export needs one video and one audio stream.')
    picture = pictures[0]
    if ((picture['width'], picture['height']) != (1080, 1920)
            or picture['avg_frame_rate'] != f'{FPS}/1'
            or int(picture.get('nb_frames', 0)) != count):
        raise ValueError('The export resolution, frame rate or frame count differs from the project.')
    duration = float(metadata['format']['duration'])
    if abs(duration-count/FPS) > .012 or (max_seconds is not None and duration >= max_seconds):
        raise ValueError(f'The export runtime differs from the project or exceeds the limit: {duration:.6f}s.')
    if abs(float(audio[0]['duration'])-count/FPS) > .025:
        raise ValueError('The audio ends early or extends beyond the picture.')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(video), '-map', '0:a:0',
                    '-f', 'null', '-'], check=True)
    audio_hash = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(video),
        '-map', '0:a:0', '-c', 'copy', '-f', 'hash', '-hash', 'sha256', '-'], text=True).strip()
    return duration, audio_hash


def decode_picture(video, count):
    data = subprocess.check_output(['ffmpeg', '-v', 'error', '-xerror', '-i', str(video),
        '-map', '0:v:0', '-vf', f'scale={WIDTH}:{HEIGHT}:flags=lanczos', '-an',
        '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'])
    if len(data) != FRAME_BYTES*count:
        raise ValueError(f'Expected {count} decoded frames, found {len(data)//FRAME_BYTES}.')
    return data


def shot_ranges(shot_list, count):
    starts = [math.ceil(shot['time']*FPS) for shot in shot_list]
    if not starts or starts[0] != 0 or starts != sorted(set(starts)) or starts[-1] >= count:
        raise ValueError('Shot starts must map to ordered, unique output frames starting at zero.')
    for shot, first, end in zip(shot_list, starts, starts[1:]+[count]):
        yield {'label':shot.get('beat',shot['set']), 'first':first, 'last':end-1}


def put_frame(sheet, draw, pixels, index, col, row_y, mark=False):
    start = index*FRAME_BYTES
    picture = Image.frombytes('RGB', (WIDTH, HEIGHT), pixels[start:start+FRAME_BYTES])
    x = col*WIDTH
    sheet.paste(picture, (x,row_y))
    color = '#ffcb72' if mark else '#f4f4f4'
    draw.text((x+4,row_y+HEIGHT+4), f'{index/FPS:.3f}s  f{index:04d}', fill=color)


def write_shot_sheets(out, pixels, ranges):
    columns = 9
    row_height = HEIGHT+CAPTION_HEIGHT+24
    for offset in range(0,len(ranges),3):
        rows = ranges[offset:offset+3]
        sheet = Image.new('RGB', (columns*WIDTH,len(rows)*row_height), BACKGROUND)
        draw = ImageDraw.Draw(sheet)
        for row, shot in enumerate(rows):
            y = row*row_height
            draw.text((5,y+4),f'{offset+row+1:02d}  {shot["label"]}',fill='white')
            first,last = shot['first'],shot['last']
            for col in range(columns):
                index = round(first+(last-first)*col/(columns-1))
                put_frame(sheet,draw,pixels,index,col,y+24)
        sheet.save(out/f'shots-{offset+1:02d}-{offset+len(rows):02d}.jpg',quality=91)


def write_contact_sheets(out, pixels, markers, count, radius):
    contacts = []
    columns = 9
    row_height = HEIGHT+CAPTION_HEIGHT
    for i,(seconds,label) in enumerate(markers,1):
        mark = min(round(seconds*FPS),count-1)
        if not 0 <= seconds < count/FPS or not isinstance(label,str) or not label.strip():
            raise ValueError(f'Invalid contact marker: {(seconds,label)!r}')
        first,last = max(0,mark-radius),min(count-1,mark+radius)
        rows = (last-first+columns)//columns
        sheet = Image.new('RGB',(columns*WIDTH,24+rows*row_height),BACKGROUND)
        draw = ImageDraw.Draw(sheet)
        draw.text((5,4),f'{seconds:.3f}s  {label}',fill='white')
        for n,index in enumerate(range(first,last+1)):
            row,col = divmod(n,columns)
            put_frame(sheet,draw,pixels,index,col,24+row*row_height,index==mark)
        name = f'contact-{i:02d}.jpg'
        sheet.save(out/name,quality=91)
        contacts.append({'label':label,'frame':mark,'first':first,'last':last,'sheet':name})
    return contacts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('video',type=Path)
    parser.add_argument('--out',type=Path,help='Defaults to Raw/audit-<video stem>.')
    parser.add_argument('--contact-radius',type=int,default=12,
                        help='Consecutive frames to inspect on either side of each contact marker.')
    parser.add_argument('--verify-delivery', action='store_true',
                        help='Compare the approved mix and check captions, loudness and picture holds.')
    args = parser.parse_args()
    if args.contact_radius < 1:
        parser.error('--contact-radius must be positive')
    work = args.project/'Blender'
    spec = json.loads((work/'project.json').read_text(encoding='utf-8-sig'))
    timeline = runpy.run_path(str(work/'timeline.py'))
    count = spec['frames']
    duration,audio_hash = verify_export(args.video,count,spec.get('max_seconds'))
    pixels = decode_picture(args.video,count)
    ranges = list(shot_ranges(timeline['SHOTS'],count))
    out = args.out or args.project/'Raw'/f'audit-{args.video.stem}'
    out.mkdir(parents=True,exist_ok=True)
    write_shot_sheets(out,pixels,ranges)
    contacts = write_contact_sheets(out,pixels,timeline.get('REVIEW_TIMES',()),count,args.contact_radius)
    report = {'video':str(args.video.resolve()), 'duration':duration, 'frames':count,
              'audio_hash':audio_hash, 'shots':ranges, 'contacts':contacts}
    if args.verify_delivery:
        from verify_cinematic_delivery import verify_delivery
        try:
            report['delivery'] = verify_delivery(args.project, args.video, count)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
            parser.exit(1, f'Delivery checks failed. {error}\n')
        delivery = report['delivery']
        print(f"Verified {delivery['captions']} caption groups and soundtrack against Raw/mix.wav.")
        print(f"Audio is {delivery['loudness_lufs']:.1f} LUFS, {delivery['true_peak_dbtp']:.1f} dBTP.")
        for warning in delivery['black_or_frozen_spans_to_review']:
            print(f'Review picture hold or dark span {warning}')
    (out/'audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(f'Decoded {count} frames and audio. Review {len(ranges)} shots and {len(contacts)} contact windows in {out}.')


if __name__ == '__main__':
    main()

