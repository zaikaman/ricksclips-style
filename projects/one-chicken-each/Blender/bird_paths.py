"""Ground paths and obstacle clearances for the poultry sets."""

import math
import random

FARM_ROWS = tuple((x, -row*2.5-.91+(i%2)*.22,
                   1.07 if (i+row)%2 else 1.24)
                  for row in range(4) for i,x in enumerate((-4.4,-2.20,2.20,4.40)))

# (minimum x, maximum x, minimum z, maximum z) envelopes include roofs, posts,
# ramp ends and straw bales. The hero cast stays in the front of the aisle.
FARM_OBSTACLES = []
for x,z,size in FARM_ROWS:
    FARM_OBSTACLES.extend(((x-.82*size,x+.82*size,z-.64*size,z+.67*size),
                           (x+.045*size,x+.39*size,z+.43*size,z+1.25*size),
                           (x+.39,x+1.05,z-.72,z-.23)))
FARM_OBSTACLES.extend(((-.98,-.30,.25,.91),(.34,1.02,.18,.84)))

# Broadside poses leave the chickens' legs visible. A path's envelope includes
# the tail, feet and travel of the bird at the selected scale.
def clearance(x,z,rect):
    x0,x1,z0,z1 = rect
    return math.hypot(max(x0-x,0,x-x1),max(z0-z,0,z-z1))


def paths():
    randomizer=random.Random(56103)
    # Each tuple holds x, z, scale, facing, and maximum travel.
    foreground=[
        (-.76,2.56,1.05,.2,.105),(.40,2.61,.95,3.17,.10),
        (1.56,2.45,.90,2.86,.12),(-1.69,1.78,.83,.5,.10),
        (.69,1.57,.84,3.0,.09),(-.55,1.62,.80,.12,.11),
        (-2.42,2.23,.79,.16,.06),(2.54,1.85,.80,2.93,.07),
    ]
    candidates=[(x,z) for x in (-5.0,-4.04,-3.28,-2.72,-1.29,-.64,.04,.70,1.34,2.76,3.33,4.04,5.05)
                for z in (2.66,1.62, 1.10,.13,-1.05,-1.87,-2.64,-3.04,-4.19,-4.91,-5.62,
                          -6.46,-7.67,-8.41,-9.66,-10.18)]
    randomizer.shuffle(candidates)
    def reserve(candidate, occupied):
        x,z,scale,angle,span=candidate
        reach=.49*scale+span
        return (abs(x)+reach < 5.78
                and all(clearance(x,z,block) > reach+.035 for block in FARM_OBSTACLES)
                and all(math.hypot(x-a,z-b) > reach+.49*s+travel+.025
                        for a,b,s,_,travel in occupied))
    held=[]
    for chosen in foreground:
        if reserve(chosen,held):
            held.append(chosen)
    for x,z in candidates:
        x+=randomizer.uniform(-.036,.036)
        z+=randomizer.uniform(-.045,.045)
        # Keep each path on a single elevation alongside the raised aisle.
        if .66 < abs(x) < 1.45:
            span=.018
        else:
            span=randomizer.uniform(.035,.11)
        chosen=(x,z,randomizer.uniform(.62,.89),randomizer.uniform(0,math.tau),span)
        if reserve(chosen,held):
            held.append(chosen)
    return tuple(held)


FARM_BIRD_PATHS = paths()
PORCH_PATHS = ((-1.29,2.18,.83,.24,.105), (1.30,2.24,.88,2.95,.10),
               (-2.18,1.46,.72,.85,.09))
