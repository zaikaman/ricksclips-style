# Replace the calibration beat with shot times from the final narration.
# Each camera key has position XYZ, look-at XYZ, and vertical field of view in degrees.
SHOTS=[
    {'time':0, 'set':'workspace', 'from':(1.11,1.91,3.55, .10,1.20,.97,49),
     'to':(-.62,1.78,3.21, -.08,1.19,.95,49), 'fstop':3.3, 'roll':1.2}
]


def actors(shot,t):
    gesture=min(11,round(gradual(t/1.1)*11))
    return [{'card':f'maker-inspect-{gesture}','pos':(-.33,0,.51),'scale':1.0,'lean':.035*math.sin(t*3.8)}]


def animated_props(shot,t):
    needle.rotation_euler.z=-.78+1.55*gradual(t/1.1)
