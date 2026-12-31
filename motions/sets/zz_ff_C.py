"""Fit Factory additions: core work on the floor, on balls, with ropes and the landmine."""
from lib import *
import numpy as np
from shapes import lathe
from sets.a_squat import UP_
from sets.g_push import plank, bench_x, feet_bench
from sets.m_core import floor, FEET, LEGF, OVER, PALMS as FLATP, UPS, UPT, CO, matf, elbows_on, fore, L_, PLEG, eplank, ep, sidep, SP
from sets.n_power import PL, BU, BK, thrown, sq, AIR, STAND
from gear import FRAME, DARK, RUBBER, PAD, BLUE
BALL_C = 0x3F5870

# ---------- planks on the elbows
def epH(th, H=0., F=0., **m):
    """Forearm plank: elbows on something H high, toes on something F high."""
    a = np.degrees(np.arcsin((.042 + H - F + .235 * np.cos(np.radians(th)) - .205) / L_)); return dict(lean=90 - a, ap=a - 24, **fore(th), **m)
def dome(z, h=.22, r=.32):
    """Bosu ball, dome up."""
    return lambda g: lathe(g.mesh, [0, 0, z], Y, [(r, 0), (r, .03), (r * .9, h * .55), (r * .62, h * .87), (r * .3, h * .98), (0, h)], 0x2F6EB0)
eplank('Bosu Elbow Plank', 'co fd.4 g.3 q.3', [epH(0, .22), epH(1, .22)], base={'pin': (0, .308, 0)}, gear=lambda g: (matf(-1.7, .45)(g), dome(.02)(g)))
eplank('Elevated Plank', 'co fd.4 g.3 q.3', [epH(0, .44), epH(1, .44)], base={'pin': (0, .496, 0)}, gear=lambda g: (matf(-1.7, -.45)(g), bench_x(.44, .03)(g)))
eplank('Decline Elbow Plank', 'co fd.5 g.3 q.3', [epH(0, 0, .42), epH(1, 0, .42)], gear=lambda g: (matf(-.9, .45)(g), feet_bench(.42)(g)))
eplank('Extended plank', 'co fd.6 la.5 g.3 q.3', [ep(-40), ep(-39)])
DOL = dict(lean=122, hf=56, ap=2, u=(.02, -1, .05), el=(0, 0, -1), eb=90, nod=-4)
eplank('Dolphin Plank Hold', 'fd co.8 ub.4 h.4', [DOL, {**DOL, 'lean': 122.6}], camera=(1, .18, .35))
eplank('Plank Hip Dip', 'ob co.9 fd.4 g.3', [ep(0), ep(0, pturn=18, twist=-18, pin=(0, .072, 0)), ep(0), ep(0, pturn=-18, twist=18, pin=(0, .072, 0))], 3.2, [0, .25, .5, .75], flow=True, camera=(.7, .45, 1))
def plate_back(g):
    u = lambda i: g.M[i][g.J.index('pelvis')][:, :3] @ Z * -1; c = lambda i, d: g.at('hips', i) * .45 + g.at('waist', i) * .55 + u(i) * d
    g.move(0, .42, .42, RUBBER, lambda i: c(i, .115), lambda i: c(i, .155))
eplank('Plank Hold Weighted', 'co fd.5 g.4 q.4', [ep(0), ep(1)], gear=lambda g: (matf(-1.7, .45)(g), plate_back(g)))
def wall_front(g):
    z = max(g.grip('L', 0)[2], g.at('elbowL')[2] + .03) + .045; g.box([0, 1.0, z + .035], [1.4, 2.0, .06], 0xDDE2E6, .01); g.mat(-.6, z - .1)
WP = dict(hip=(0, .925, .0), lean=15, fz=-.27, fp=9, fw=.06, fo=5, kn=(.05, 0, 1), u=(.10, -.42, .91), el=(0, -1, -.2), eb=108, tw=90, nod=-4)
ex('Elbow Wall Plank', 'co fd.4 g.3 q.2', [WP, {**WP, 'lean': 15.4}], 4.0, HOLD, {}, root='fix', rig='palm', gear=wall_front, camera=(1, .16, .35))

# ---------- planks on the hands. The hands are at z .30, the toes at -1.05 as in the burpee
P0 = {**PL, 'fw': .07}
def up_by(k, H, d):      # the body comes up d when the hands are H higher
    return {**k, 'hip': (0, k['hip'][1] + d, k['hip'][2]), 'lean': k['lean'] - np.degrees(np.arcsin(H / 1.6)), 'hw': (.11, H, .30)}
def hp(name, m, keys, sec, times, base={}, gear=matf(-1.2, .55), **kw): ex(name, m, keys, sec, times, {**BU, **P0, **base}, **{**BK, 'camera': (1, .26, .55), 'gear': gear, **kw})
def onball(k): return up_by(k, .30, .165)
def medball_at(x, y, z, r=.15): return lambda g: g.move(2, 2 * r, 2 * r, BALL_C, lambda i: V(x, y - r, z), lambda i: V(x, y + r, z))
MB = lambda g: (matf(-1.2, .55)(g), medball_at(0, .15, .30)(g))
ONB = {'hw': (.085, .29, .30), 'th': (-.3, .2, 1), 'el': (.8, .1, -.6)}
BALLP = {**onball(P0), **ONB}
hp('Medicine Ball Plank', 'co fd.6 tr.4 ch.4 g.3', [BALLP, {**BALLP, 'hip': (0, BALLP['hip'][1] + .006, -.195)}], 4.0, HOLD, BALLP, MB, flow=False)
def mc(base, s, d=0.):
    """One knee comes to the chest."""
    y = base['hip'][1] + .05; return {**base, 'hip': (0, y, -.21), f'fz{s}': -.48, f'fy{s}': .12, f'fp{s}': 58, f'kn{s}': (.05 - d, -.3, 1)}
