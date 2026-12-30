"""Fit Factory additions, written in the same style as the other sets."""
from lib import *
from sets.h_press import STAND, KBO, SP
from sets.i_raise import raise_, UA, UB, UM

# Kettlebell Upright Row: the dumbbell upright row with a kettlebell in each hand.
raise_('Kettlebell Upright Row', UM, {**UA, 'u': (.08, -1, .14)}, {**UB, 'eb': 122}, prop='kettlebell')

# Kettlebell Curl And Press: hang -> curl to the rack -> press overhead -> back to the rack -> lower.
HANG = dict(h=(.19, -.50, .11), el=(.15, -1, -.3), th=(-.4, .2, -.9))
CURL = dict(h=(.10, -.12, .30), el=(.2, -1, .3), th=(-.6, .15, -.8))
ex('Kettlebell Curl And Press', 'bi.8 ' + SP, [HANG, CURL, KBO[0], KBO[1]], 6.0,
   [(0, 0), (.04, 0), (.22, 1), (.30, 2), (.36, 2), (.52, 3), (.58, 3), (.74, 2), (.80, 2), (.96, 0), (1, 0)],
   {**STAND}, prop='kettlebell-rack', held='LR', arm='ik', rig='overhead', load=.15)
