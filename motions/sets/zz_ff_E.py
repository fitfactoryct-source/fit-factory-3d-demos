"""Fit Factory additions, batch E: box front squat, box thruster, seated kettlebell deadlift, sandbag lifts (Troy 2027-01-01)."""
from lib import *
from sets.a_squat import FEET, UP
import numpy as np
def touch_box(g, back=.13, low=.002):
    i = int(np.argmin([w['hips'][1] for w in g.W])); from flow import skin_part
    q = skin_part(g.b, ('pelvis', 'thigh'), 2).pose(g.M[i]); m = q[:, 2] < g.W[i]['hips'][2] + .03; h = q[m, 1].min() - low; g.box([0, h / 2, g.W[i]['hips'][2] - back], [.50, h, .38], 0xC9A67B, .015)
import sets.d_hinge as d
from sets.d_hinge import carry, CM
SAND = 0x6B5B45
PAUSE = (.05, .46, .56, .92)

# box front squat: bar in the front rack, sit to the box, stand
ex('Seated Front Squats', 'q g.9 ad.4 co.4 ub.35', [UP, dict(drop=.222, lean=26, hip=(0, 0, -.03))], 4.6, PAUSE, {**FEET, 'fw': .11, **front_bar()}, prop='bar', arm='bar', barf='front', load=.6, gear=touch_box)
# the same to the box, then press overhead on the way up
ex('Seated Front Squats Press', 'q g.8 fd.8 tr.6 sd.5 co.4', [dict(drop=.222, lean=24, hip=(0, 0, -.03), **SHOULDERS), dict(drop=.004, lean=0, **SHOULDERS), dict(drop=.004, lean=-1, u=(.10, 1, .04), el=(1, 0, .3), eb=6, tw=110)], 4.4,
   [(0, 1), (.05, 1), (.32, 0), (.40, 0), (.58, 1), (.74, 2), (.82, 2), (.97, 1), (1, 1)], {**FEET, 'fw': .11}, prop='dumbbell', held='LR', load=.3, rig='overhead', gear=touch_box)
# sitting on a box, kettlebell on the floor between the feet: stand up tall with it, sit back down
ex('Seated KB Deadlift', 'g q.8 h.7 lb.5 fa.4', [dict(drop=.222, lean=42, hip=(0, 0, -.03), h=(-.135, -.62, .06)), dict(drop=.004, lean=0, h=(-.135, -.62, .10))], 4.4, PAUSE, {**d.SUMO, 'fw': .15, 'fo': 26, **d.KB}, prop='goblet-kettlebell', arm='ik', load=.4, gear=lambda g: touch_box(g, .13, .02))

# sandbag held by its top handles: the bag hangs just under the hands
def bag_low(g):
    c = lambda i: g.mid(i) - V(0, .12, 0)
    g.move(0, .24, .24, SAND, lambda i: c(i) - V(.26, 0, 0), lambda i: c(i) + V(.26, 0, 0))
ex('Heavy Bag Deadlift', 'g ad.8 q.8 h.7 lb.6 fa.5', [dict(drop=.19, lean=42, h=(-.15, -.63, .12)), dict(drop=.004, lean=0, h=(-.15, -.60, .17))], 3.8, REP, {**d.SUMO, 'fw': .17, 'fo': 30, 'th': (0, .1, 1), 'el': (.7, 0, -1)}, arm='ik', rig='grip', gear=bag_low, fit={0: ('hands', .27)}, camera=(1, .22, .75))

# fireman carry with a sandbag: the bag lies across the back of the shoulders, both hands hold it, walk
def bag_high(g):
    c = lambda i: g.bars[i] + V(0, .08, -.065)
    g.move(0, .26, .26, SAND, lambda i: c(i) - V(.30, 0, 0), lambda i: c(i) + V(.30, 0, 0))
carry('Fireman Carries', CM + ' ub.6', back_bar(.02, -.02), arm='bar', barf='back', gear=bag_high)