def mcm(base): return {**base, 'hip': (0, base['hip'][1] + .06, -.20), 'fz': -.90, 'fy': .05}
hp('Medicine Ball Mountain Climber', 'co hf.8 fd.6 q.4 tr.4', [mc(BALLP, 'L'), mcm(BALLP), mc(BALLP, 'R'), mcm(BALLP)], 1.6, None, BALLP, MB, flow=True)
CB_ = lambda s, o: {**mc(P0, s), f'fz{s}': -.45, f'fw{s}': -.075, f'kn{s}': (-.55, -.25, 1), 'pturn': o * 14, 'twist': -o * 10, 'hip': (0, P0['hip'][1] - .01, -.21)}
hp('Cross-body Mountain Climbers', 'co ob.9 hf.8 fd.5 q.4', [CB_('L', 1), mcm(P0), CB_('R', -1), mcm(P0)], 1.6, None, flow=True, camera=(.7, .4, 1))
def tapfeet(base, s): return {**base, f'fw{s}': .27, f'fz{s}': -1.0, f'fy{s}': .0}
def tapmid(base, s): return {**base, f'fw{s}': .17, f'fz{s}': -1.03, f'fy{s}': .10}
def taps(name, m, base, gear): hp(name, m, [base, tapmid(base, 'L'), tapfeet(base, 'L'), tapmid(base, 'L'), base, tapmid(base, 'R'), tapfeet(base, 'R'), tapmid(base, 'R')], 3.2, None, base, gear, flow=True, camera=(.6, .5, 1))
BOS = {**up_by(P0, .22, .12), 'hw': (.13, .215, .30)}
taps('Bosu Ball Plank Toe Tap', 'co ob.6 fd.5 g.5 ab.4', BOS, lambda g: (matf(-1.2, -.1)(g), dome(.30)(g)))
def wide(f, y=0.): return {**P0, 'fw': f, 'fy': y}
hp('Plank In Out', 'co ab.7 fd.5 g.5 q.4 ca.3', [wide(.06), wide(.12, .07), wide(.20), wide(.12, .07)], 1.1, None, flow=True, camera=(.6, .5, 1))
def reach(s, h): return {**P0, f'fl{s}': 0, f'h{s}': h, f'th{s}': (-1, .1, .2), f'el{s}': (.5, -.6, -.2), 'twist': 3 if s == 'L' else -3}
ALT8 = [(0, 0), (.04, 0), (.22, 1), (.32, 1), (.48, 0), (.54, 0), (.72, 2), (.82, 2), (.98, 0), (1, 0)]
P1 = {**P0, 'fw': .13, 'h': (.02, -.55, .02)}
hp('Plank With Reach', 'co fd.6 ob.5 tr.4 g.4', [P1, {**P1, 'hwL': (.14, .42, .80)}, {**P1, 'hwR': (.14, .42, .80)}], 4.4, ALT8, P1)
SLAP = (-.13, -.40, .34)
hp('Plank Ball Slap', 'co fd.6 ob.5 tr.4 g.4', [P1, {**P1, 'hwL': (.05, .29, .56)}, {**P1, 'hwR': (.05, .29, .56)}], 2.2, ALT8, P1, lambda g: (matf(-1.2, .75)(g), medball_at(0, .15, .58)(g)))
BT = {**BALLP, 'fw': .16}
PIKE_ = {**BT, 'hip': (0, .76, -.31), 'lean': 118, 'fz': -.86, 'fp': 50, 'kn': (.05, -.1, 1), 'nod': 4}
def toe(s): return {**PIKE_, f'fl{s}': 0, f'h{s}': (-.34, -.39, -.34), f'th{s}': (-1, 0, -.3), f'el{s}': (.8, 0, -.3), 'twist': 24 if s == 'L' else -24}
hp('Medicine Plank To Toe Tap', 'co ob.7 hf.5 fd.6 h.3', [BT, toe('L'), toe('R')], 4.6, ALT8, BT, MB, camera=(.8, .35, .7))
def db_at(f, ax):
    """A dumbbell that is not held by the engine: centre f(i), axis ax(i)."""
    def g_(g):
        g.move(0, .032, .032, FRAME, lambda i: f(g, i) - ax(g, i) * .09, lambda i: f(g, i) + ax(g, i) * .09)
        for s in (-1, 1): g.move(0, .12, .12, RUBBER, lambda i, s=s: f(g, i) + ax(g, i) * s * .065, lambda i, s=s: f(g, i) + ax(g, i) * s * .12)
    return g_
# drag: the far hand takes the dumbbell and pulls it through under the chest
def drag_pos(g, i):
    t = i / (g.n - 1)
    for k, a, b in (('R', .16, .36), ('L', .66, .86)):
        if a <= t < b: q = g.grip(k, i); return V(q[0], .062, q[2])
    return V(.21 if .36 <= t < .66 else -.21, .062, .30)
W1 = {**P0, 'fw': .14}
def at_(s, x, y=.105): return {**W1, f'hw{s}': (x, y, .30)}      # x is out from the middle on the side of the hand
drag = [W1, at_('R', -.21), at_('R', -.21), at_('R', .21), at_('R', .21), W1, at_('L', .21), at_('L', .21), at_('L', -.21), at_('L', -.21)]
hp('Plank Dumbbell Drag', 'co ob.7 fd.5 la.4 tr.4', drag, 6.0, [(0, 0), (.10, 1), (.16, 2), (.36, 3), (.40, 4), (.50, 5), (.60, 6), (.66, 7), (.86, 8), (.90, 9), (1, 0)], W1, lambda g: (matf(-1.2, .55)(g), db_at(drag_pos, lambda g, i: Z)(g)), camera=(.7, .55, 1))
# one hand down, the other one straightens a dumbbell back
TA = {**P0, 'fw': .17, 'flR': 1, 'flL': 0, 'hL': (.10, -.16, -.20), 'thL': (-.2, 0, 1), 'elL': (.15, 1, -.5), 'twist': -4}
TB_ = {**TA, 'hL': (.10, -.04, -.50), 'thL': (-.2, -.4, 1)}
def db_hand(g):
    db_at(lambda g, i: g.grip('L', i), lambda g, i: g.across('L', i))(g); matf(-1.2, .55)(g)
