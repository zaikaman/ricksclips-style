# Composed after the shot types, project sets and performance. All inputs are deterministic per frame.
from collections import OrderedDict
from bisect import bisect_right
import time


def clamp01(x):
    return min(1, max(0, x))


def gradual(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def lerp_value(a, b, amount):
    return a + (b - a) * amount


def compile_camera_keys(keys, span):
    """Timed position, aim and vertical FOV keys, in shot-local seconds."""
    times = [key[0] for key in keys]
    if (len(keys) < 2 or times[0] != 0 or times != sorted(set(times))
            or not math.isclose(times[-1], span, abs_tol=1e-6)):
        raise ValueError('Camera keys must increase from zero through the end of the shot.')
    poses = [tuple(key[1]) for key in keys]
    if any(len(pose) != 7 or not all(math.isfinite(v) for v in pose)
           or pose[:3] == pose[3:6] or not 1 < pose[6] < 175 for pose in poses):
        raise ValueError('Each camera pose needs distinct position and aim XYZ and a valid vertical FOV.')
    durations = [b-a for a,b in zip(times,times[1:])]
    slopes = [tuple((y-x)/dt for x,y in zip(a,b))
              for a,b,dt in zip(poses,poses[1:],durations)]
    # Shape-preserving Hermite tangents keep a reveal moving through its middle key.
    # A coordinate pauses at a reversal instead of overshooting into set geometry.
    tangents = [slopes[0]]
    for i, (left, right) in enumerate(zip(slopes, slopes[1:])):
        a, b = durations[i:i+2]
        w1, w2 = 2*b+a, b+2*a
        tangents.append(tuple((w1+w2)/(w1/m+w2/n) if m*n > 0 else 0
                              for m,n in zip(left,right)))
    tangents.append(slopes[-1])
    return times, poses, durations, tangents


def sample_camera_keys(path, seconds):
    times, poses, durations, tangents = path
    i = min(max(0, bisect_right(times, seconds)-1), len(durations)-1)
    dt = durations[i]
    u = clamp01((seconds-times[i])/dt)
    ease = gradual(u)
    return [lerp_value(a,b,ease) + dt*u*(1-u)*((1-u)*m-u*n)
            for a,b,m,n in zip(poses[i],poses[i+1],tangents[i],tangents[i+1])]


def xyz(p):
    return Vector((p[0], -p[2], p[1]))


def hide_group(parent, visible):
    hidden = not visible
    for ob in (parent, *parent.children_recursive):
        if ob.hide_render != hidden:
            ob.hide_render = hidden


class CineStage:
    def __init__(self, sets, looks, duration, shots, act, props, attachments=None, camera_accent=None):
        self.flat_cast = arg('--character-palette','lit') == 'flat'
        self.sets = sets
        self.looks = looks
        self.duration = duration
        self.shots = shots
        self.starts = [shot['time'] for shot in shots]
        self.ends = self.starts[1:] + [duration]
        self.camera_paths = [compile_camera_keys(shot['camera_keys'], end-shot['time'])
                             if 'camera_keys' in shot else None
                             for shot,end in zip(shots,self.ends)]
        self.act = act
        self.props = props
        self.attachments = attachments
        self.camera_accent = camera_accent
        hands_path = os.path.join(DATA,'cards','hands.json')
        self.poses = json.loads(Path(hands_path).read_text(encoding='utf-8')) if os.path.isfile(hands_path) else {}
        self.hands = {}
        self.current = None
        self.images = OrderedDict()
        self.max_images = 38
        self.slots = []
        self.blend_image = None
        for p in sets.values():
            hide_group(p, False)

        self.cam_data = bpy.data.cameras.new('Cinema camera')
        self.cam_data.sensor_fit = 'VERTICAL'
        self.cam_data.clip_start = .045
        self.cam_data.clip_end = 72
        self.cam_data.dof.use_dof = True
        self.cam_data.dof.aperture_blades = 7
        self.cam_data.dof.aperture_ratio = 1.10
        self.camera = bpy.data.objects.new('Cinema camera', self.cam_data)
        self.camera.rotation_mode = 'QUATERNION'
        S.collection.objects.link(self.camera)
        S.camera = self.camera
        S.render.resolution_percentage = 100
        # The cutout and its contact shadow anchor the cast to the lit environment.
        self.shadow_material = soft_contact()
        self.make_sky()

    def make_sky(self):
        global bg
        nt = W.node_tree
        out = nt.nodes.get('World Output')
        source = nt.nodes.new('ShaderNodeLightPath')
        self.sky_background = nt.nodes.new('ShaderNodeBackground')
        self.sky_background.inputs['Strength'].default_value = .74
        node = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(source.outputs['Is Camera Ray'], node.inputs[0])
        nt.links.new(bg.outputs[0], node.inputs[1])
        nt.links.new(self.sky_background.outputs[0], node.inputs[2])
        nt.links.new(node.outputs[0], out.inputs['Surface'])

    def select_set(self, name):
        if self.current == name:
            return
        if self.current is not None:
            hide_group(self.sets[self.current], False)
        hide_group(self.sets[name], True)
        sky, env = self.looks[name]
        self.sky_background.inputs['Color'].default_value = hexc(sky)
        bg.inputs['Color'].default_value = hexc('#a3b3c6')
        bg.inputs['Strength'].default_value = env
        self.current = name

    def slot(self, index):
        while index >= len(self.slots):
            idx = len(self.slots)
            mat = bpy.data.materials.new(f"Canvas performance {idx}")
            mat.use_nodes = True
            mat.surface_render_method = 'DITHERED'
            n, links = mat.node_tree.nodes, mat.node_tree.links
            bsdf = n.get('Principled BSDF')
            img_node = n.new('ShaderNodeTexImage')
            img_node.interpolation = 'Linear'
            if self.flat_cast:
                bsdf.inputs['Base Color'].default_value = (0, 0, 0, 1)
                bsdf.inputs['Specular IOR Level'].default_value = 0
            else:
                links.new(img_node.outputs['Color'], bsdf.inputs['Base Color'])
            links.new(img_node.outputs['Color'], bsdf.inputs['Emission Color'])
            links.new(img_node.outputs['Alpha'], bsdf.inputs['Alpha'])
            bsdf.inputs['Emission Strength'].default_value = .98
            bsdf.inputs['Roughness'].default_value = .84
            bm = g_plane(1.31, 2.21)
            bmesh.ops.translate(bm, vec=(0,1.066,0), verts=bm.verts)
            o = obj('Reenactment performance card', bm, mat, ink=0)
            o.visible_shadow = True
            sh = obj('Soft character contact', g_plane(.71,.39), self.shadow_material, (0,.012,0), (-math.pi/2,0,0),
                     ink=0,shadow=False)
            self.slots.append((o,sh,img_node,bsdf))
        return self.slots[index]

    def images_used(self, filename):
        if filename in self.images:
            self.images.move_to_end(filename)
        else:
            img = bpy.data.images.load(os.path.join(DATA,'cards',filename+'.png'), check_existing=True)
            self.images[filename] = img
        return self.images[filename]

    def prune_images(self, used):
        for filename in list(self.images):
            if len(self.images) <= self.max_images:
                break
            if filename not in used:
                bpy.data.images.remove(self.images.pop(filename))

    def cast(self, actors, camera):
        used = set()
        self.hands.clear()
        for i, a in enumerate(actors):
            card, contact, image, shader = self.slot(i)
            card.hide_render = False
            pitch = a.get('pitch', 0)
            roll = a.get('roll', a.get('lean', 0))
            contact.hide_render = (a.get('seated', False) or a.get('no_shadow', False)
                                   or abs(pitch) > 0.4 or abs(roll) > 1.2)
            x,y,z = a['pos']
            s = a.get('scale',1)
            card.location = (x,y,z)
            card.scale = (s,s,s)
            yaw = math.atan2(camera[0] - x, camera[2] - z)
            card.rotation_euler = (pitch, a.get('facing', yaw*.88 + a.get('yaw',0)), roll)
            contact.location = (x,.012,z)
            contact.scale = (s*.90,s*.92,1)
            filename = a['card']
            source = self.images_used(filename)
            if image.image != source:
                image.image = source
            shader.inputs['Emission Strength'].default_value = a.get('emission', 1.42 if self.flat_cast else .98)
            anchors = self.poses.get(filename)
            if anchors:
                for side, (u,v) in anchors.items():
                    local = Vector((1.31*(u-.5), 2.21*(v-.5)+1.066, 0))
                    self.hands[i,side] = card.location + card.rotation_euler.to_matrix() @ (s*local)
            used.add(filename)
        for card,shadow,*_ in self.slots[len(actors):]:
            card.hide_render = True
            shadow.hide_render = True
        return used

    def place(self, n, t):
        shot = self.shots[n]
        elapsed = t-shot['time']
        path = self.camera_paths[n]
        if path is None:
            q = clamp01(elapsed/(self.ends[n]-shot['time']))
            linear = .37*q + .63*(1-(1-q)**2.2)
            coords = [lerp_value(a,b,linear) for a,b in zip(shot['from'],shot['to'])]
            offset = math.sin(math.pi*q) * shot.get('drift',1)
            coords[0] += .075*offset*shot.get('arc',1)
            coords[1] += .039*offset
            coords[2] -= .086*offset
        else:
            coords = sample_camera_keys(path, elapsed)
        if self.camera_accent:
            coords = self.camera_accent(shot,t,coords)
        pos, look = coords[:3],coords[3:6]
        self.select_set(shot['set'])
        self.props(shot, t)
        self.camera.location = xyz(pos)
        direction = xyz(look) - xyz(pos)
        if shot.get('up') is not None:
            fwd = direction.normalized()
            up_vec = xyz(shot['up']).normalized()
            right = fwd.cross(up_vec).normalized()
            true_up = right.cross(fwd).normalized()
            orientation = Matrix((right, true_up, -fwd)).transposed().to_quaternion()
        else:
            orientation = direction.to_track_quat('-Z','Y')
        roll = math.radians(shot.get('roll_bias', 0.0) + shot.get('roll',1.28)*math.sin(t*1.72))
        self.camera.rotation_quaternion = orientation @ Quaternion((0,0,1),roll)
        self.cam_data.angle_y = math.radians(coords[6])
        focus = shot.get('focus_target')
        if callable(focus):
            focus = focus(t)
        distance = (xyz(focus)-self.camera.location).dot(direction.normalized()) if focus is not None else direction.length
        self.cam_data.dof.focus_distance = max(self.cam_data.clip_start, distance + shot.get('focus_bias',0))
        self.cam_data.dof.aperture_fstop = shot.get('fstop',3.35)
        used = self.cast(self.act(shot,t),pos)
        if self.attachments:
            self.attachments(shot,t,self.hands)
        return used

    def render_to(self, path):
        S.render.filepath = path
        bpy.ops.render.render(write_still=True)

    def dissolve(self, pa, pb, progress, final):
        import numpy as np
        a,b = (bpy.data.images.load(p) for p in (pa,pb))
        try:
            length=a.size[0]*a.size[1]*4
            first,second=(np.empty(length,np.float32) for _ in range(2))
            a.pixels.foreach_get(first)
            b.pixels.foreach_get(second)
            a.pixels.foreach_set(first*(1-progress)+second*progress)
            a.filepath_raw=final
            a.file_format='JPEG'
            a.save()
        finally:
            bpy.data.images.remove(a)
            bpy.data.images.remove(b)

    def run(self, frames, out, resume=False):
        started=time.monotonic()
        count=0
        for f in frames:
            if f<0 or f>=math.ceil(self.duration*S.render.fps):
                raise ValueError(f"Frame {f} beyond the timeline")
            output=os.path.join(out,f'f{f:04d}.jpg')
            if resume and os.path.isfile(output) and os.path.getsize(output)>1024:
                continue
            t=f/S.render.fps
            n=bisect_right(self.starts,t)-1
            S.frame_set(f)
            used=self.place(n,t)
            nxt=self.shots[n+1] if n+1<len(self.shots) else None
            delta=nxt['time']-t if nxt else 0
            window=nxt.get('dissolve',0) if nxt else 0
            scratch=os.path.join(out,f'_writing_{os.getpid()}.jpg')
            if 0<delta<window:
                path_a,path_b=[os.path.join(out,f'_blend_{os.getpid()}_{name}.jpg') for name in ['a','b']]
                try:
                    self.render_to(path_a)
                    used |= self.place(n+1,t)
                    self.render_to(path_b)
                    self.dissolve(path_a,path_b,gradual(1-delta/window),scratch)
                finally:
                    for temp in (path_a,path_b):
                        if os.path.isfile(temp):
                            os.remove(temp)
            else:
                self.render_to(scratch)
            os.replace(scratch,output)
            self.prune_images(used)
            count+=1
            if count%15==0:
                print(f"Frame {f}. Rendered {count} at {(time.monotonic()-started)/count:.2f}s/frame",flush=True)
        print(f"Finished {count} frames in {time.monotonic()-started:.1f}s",flush=True)