hp('Plank Single Arm Dumbbell Triceps', 'tr co.8 fd.5 ob.4', [TA, TB_], 2.6, REP, TA, db_hand, camera=(-1, .3, .6))
# from the plank into the side plank, one arm to the ceiling
def tt(s):
    o = -1 if s == 'L' else 1
    return {**P0, 'fw': .10, 'pturn': o * 70, 'twist': o * 14, 'hip': (0, .43, -.195), f'fl{s}': 0, f'h{s}': (.02, .62, .0), f'th{s}': (-1, 0, 0), f'el{s}': (.5, 0, -1), 'look': o * 20}
def tm(s):
    o = -1 if s == 'L' else 1
    return {**P0, 'fw': .10, 'pturn': o * 32, 'twist': o * 8, f'fl{s}': 0, f'h{s}': (.55, -.05, .02), f'th{s}': (0, 0, 1), f'el{s}': (.3, 0, -1)}
TP = {**P0, 'fw': .10, 'h': (.02, -.55, .02)}
hp('Plank T Twist', 'co ob.9 fd.7 sd.5 tr.4', [TP, tm('L'), tt('L'), tt('L'), tm('L'), TP, tm('R'), tt('R'), tt('R'), tm('R')], 6.0, [(0, 0), (.08, 1), (.18, 2), (.30, 3), (.40, 4), (.50, 5), (.58, 6), (.68, 7), (.80, 8), (.90, 9), (1, 0)], TP, matf(-1.2, .55), camera=(.35, .3, 1))

# ---------- hands and knees
BEAR = dict(lean=93, hip=(0, .475, .02), fw=.075, fo=3, fp=58, kn=(.1, -.2, 1), el=(.6, .1, -.8), nod=-14, hL=(.19, 0, .50), hR=(.19, 0, .50), fz=-.42)
def bear(name, m, a, b, sec, times): ex(name, m, [{**BEAR, **a}, {**BEAR, **b}], sec, times, {}, root='fix', arm='flat', gear=matf(-.9, .75), camera=(1, .2, .45))
bear('Bear Hold', 'co q.8 fd.6 hf.4 tr.3', {}, {'hip': (0, .479, .02)}, 4.0, HOLD)
bear('Quadruped Knee Lifts', 'co q.7 fd.5 hf.4', {'hip': (0, .425, .02), 'fy': .0, 'fp': 70}, {'hip': (0, .50, .02)}, 3.0, REP)

# ---------- side planks
UPARM_ = dict(uR=(.0, 1, .02), elR=(1, 0, -.2), ebR=5, twR=90)
sidep('Side Knee Plank', 'ob co.9 ab.6 g.4', [dict(), dict(side=-1.5)], base=dict(pside=68, kb=88, hf=0, pin=(.30, .132, 0), uR=(.80, -1, -.30), elR=(1, 0, -.5), ebR=80, twR=120), at='kneeL', gear=lambda g: g.box([-.05, .006, .10], [1.75, .012, .75], BLUE, .005))
sidep('Side Plank One Arm Lift', 'ob co.9 sd.6 ab.5 g.4', [dict(uR=(.95, -.22, .22), elR=(0, .3, -1)), dict(uR=(.04, 1, .10), elR=(.3, 0, -1))], 3.2, REP, dict(ebR=8, twR=92))

# ---------- on the back
DOWN = dict(u=(.26, -.04, 1), el=(1, 0, 0), eb=8, tw=80, wr=0)      # arms along the floor, in the room
def lay(name, m, keys, sec, times, base, **kw): floor(name, m, keys, sec, times, base, **{**LEGF, **kw})
FK = {'ha': 2, 'ap': 22, 'kb': 6, **DOWN, 'lean': -88, 'bend': 8, 'nod': 12}
lay('Flutter Kicks', 'co hf.9 q.4', [dict(hfL=112, hfR=128), dict(hfL=128, hfR=112)], 1.1, [(0, 0), (.5, 1), (1, 0)], FK, rig='palm-flat', af='w')
lay('Scissor Kick', 'co hf.8 ad.6 q.3', [dict(haL=16, haR=16, hfL=113, hfR=125), dict(haL=0, haR=0, hfL=107, hfR=131), dict(haL=-9, haR=-9, hfL=125, hfR=113), dict(haL=0, haR=0, hfL=131, hfR=107)], 1.8, [0, .25, .5, .75], FK, rig='palm-flat', af='w', flow=True, camera=(.55, .6, 1))
lay('Lying Leg Raises (bent Knee)', 'co hf.8', [dict(hf=136, kb=84, lean=-88.5), dict(hf=190, kb=96, lean=-86)], 3.6, LOWER, {'ha': 2, 'ap': 12, **DOWN}, rig='palm-flat', af='w')
BUG90 = dict(hf=178, kb=92, ap=10, ha=3)
def tap(s): return {**BUG90, f'hf{s}': 136, f'kb{s}': 90}
lay('Toe Tap', 'co hf.6', [BUG90, tap('L'), tap('R')], 4.4, ALT8, {**DOWN, 'lean': -89, 'nod': 8, **BUG90}, rig='palm-flat', af='w')
lay('Toe Touch', 'co ob.3', [dict(lean=-88, bend=6, u=(.08, .05, 1)), dict(lean=-80, bend=46, u=(.06, .45, 1), nod=18)], 2.8, REP, {'hf': 176, 'kb': 6, 'ha': 1, 'ap': 8, 'eb': 6, 'el': (1, 0, 0), 'tw': 90})
def heel(o):
    r, l = ('R', 'L') if o > 0 else ('L', 'R')
    return {'side': o * 24, 'bend': 32, 'lean': -84, 'nod': 18, f'u{r}': (.34, -.10, 1), f'u{l}': (.30, .22, 1)}
floor('Heel Tap', 'ob co.9', [dict(bend=28, lean=-84, nod=18), heel(1), heel(-1)], 3.2, ALT8, {**FEET, **DOWN, 'u': (.30, .04, 1), 'fz': -.14, 'tw': 90}, af='w', camera=(.7, .7, .7))
floor('Heel Slides', 'co hf.6 h.4', [dict(), dict(fzL=.32, fpL=-20), dict(fzR=.32, fpR=-20)], 6.0, ALT8, {**FEET, **DOWN, 'bend': 2}, rig='palm-flat', af='w')
floor('Pelvic Tilt', 'co g.4', [dict(bend=-9, lean=-90, nod=6), dict(bend=8, lean=-84, nod=12)], 4.0, LOWER, {**FEET, **DOWN}, rig='palm-flat', af='w')
floor('Half Sit Ups', 'co hf.3 ob.3', [dict(bend=0, lean=-87), dict(bend=36, lean=-58, nod=12)], 2.8, REP, {**FEET, 'u': (.0, -.35, 1), 'el': (1, 0, -.2), 'eb': 8, 'tw': 90})
def tw(o): return dict(bend=18, lean=-24, nod=4, twist=o * 34)
floor('Twisted Sit-ups', 'ob co.9 hf.4', [dict(bend=0, lean=-87), tw(1), tw(-1)], 5.2, [(0, 0), (.05, 0), (.22, 1), (.27, 1), (.45, 0), (.55, 0), (.72, 2), (.77, 2), (.95, 0), (1, 0)], {**FEET, **HEAD})
BH = dict(h=(-.085, -.10, .30), th=(-.2, 1, .1), el=(.9, -.6, 0))
def holding(name, m, keys, sec, times, prop, base={}, **kw): floor(name, m, keys, sec, times, {**FEET, **base}, prop=prop, arm='ik', **kw)
MS = [dict(bend=0, lean=-87, **BH), dict(bend=34, lean=-74, nod=14, **BH), dict(bend=14, lean=-18, nod=4, **BH)]
holding('Med Ball Sit-up', CO, MS, 3.6, UPT, 'medball')
HELD.setdefault('miniball', lambda: shapes.make(lambda m: shapes.ball(m, [0, 0, 0], .11, 0xC2553F)))
holding('Pilates Ball Sit Up', CO, [dict(bend=0, lean=-87, h=(-.115, .46, .26), th=(-.2, 1, 0), el=(1, -.3, 0)), dict(bend=34, lean=-74, nod=14, h=(-.115, .24, .48), th=(-.2, 1, .2), el=(1, -.3, 0)), dict(bend=16, lean=-20, nod=4, h=(-.115, .04, .54), th=(-.2, 1, .2), el=(1, -.3, 0))], 3.8, UPT, 'miniball')
KC = dict(h=(-.13, -.10, .20), th=(.1, 1, .15), el=(.8, -1, -.1)); KO = dict(h=(-.13, .53, .07), th=(.1, 1, -.1), el=(1, -.2, .2))
holding('Kettlebell Sit-ups To Press', CO + ' fd.6 tr.5', [dict(bend=0, lean=-87, **KC), dict(bend=30, lean=-68, nod=14, **KC), dict(bend=6, lean=-10, **KC), dict(bend=6, lean=-8, **KO)], 5.2, [(0, 0), (.04, 0), (.16, 1), (.30, 2), (.36, 2), (.52, 3), (.58, 3), (.70, 2), (.82, 1), (.95, 0), (1, 0)], 'goblet-kettlebell', load=.1)
def bug_ball(g):
    k = (g.at('kneeL', 0) + g.at('kneeR', 0) + g.grip('L', 0) + g.grip('R', 0)) / 4; R = .215; g.move(2, 2 * R, 2 * R, BLUE, lambda i: k - V(0, R, 0), lambda i: k + V(0, R, 0))
SB0 = dict(hf=165, kb=85, lean=-87, uL=(.10, -.22, 1), uR=(.10, -.22, 1), ebL=8, ebR=8)
def ext(a, l): return {**SB0, f'u{a}': (.14, 1, .26), f'hf{l}': 108, f'kb{l}': 10}
lay('Stability Ball Deadbug', 'co hf.5 fd.3 ob.4', [SB0, ext('L', 'R'), ext('R', 'L')], 5.6, ALT8, {'ha': 3, 'ap': 12, 'el': (1, -.1, 0), 'tw': 90, 'nod': 8}, gear=lambda g: (matf()(g), bug_ball(g)), camera=(1, .35, .35))

# ---------- sitting on the floor
SIT_ = dict(hip=(0, .115, 0), hL=(.27, 0, -.38), hR=(.27, 0, -.38), el=(.5, 0, -1), hy=-150, lean=-34, bend=14, nod=6, ha=2, ap=20)
ARD = dict(hip=(0, .112, 0), lean=-4, ftR=(-.13, -.025, .24), knR=(-.10, 1, .35), ftL=(-.17, -.025, .16), knL=(.45, .06, 1), ap=20, fw=.1)
A0 = {**ARD, 'twist': 4, 'look': 2, 'uL': (.05, -.55, .80), 'ebL': 30, 'twL': 90, 'elL': (.5, -.3, -.8), 'hR': (.20, 0, -.25), 'elR': (.5, 0, -1), 'hyR': -110}
A1 = {**A0, 'twist': 38, 'turn': 0, 'look': 34, 'uL': (-.55, -.45, .60), 'ebL': 70, 'elL': (1, -.2, 0), 'lean': -5}
ex('Ardha Matsyendrasana (seated Spinal Twist)', 'ob lb.6 co.4 g.3', [A0, A1], 6.4, [(0, 0), (.06, 0), (.36, 1), (.68, 1), (.95, 0), (1, 0)], {}, root='fix', leg='follow', arm='fk', armR='flat', rig='palm', af='w', gear=matf(-.6, .75), camera=(.35, .35, 1))

# ---------- ball under the hips
def hipball(g):
    a = g.at('hips', 0); R = (a[1] - .10) / 2; g.move(2, 2 * R, 2 * R, BLUE, lambda i: V(0, 0, a[2]), lambda i: V(0, 2 * R, a[2])); g.mat(-1.1, 1.0)
BR = dict(lean=100, hip=(0, .66, -.08), el=(.6, .1, -.8), nod=-18, ha=5, ap=45, hf=-34, kb=6)
ex('Ball Reverse Superman', 'g lb.9 h.7 ub.3', [BR, {**BR, 'hf': 22}], 3.4, LOWER, {'hL': (.19, 0, .48), 'hR': (.19, 0, .48)}, root='fix', leg='fk', arm='flat', gear=hipball, camera=(1, .2, .35))

# ---------- kettlebell round the body
def bell(at):
    """Kettlebell from simple shapes, hanging under the point at(g, i)."""
    def g_(g):
        p = lambda i: at(g, i); c = lambda i: p(i) - V(0, .125, 0); g.move(2, .18, .18, RUBBER, lambda i: c(i) - V(0, .085, 0), lambda i: c(i) + V(0, .085, 0))
        for s in (-1, 1): g.rod(lambda i, s=s: p(i) + V(s * .055, .0, 0), lambda i, s=s: c(i) + V(s * .05, .06, 0), .015, RUBBER)
        g.rod(lambda i: p(i) - V(.07, 0, 0), lambda i: p(i) + V(.07, 0, 0), .017, RUBBER)
    return g_
def path(P):
    """Smooth closed way through the points, one for every key, at even times."""
    def at(g, i):
        m = len(P); x = i / (g.n - 1) * m; j = int(x) % m; s = x - int(x); c = [np.array(P[(j + d) % m], float) for d in (-1, 0, 1, 2)]
        return .5 * (2 * c[1] + (c[2] - c[0]) * s + (2 * c[0] - 5 * c[1] + 4 * c[2] - c[3]) * s * s + (3 * c[1] - c[0] - 3 * c[2] + c[3]) * s ** 3)
    return at
def around_(name, H, base, gear, **kw):
    """H: height of the handle. The bell goes front, left side, back, right side; both hands meet in front and behind."""
    front = V(0, H, .36); left = V(-.40, H - .02, .04); back_ = V(0, H, -.27); right = V(.40, H - .02, .04); d = V(.055, 0, 0)
    sh = {'L': V(-.20, H + .48, .0), 'R': V(.20, H + .48, .0)}
    def key(p, who):
        k = {}
        for s in 'LR':
            sd = -1 if s == 'L' else 1; q = p + d * sd if who == 'LR' else p if s == who else V(sd * .33, H - .05, .08)
            v = q - sh[s]; k[f'h{s}'] = (v[0] * sd, v[1], v[2]); k[f'el{s}'] = (.8, .1, -.5 if p[2] > 0 else .6)
        return k
    pts = [front, (front + left) / 2 + V(-.08, 0, .06), left, (left + back_) / 2 + V(-.08, 0, -.05), back_, (back_ + right) / 2 + V(.08, 0, -.05), right, (right + front) / 2 + V(.08, 0, .06)]
    who = ['LR', 'L', 'L', 'L', 'LR', 'R', 'R', 'R']
    ex(name, 'co ob.8 fa.6 sd.4 g.3', [key(p, w) for p, w in zip(pts, who)], 3.6, None, {**base, 'th': (-1, 0, 0)}, flow=True, arm='ik', rig='grip', gear=lambda g: (bell(path([tuple(p) for p in pts]))(g), gear(g)), camera=(.45, .45, 1), **kw)
around_('Standing Kettlebell Around The World', .80, {'fw': .12, 'fo': 14, 'kn': (.3, 0, 1), 'drop': .02}, lambda g: None, root='high')
around_('Kneeling Kettlebell Around The World', .50, dict(hip=(0, .515, 0), fw=.09, fo=3, fz=-.44, fp=74, kn=(.05, -.6, 1), lean=1), matf(-.7, .45), root='fix')

# ---------- ab wheel with a barbell: the knees stay, the bar rolls away
RO = dict(hf=0, kb=90, ha=2, ap=74, pin=(0, .056, 0), fw=.08, th=(-1, 0, 0), el=(.3, .2, -1), nod=-6)
ex('Ab Roll', 'co la.6 tr.4 fd.4', [dict(lean=58, hf=58, kb=90, hL=(.20, .225, .46), hR=(.20, .225, .46)), dict(lean=84, hf=36, kb=40, hL=(.20, .225, 1.26), hR=(.20, .225, 1.26), nod=-14)], 3.8, REP, RO,
   root='pin', at='knees', leg='fk', arm='ik', hand='w', rig='grip', prop='bar', gear=matf(-.7, .45), camera=(1, .2, .35))

# ---------- landmine
from sets.i_raise import landmine
TK = dict(hip=(0, .515, 0), fw=.11, fo=3, fz=-.44, fp=74, kn=(.05, -.6, 1), th=(.2, 1, .3), el=(.8, -1, -.2))
def side_h(o): return {'hL': (-.44 * o, .86, .26), 'hR': (.44 * o, .86, .26), 'twist': o * 30, 'look': o * 14}
LMH = dict(hL=(-.03, 1.22, .42), hR=(-.03, 1.22, .42))
ex('Kneeling Landmine Oblique Twist', 'ob co.9 fd.4', [side_h(1), LMH, side_h(-1), LMH], 3.6, [0, .25, .5, .75], TK, flow=True, root='fix', arm='ik', hand='w', soft=True, rig='grip', gear=lambda g: (landmine(z=1.35)(g), matf(-.7, .45)(g)), camera=(.5, .35, 1))
CH_ = dict(h=(-.15, -.14, .24), th=(.2, 1, .3), el=(.7, -1, -.2))
ST0 = dict(drop=.004, lean=3, hip=(0, 0, 0), fw=.07)
def rl(s, tw):
    o = 'R' if s == 'L' else 'L'; return {**ST0, 'drop': .215, 'lean': 9, 'hip': (0, 0, -.28), f'fz{s}': -.62, f'fp{s}': 50, f'kn{s}': (.06, -.35, 1), 'twist': tw}
ex('Landmine Reverse Lunges Twist', 'q g.9 ob.8 co.6 h.4', [ST0, rl('L', 0), rl('L', -36), rl('L', 0), ST0, rl('R', 0), rl('R', 36), rl('R', 0)], 7.0, [(0, 0), (.04, 0), (.13, 1), (.22, 2), (.31, 3), (.42, 4), (.50, 4), (.59, 5), (.68, 6), (.77, 7), (.90, 0), (1, 0)], {**CH_, 'fo': 5, 'kn': (.1, 0, 1)}, stepping=True, root='high', arm='ik', rig='grip', gear=landmine(z=1.45), camera=(.9, .25, .8))
def ls(t, hy): return dict(bend=t[0], lean=t[1], nod=t[2], h=(-.14, hy[0], hy[1]))
floor('Landmine Sit Ups', CO + ' ch.3 fd.3', [ls((0, -87, 4), (.02, .54)), ls((30, -68, 14), (.08, .54)), ls((10, -16, 4), (.16, .52))], 3.8, UPT, {**FEET, 'fw': .15, 'th': (.2, 1, .2), 'el': (1, -.4, -.2)}, gear=lambda g: (matf(-1.5, .7)(g), landmine(z=.62)(g)), arm='ik', rig='grip')

# ---------- battle ropes
from sets.r_cardio import ropes, cycle, both
RB_ = dict(fw=.13, fo=16, kn=(.3, 0, 1), th=(-.5, .2, 1), el=(.6, -1, -.3), nod=-8)
def inout(p):
    """Waves with alternating arms while the hands go apart and together."""
    w = 2 * np.pi * p * 4; x = .05 - .15 * np.cos(2 * np.pi * p); hd = lambda q: (x, -.34 + .19 * np.cos(q), .42 + .05 * np.cos(q))
    return {**both(dict(h=hd(w + np.pi)), dict(h=hd(w))), 'drop': .09, 'lean': 26, 'twist': 4 * np.cos(w)}
cycle('Battle Rope Alternate Slam In Out', 'fd sd.7 tr.6 fa.8 co.7 ub.5 q.4', inout, 2.5, N=24, base=RB_, root='bal', arm='ik', rig='grip', gear=ropes, camera=(.6, .45, 1))
def rt(o): return dict(twist=o * 34, look=o * 14, hL=(-.27 * o, .40, .23), hR=(.27 * o, .40, .23))
ex('Battle Rope Russian Twist', 'ob co.9 hf.4 fa.4', [rt(1), dict(twist=0, hL=(-.02, .50, .28), hR=(-.02, .50, .28)), rt(-1), dict(twist=0, hL=(-.02, .50, .28), hR=(-.02, .50, .28))], 1.8, [0, .25, .5, .75],
   {'lean': -36, 'bend': 18, 'nod': 8, 'hf': 132, 'kb': 70, 'ha': 8, 'ap': 6, 'th': (-.3, .3, 1), 'el': (.7, -1, -.2)}, flow=True, root='rest', on=('pelvis',), af='c', arm='ik', hand='w', soft=True, rig='grip', leg='fk', lf='w', gear=lambda g: (ropes(g), matf(-.9, .9)(g)), camera=(.9, .4, .7))

# ---------- slams: the ball is let go, lands, waits and is picked up again
def slam(rel, land, pick, grab=.04, at=None, r=.15):
    def g_(g):
        n = g.n - 1; A = g.mid(int(rel * n)); F = V(*at) if at is not None else V(g.mid(int(pick * n))[0], r, g.mid(int(pick * n))[2])
        def pos(i):
            t = i / n
            if rel < t < land: s = (t - rel) / (land - rel); return V(A[0] + (F[0] - A[0]) * s, A[1] + (F[1] - A[1]) * s * s, A[2] + (F[2] - A[2]) * s)
            if land <= t <= pick: return F
            if pick < t < pick + grab: s = (t - pick) / grab; return F * (1 - s) + g.mid(i) * s
            return g.mid(i)
        g.move(2, 2 * r, 2 * r, BALL_C, lambda i: pos(i) - V(0, r, 0), lambda i: pos(i) + V(0, r, 0))
    return g_
BB = dict(h=(-.04, -.14, .30), th=(-.35, 1, 0), el=(.7, -1, .1))
UPO = dict(h=(-.04, .52, .14), th=(-.3, .4, -1), el=(1, -.2, .4))
THR = dict(h=(-.04, -.12, .50), th=(-.35, 1, .2), el=(.9, -.5, 0))
LOW_ = dict(h=(-.04, -.55, .22), th=(-.35, .6, 1), el=(.9, -.2, -.2))
def ms(name, keys, times, sec, base, m='co la.8 tr.6 fd.5 q.5 g.5 ub.4', **kw):
    ex(name, m, keys, sec, times, base, **{'flow': True, 'arm': 'ik', 'rig': 'grip', 'fast': True, 'camera': (1, .2, .65), 'root': 'bal', **kw})
# chest, overhead, throw down (let go at .34), follow, pick up at .66
T_ = [0, .17, .28, .34, .50, .62, .70, .85]
S_ = dict(drop=.02, lean=2)
slamk = [{**S_, **BB}, {'drop': -.015, 'fp': 14, 'lean': -4, **UPO}, {'drop': .05, 'lean': 22, 'bend': 8, **THR}, {'drop': .14, 'lean': 40, 'bend': 14, **LOW_, 'h': (-.04, -.42, .34)},
         {'drop': .24, 'lean': 42, **LOW_}, {'drop': .27, 'lean': 44, **LOW_}, {'drop': .27, 'lean': 44, **LOW_}, {'drop': .10, 'lean': 16, **BB, 'h': (-.04, -.36, .30)}]
WIDE = dict(fw=.12, fo=16, kn=(.35, 0, 1))
ms('Medicine Ball Slam', slamk, T_, 2.6, WIDE, gear=slam(.30, .40, .66))
KB_ = dict(hip=(0, .515, 0), fw=.11, fo=3, fz=-.44, fp=74, kn=(.05, -.6, 1))
def kk(extra=0.):
    return [{**BB, 'lean': 2}, {'lean': -6, **UPO}, {'lean': 24, 'bend': 10, **THR}, {'lean': 44, 'bend': 16, 'hip': (0, .49, -.06), **LOW_, 'h': (-.04, -.40, .36)},
            {'lean': 56, 'bend': 12, 'hip': (0, .45, -.14), **LOW_, 'h': (-.04, -.48, .28)}, {'lean': 62, 'bend': 14, 'hip': (0, .43, -.16), **LOW_, 'h': (-.04, -.47, .28)}, {'lean': 62, 'bend': 14, 'hip': (0, .43, -.16), **LOW_, 'h': (-.04, -.47, .28)}, {'lean': 30, 'hip': (0, .49, -.08), **BB, 'h': (-.04, -.34, .32)}]
ms('Kneeling Ball Slam', kk(), T_, 2.6, KB_, root='fix', gear=lambda g: (slam(.30, .40, .66)(g), matf(-.7, .45)(g)))
ms('Bosu Ball Kneeling Ball Slam', kk(), T_, 2.6, {**KB_, 'fz': -.40, 'fp': 62, 'hip': (0, .515, 0)}, root='fix', raised=lambda S: .20, gear=lambda g: (slam(.30, .42, .66)(g), dome(-.18, .22, .40)(g)))
LU = dict(fzR=.34, fzL=-.40, fpL=52, knL=(.06, -.35, 1), kn=(.1, 0, 1), fw=.085, fo=6)
lk = [{**BB, 'drop': .09, 'lean': 4}, {'drop': .06, 'lean': -4, **UPO}, {'drop': .13, 'lean': 20, 'bend': 8, **THR}, {'drop': .20, 'lean': 32, 'bend': 14, **LOW_, 'h': (-.04, -.42, .34)},
      {'drop': .24, 'lean': 44, 'bend': 10, **LOW_}, {'drop': .25, 'lean': 50, 'bend': 12, **LOW_}, {'drop': .25, 'lean': 50, 'bend': 12, **LOW_}, {'drop': .16, 'lean': 20, **BB, 'h': (-.04, -.36, .30)}]
ms('Med Ball Slam On Floor In Lunges', lk, T_, 2.8, LU, gear=slam(.30, .40, .66), camera=(1, .22, .55))
def one(k, hf, kb): return {**k, 'hfL': hf, 'kbL': kb, 'apL': 16}
sl = [one({**BB, 'drop': .02, 'lean': 4}, 30, 90), one({'drop': -.01, 'lean': -3, **UPO}, 50, 90), one({'drop': .05, 'lean': 26, 'bend': 8, **THR}, -8, 80), one({'drop': .09, 'lean': 48, 'bend': 12, **LOW_, 'h': (-.04, -.46, .30)}, -36, 40),
      one({'drop': .12, 'lean': 66, **LOW_, 'h': (-.04, -.58, .08)}, -54, 20), one({'drop': .13, 'lean': 72, 'bend': 8, **LOW_, 'h': (-.04, -.58, .06)}, -58, 20), one({'drop': .13, 'lean': 72, 'bend': 8, **LOW_, 'h': (-.04, -.58, .06)}, -58, 20), one({'drop': .06, 'lean': 30, **BB, 'h': (-.04, -.40, .24)}, -10, 60)]
ms('Single Leg Ball Slam', sl, T_, 3.2, dict(fwR=.03, foR=4, knR=(.08, 0, 1), haL=4), m='co g.8 h.6 la.6 q.5 ab.5', legL='fk', lf='w', stand='R', gear=slam(.30, .40, .66))
# burpee with the ball
BG = {**BU, 'th': (-.3, .2, 1), 'el': (.8, .1, -.6), 'hw': (.085, .29, .30)}
def st(k): return {**k, 'fl': 0, 'hip': k.get('hip', (0, .95, -.015))}
SQB = {**sq(), 'hip': (0, .50, -.26), 'lean': 74, 'hw': (.085, .29, .30)}
SIDE_ = dict(fl=0, h=(-.06, -.50, .22), th=(-.35, .3, 1), el=(.9, -.2, -.2))
PLB = {**onball(PL), 'hw': (.085, .29, .30)}; LWB = {**PLB, 'hip': (0, PLB['hip'][1] - .15, -.17), 'lean': PLB['lean'] + 8, 'el': (.75, .1, -.75)}
AIRB = {**AIR, 'hip': (0, .60, -.20), 'lean': 76, 'hw': (.085, .29, .30)}
burp = [st({**STAND, **BB}), st({'hip': (0, .97, -.015), 'lean': -4, 'fp': 12, **UPO}), st({'hip': (0, .86, -.10), 'lean': 30, **THR}), {**SQB, **SIDE_}, SQB, AIRB, PLB, LWB, PLB, AIRB, SQB, {**SQB, **SIDE_}, st({'hip': (0, .80, -.14), 'lean': 36, **BB})]
BT_ = [0, .08, .15, .23, .29, .36, .43, .51, .59, .66, .73, .80, .90]
ex('Med Ball Slam Burpee', 'q ch.8 fd.7 co.7 tr.6 g.7 la.6', burp, 6.0, BT_, {**BG, 'fw': .10}, flow=True, **{**BK, 'gear': slam(.16, .225, .80, .05, at=(0, .15, .32))})
# ---------- throws
BH_ = dict(th=(-.35, 1, 0), el=(.7, -1, .1))
ex('Medicine Ball Squat Throw', 'q g.9 fd.8 sd.4 tr.5 co.4', [dict(drop=.265, lean=20, h=(-.055, -.12, .34)), dict(drop=.05, lean=4, h=(-.055, -.02, .35)), dict(drop=-.015, lean=-3, fp=16, h=(-.055, .48, .16), th=(-.3, .4, -1), el=(1, -.2, .4)), dict(drop=.004, h=(-.055, .46, .16), th=(-.3, .4, -1), el=(1, -.2, .4)), dict(drop=.004, h=(-.055, .46, .16), th=(-.3, .4, -1), el=(1, -.2, .4)), dict(drop=.02, lean=2, h=(-.055, .42, .22), th=(-.3, .4, -1), el=(1, -.2, .4)), dict(drop=.13, lean=12, h=(-.055, -.04, .36))], 3.0,
   [0, .16, .25, .34, .62, .70, .82], dict(fw=.105, fo=18, kn=(.4, 0, 1), **BH_), flow=True, arm='ik', rig='grip', far=.90, root='bal', fast=True, gear=thrown((.27, .68), lambda g: V(0, 3.0, .35)), camera=(1, .12, .75))
def behind(g):
    thrown((.34, .66), lambda g: V(-.22, 1.75, -1.7))(g); g.box([0, 1.1, -1.92], [1.5, 2.2, .05], 0xDDE2E6)
ex('Med Ball Throw Behind Shoulder', 'g h.7 lb.6 fd.8 tp.5 ob.5 q.6', [dict(drop=.23, lean=40, h=(-.055, -.50, .24), twist=0), dict(drop=.10, lean=16, h=(-.055, -.24, .46)), dict(drop=-.012, lean=-6, fp=14, h=(-.055, .44, .10), th=(-.3, .4, -1), el=(1, -.2, .4), twist=-14), dict(drop=.0, lean=-10, h=(-.06, .46, -.04), th=(-.3, .4, -1), el=(1, -.2, .4), twist=-20, look=-30), dict(drop=.004, lean=-6, h=(-.06, .44, -.02), th=(-.3, .4, -1), el=(1, -.2, .4), twist=-20, look=-30), dict(drop=.01, lean=-2, h=(-.055, .42, .04), th=(-.3, .4, -1), el=(1, -.2, .4), twist=-12, look=-14), dict(drop=.12, lean=22, h=(-.055, -.20, .36))], 3.2,
   [0, .14, .25, .33, .55, .68, .83], dict(fw=.12, fo=16, kn=(.35, 0, 1), **BH_), flow=True, arm='ik', rig='grip', far=.92, root='bal', fast=True, gear=behind, camera=(1, .2, .3))
def wall_ball(z=1.75): return thrown((.25, .66), lambda g: V(0, .95, z), wall=1.9)
SQW = dict(fw=.14, fo=18, kn=(.45, 0, 1), **BH_)
ex('Balls Slam On Wall Squat', 'q g.8 ch.7 tr.6 fd.6 co.5', [dict(h=(-.055, -.10, .36), drop=.20, lean=18), dict(h=(-.055, -.10, .34), drop=.21, lean=18), dict(h=(-.06, -.04, .60), drop=.20, lean=26), dict(h=(-.03, -.04, .58), drop=.20, lean=24), dict(h=(-.05, -.04, .56), drop=.20, lean=20), dict(h=(-.055, -.10, .36), drop=.21, lean=18)], 2.0,
   [0, .12, .24, .34, .62, .80], SQW, flow=True, arm='ik', rig='grip', root='bal', fast=True, gear=wall_ball(), camera=(1, .18, .5))
# ---------- standing with the ball
def knee(s):
    o = 1 if s == 'L' else -1
    return {f'fz{s}': .16, f'fy{s}': .50, f'fp{s}': 24, f'kn{s}': (.05, .8, 1), 'bend': 26, 'lean': 4, 'twist': o * -12, 'h': (-.055, -.16, .36), 'th': (-.35, 1, 0), 'el': (.9, -.4, .2), 'hip': (-o * .05, 0, 0), 'nod': 10}
OVB = dict(h=(-.055, .42, .14), th=(-.3, .4, -1), el=(1, -.2, .4), lean=-2, bend=0, drop=.006)
ex('Medicine Ball Elbow To Knee', 'co ob.8 hf.7', [OVB, knee('L'), knee('R')], 3.4, ALT8, dict(fw=.07, fo=7, th=(-.35, .8, .3), el=(.9, -.4, .3)), root='high', arm='ik', rig='grip', prop='medball', camera=(.8, .18, 1))
def tapk(s): return {f'fz{s}': .31, f'fy{s}': .31, f'fp{s}': -8, f'kn{s}': (.08, .5, 1), 'hip': ((.06 if s == 'L' else -.06), 0, 0), 'u' + ('R' if s == 'L' else 'L'): (.15, -.5, .85)}
TT0 = dict(drop=.02, hip=(0, 0, 0))
ex('Medicine Ball Toe Tap', 'q hf.8 ca.7 co.5', [TT0, tapk('L'), TT0, tapk('R')], 1.3, [0, .25, .5, .75], dict(fw=.075, fo=6, kn=(.15, 0, 1), u=(.18, -1, .2), el=(.3, 0, -1), eb=50, tw=80, lean=6, nod=10), flow=True, root='high', gear=lambda g: g.move(2, .30, .30, BALL_C, lambda i: V(0, 0, .36), lambda i: V(0, .30, .36)), camera=(.9, .2, .7))
