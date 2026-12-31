"""Fit Factory additions, batch A. Built like the sets they copy; to() files each one under that family so its mistakes fit."""
from lib import *
from sets.a_squat import smith, RAIL, UP_, SIDES_, FEET, UP, LOW, FS, squat_band, wall
import sets.a_squat as a, sets.b_lunge as b, sets.d_hinge as d, sets.e_glutes as e, sets.s_machines as s
from sets.i_raise import landmine
from gym import Piece
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND

def to(set_, n=1):
    for x in ALL[-n:]: x['set'] = set_
def both(*gears): return lambda g: [q(g) for q in gears]
def wedges(fw): return lambda g: [g.box([x * fw * g.b.h, .022, g.at('ankleR')[2] - .02], [.13, .044, .12], DARK, .006) for x in (-1, 1)]
HEEL = dict(fp=12, fy=.008); WG = wedges(.098)

# --- squats
ex('Barbell Elevated Back Squat', 'q g.75 ad.45 lb.35', [UP, dict(drop=.255, lean=30)], 4.0, LOWER, {**FEET, **HEEL, **back_bar()}, prop='bar-heavy', arm='bar', barf='back', load=.7, gear=WG)
ex('Barbell Elevated Front Squats', 'q g.7 ad.4 co.4 ub.35', [UP, dict(drop=.262, lean=17)], 4.0, LOWER, {**FEET, **HEEL, **front_bar()}, prop='bar', arm='bar', barf='front', load=.6, gear=WG)
ex('Dumbbell Elevated squats', 'q g.75 ad.4 fa.4', [UP, dict(drop=.255, lean=24)], 4.0, LOWER, {**FEET, **HEEL, 'fw': .085, 'fo': 12, 'kn': (.2, 0, 1), 'u': (.20, -1, .02), 'el': (.3, 0, -1), 'eb': 7, 'tw': 90}, prop='dumbbell', held='LR', load=.3, gear=wedges(.085))
GOB = dict(prop='goblet-kettlebell', arm='ik', af='c', load=.3)
ex('Kettlebell Elevated Squat', 'q g.75 ad.45 co.35', [UP, dict(drop=.265, lean=17)], 4.0, LOWER, {**FEET, **GOBLET, **HEEL}, gear=WG, **GOB)
ex('Goblet Cyclist Squat', 'q g.6 co.35', [UP, dict(drop=.262, lean=12)], 4.0, LOWER, {**GOBLET, 'fw': .040, 'fo': 6, 'kn': (.12, 0, 1), 'fp': 16, 'fy': .014}, gear=wedges(.040), **GOB)
ex('Goblet Squat Entry', 'q g.8 ad.6 hf.3', [{**UP, **CHEST}, {**CHEST, 'drop': .272, 'lean': 24}], 4.6, LOWER, {**FEET, 'fw': .115, 'fo': 24, 'kn': (.55, 0, 1)})
ex('Sumo Squat', 'ad g.9 q.85 h.35', [UP, dict(drop=.205, lean=22)], 4.0, LOWER, {**a.WIDE, 'fw': .19, **CHEST})
to('a_squat', 7)
ex('Banded Front Squat', 'q g.8 ad.4 co.4', [UP, dict(drop=.245, lean=22)], 4.0, LOWER, FS, af='c', rig='grip', gear=squat_band)
ex('Suitcase KB squats', 'q g.85 ob.5 fa.4 ad.4', [UP, dict(drop=.235, lean=32)], 4.0, LOWER, {**FEET, 'fw': .085, 'fo': 12, 'kn': (.2, 0, 1), 'u': (.22, -1, .02), 'el': (.3, 0, -1), 'eb': 7, 'tw': 90}, prop='kettlebell', held='L', load=.15)
to('a_squat', 2)
def rack_pins(g):
    y = min(float(q[1]) for q in g.bars) - .032; z = float(min(g.bars, key=lambda q: q[1])[2])
    for x in (-.62, .62):
        for dz in (-.36, .30): g.beam([x, 0, z + dz], [x, 2.0, z + dz], .06); g.box([x, .02, z + dz], [.14, .04, .14])
        g.tube([x, y, z - .36], [x, y, z + .30], .022, STEEL)
    for dz in (-.36, .30): g.beam([-.62, 2.0, z + dz], [.62, 2.0, z + dz], .06)
ex('Pin squats', 'q g.9 ad.5 lb.4', [UP, dict(drop=.225, lean=38)], 5.0, (.04, .46, .66, .94), {**FEET, **back_bar()}, prop='bar-heavy', arm='bar', barf='back', load=.7, gear=rack_pins)
to('a_squat')
ex('Wall lean hack squats', 'q g.6 ad.4', [dict(hip=(0, .84, -.40)), dict(hip=(0, .52, -.40))], 4.0, LOWER, {'fw': .085, 'fo': 10, 'fz': .02, 'kn': (.2, 0, 1), 'lean': -7, 'u': (.25, -1, .35), 'el': (.4, 0, -1), 'eb': 40, 'tw': 150}, root='fix', gear=wall)
to('a_squat')

# barbell between the legs, one hand in front and one behind
def jbar(g):
    way = lambda i: unit((g.grip('L', i) - g.grip('R', i)) * V(0, 0, 1)); c = g.mid
    g.rod(lambda i: c(i) - way(i) * .95, lambda i: c(i) + way(i) * .95, .0145)
    for x in (-1, 1): g.move(0, .42, .42, RUBBER, lambda i, x=x: c(i) + way(i) * x * .76, lambda i, x=x: c(i) + way(i) * x * .82)
ex('Jefferson Squat', 'q g.9 ad.7 h.4 co.4 fa.4', [dict(drop=.045, lean=4), dict(drop=.215, lean=24)], 4.0, LOWER, {'fw': .20, 'fo': 34, 'kn': (.85, 0, 1), 'hL': (-.15, -.60, .17), 'hR': (-.15, -.60, -.17), 'th': (0, 0, 1), 'el': (1, 0, 0)}, arm='ik', rig='grip', load=.4, gear=jbar)
to('a_squat')

# --- lunges and steps
M = b.M; BACKL = b.back(); FWD = b.fwd()
b.lunge('Curtsy Lunge', 'g q.85 ab.7 ad.5', {}, b.curtsy(), CHEST)
b.lunge('Kettlebell Reverse Lunge Alternating Between Leg', M + ' co.3', {}, b.back(), GOBLET, prop='goblet-kettlebell', arm='ik', af='c')
to('b_lunge', 2)
def combo(name, far, k, prop):
    top = {**b.S0}; sq = dict(drop=.245, lean=24, hip=(0, 0, 0)); one = {**b.S0, **far}
    ex(name, M + ' co.3', [top, sq, one, mirror(one)], 11.0, [(0, 0), (.02, 0), (.10, 1), (.13, 1), (.21, 0), (.23, 0), (.33, 2), (.37, 2), (.46, 0), (.50, 0), (.58, 1), (.61, 1), (.69, 0), (.71, 0), (.81, 3), (.85, 3), (.96, 0), (1, 0)],
       {**FEET, 'fw': .085, 'fo': 10, 'kn': (.2, 0, 1), **GOBLET}, prop=prop, arm='ik', af='c', load=.3, root='high', stepping=True)
    to('b_lunge')
combo('Dumbbell Goblet Squat To Reverse Lunge', b.back(), 'L', 'goblet-dumbbell')
combo('Kettlebell Goblet Squat To Front Lunges', b.fwd(), 'R', 'goblet-kettlebell')
def lunge_band(g):
    under = lambda x: (lambda i: g.sole('R', i, .004, .01) + V(x * .056, 0, 0)); g.stretch(under(-1), under(1), .03)
    g.wrap(under(-1), lambda i: g.grip('L', i), V(-.3, 0, 1)); g.wrap(under(1), lambda i: g.grip('R', i), V(1, 0, .25))
ex('Band Lunges', M, [dict(drop=.035, lean=4), dict(drop=.215, lean=8)], 3.8, LOWER, {**b.ON, 'fw': .066, **b.SPLIT, **SHOULDERS}, root='high', af='c', rig='grip', gear=lunge_band)
to('b_lunge')
def march(hip=.03):
    up = {'fyL': .34, 'fzL': .20, 'fpL': 18, 'knL': (.03, .4, 1), 'hip': (hip, 0, 0), 'pside': 1.5}
    return [dict(hip=(0, 0, 0)), up, mirror(up)]
def marching(name, m, arms, **kw):
    ex(name, m, march(), 2.8, [(0, 0), (.04, 0), (.22, 1), (.30, 1), (.48, 0), (.54, 0), (.72, 2), (.80, 2), (.98, 0), (1, 0)], {'fw': .055, 'fo': 6, 'kn': (.08, 0, 1), 'drop': .012, 'lean': 2, **arms}, root='high', lift=0, **kw)
    to('d_hinge')
marching('Barbell March', 'hf q.7 co.7 g.5 ca.4', back_bar(), prop='bar', arm='bar', barf='back', load=.4)
marching('Dumbbell March', 'hf q.7 co.6 fa.6 tp.4', HANG, prop='dumbbell', held='LR')
marching('Kettlebell Hold March', 'hf q.7 co.7 g.4', GOBLET, prop='goblet-kettlebell', arm='ik', af='c')

BOX = .36; SB_ = BOX / 1.82
push_ = dict(drop=.11 - SB_ * .3, lean=24, hip=(0, 0, .12), fzR=.36, fyR=BOX + .012, fzL=-.02, fpL=24, uL=(.16, -.5, .9), uR=(.2, -.9, -.45), eb=70)
air = dict(drop=-SB_ - .07, lean=8, hip=(0, 0, .26), fzR=.34, fzL=.30, fyR=BOX + .15, fyL=BOX + .10, fp=28, u=(.2, -.6, .7), eb=70)
ex('Plyo Step Up', 'q g.9 ca.8 h.4 co.4', [push_, air, mirror(push_), mirror(air)], 1.9, [0, .27, .5, .77], {'fw': .055, 'fo': 5, 'kn': (.10, 0, 1), 'el': (.3, 0, -1), 'tw': 80}, flow=True, root='high', fast=True, lift=0,
   gear=lambda g: g.box([0, BOX * g.S / 2, .40 * g.S], [.56, BOX * g.S, .42], WOOD, .015))
to('b_lunge')

# --- hinges
d.dumb('Dumbbell Romanian Deadlift', d.HM, 70, .05, low=d.NEAR(.22))
d.dumb('Kettlebell Staggered Stance Stiff Deadlift', d.HM + ' ab.4', 70, .035, prop='kettlebell', base={**d.KICK, 'eb': 5}, stand='R', top=dict(u=(.14, -1, .36)), low=dict(u=(.16, -1, -.10)))
ex('Dumbbell Sumo Deadlift', 'g ad.9 q.8 h.6 lb.5', [dict(drop=.19, lean=40, h=(-.15, -.63, .07)), dict(drop=.004, lean=0, h=(-.15, -.60, .11))], 3.8, REP, {**d.SUMO, 'fw': .17, 'fo': 30, 'th': (0, .1, 1), 'el': (.7, 0, -1)}, prop='goblet-dumbbell', arm='ik', load=.4, fit={0: ('hands', .24)})
def plinth(g): z = float(g.mid(0)[2]); g.box([0, .09, z], [.34, .18, .34], WOOD, .012)
KBD = dict(prop='goblet-kettlebell', arm='ik', load=.4, fit={0: ('hands', .42)}, gear=plinth)
ex('Elevated Kettlebell Deadlift', 'g h.9 q.7 lb.6 fa.4', [dict(drop=.14, lean=48, h=(-.135, -.62, .06)), dict(drop=.004, lean=0, h=(-.135, -.62, .10))], 3.8, REP, {'fw': .115, 'fo': 14, 'kn': (.3, 0, 1), **d.KB}, **KBD)
ex('Elevated Kettlebell Sumo Deadlift', 'g ad.9 q.8 h.6 lb.4', [dict(drop=.14, lean=34, h=(-.135, -.63, .06)), dict(drop=.004, lean=0, h=(-.135, -.62, .10))], 3.8, REP, {**d.SUMO, 'fw': .165, 'fo': 30, **d.KB}, **KBD)
ex('Resistance Band Deadlift', 'g h.9 q.7 lb.7', [dict(drop=.19, lean=52, nod=-6), dict(drop=.004, lean=0)], 3.8, REP, {**d.FT}, arm='hang', rig='grip', gear=lambda g: (g.bar(.05, .012, BAND), [g.wrap(g.underfoot(k), lambda i, k=k: g.grip(k, i), V(x, 0, .25)) for x, k in SIDES_]), camera=(1, .22, .75))
ex('Barbell Hold', 'fa tp.8 co.5 g.3', [dict(bend=0), dict(bend=1.5)], 4.0, HOLD, {**d.FT, 'drop': .004}, prop='bar-heavy', arm='hang', load=.7)
d.rdl('Stiff-legged Deadlift Machine', d.HM, 80, .016, prop=None, rig='grip', gear=d.lever_rdl)
to('d_hinge', 8)
# landmine: the other end of the bar turns in a joint on the floor in front
MID = dict(arm='ik', rig='grip', load=.4, gear=landmine('mid', 1.45), camera=(1, .22, .8))
LMB = {'fw': .10, 'fo': 10, 'th': (0, .2, 1), 'el': (.7, 0, -1)}
ex('Landmine Barbell Deadlift', 'g h.9 q.7 lb.7 fa.4', [dict(drop=.19, lean=50, h=(-.13, -.62, .06), nod=-8), dict(drop=.004, lean=0, h=(-.13, -.61, .12))], 3.8, REP, {**LMB, 'kn': (.2, 0, 1)}, fit={0: ('hands', .32)}, **MID)
ex('Landmine Stiff Stance Deadlift', d.HM, [dict(drop=.004, lean=0, h=(-.13, -.61, .12)), dict(drop=.018, lean=78, h=(-.13, -.62, .04))], 4.0, LOWER, LMB, **MID)
to('d_hinge', 2)

# one leg on the rails of the Smith machine
ex('One Leg Deadlift Smith Machine', d.HM + ' ab.4', [dict(drop=.006, lean=2, hfL=6, kbL=55, apL=6), dict(drop=.045, lean=68, hfL=-64, kbL=12, apL=20)], 4.4, LOWER, {**d.ONEL, 'gw': .15, 'th': (-1, 0, 0), 'el': (.5, 0, -1), 'bz': -.02},
   prop='bar-heavy', arm='hang', legL='fk', lf='w', root='balx', load=.5, gear=smith, camera=(1, .22, .6))
ALL[-1]['spec']['modes'].update(rail=RAIL, ghost=True); to('d_hinge')

# --- bridges and thrusts
bridge_up = d.down_(27)
def lift(k): o = {'fyL': .24, 'fzL': -.17, 'fpL': 10}; return {**bridge_up, **(o if k == 'L' else {'fyR': .24, 'fzR': -.17, 'fpR': 10})}
for name in ('Glute Bridge March',):
    ex(name, 'g h.7 co.6 hf.4', [bridge_up, lift('L'), lift('R')], 4.0, [(0, 0), (.06, 0), (.22, 1), (.30, 1), (.46, 0), (.56, 0), (.72, 2), (.80, 2), (.96, 0), (1, 0)], {**d.BRIDGE, **d.PALMS}, rig='palm-flat', lift=0, gear=lambda g: g.mat(-1.45, .15), **d.ONBACK)
    to('d_hinge')
d.thrust('Kas Hip Thrust', 'g h.5 q.2', d.HB, lo=-13, hi=1, prop='bar-heavy', arm='bar', barf='hips', gear=d.on_hips, sec=2.8)
d.thrust('Bench Frog Barbell Glute', 'g ab.5 ad.4', {**d.HB, 'fw': .024, 'fo': 60, 'kn': (1, .62, 0), 'fz': -.14}, lo=-28, hi=0, prop='bar', arm='bar', barf='hips', gear=d.on_hips)
d.bridge('Kettlebell Hold Glute Bridge With Resistance Band', 'g h.7 ab.6 co.3', {**d.LAPD, 'h': (.10, .155, .03), 'kn': (.2, 1, 0), 'fw': .075}, gear=both(d.knee_band, d.kb_lap), **d.ID)
out, inn = (.85, 1, 0), (.02, 1, 0)
ex('Thrust To Abduction', 'g ab.9 h.6', [d.th(-30, kn=inn), d.th(0, kn=inn), d.th(0, kn=out)], 4.6, [(0, 0), (.04, 0), (.24, 1), (.30, 1), (.46, 2), (.56, 2), (.70, 1), (.74, 1), (.94, 0), (1, 0)], {**d.TH, **d.ACROSS, 'fw': .075, 'fo': 14}, af='c', gear=both(d.bench_across, d.knee_band), **{**d.ONBACK, 'camera': (.75, .5, .75)})
to('d_hinge', 4)
# kneeling, the landmine across the lap, its joint on the floor beside the body
def knl(back, lean): return dict(lean=lean, hf=lean + back, kb=90 + back, h=(.20, .03, .19))
def side_mine(g):
    P = V(-1.45, .06, float(np.mean([g.mid(i)[2] for i in range(g.n)]))); d = lambda i: unit(g.mid(i) - P); D = max(np.linalg.norm(g.mid(i) - P) for i in range(g.n)) + .62
    g.rod(lambda i: P, lambda i: P + d(i) * (D - .30), .014); g.rod(lambda i: P + d(i) * (D - .30), lambda i: P + d(i) * D, .025)
    g.move(0, .30, .30, RUBBER, lambda i: P + d(i) * (D - .28), lambda i: P + d(i) * (D - .22)); g.box([P[0], .015, P[2]], [.5, .03, .5], DARK); g.tube([P[0], .02, P[2]], [P[0], .09, P[2]], .035, FRAME)
ex('Landmine Kneeling Hip Thrust', 'g h.7 q.3 co.3', [knl(50, 38), knl(0, 0)], 3.4, REP, {'pin': (0, .085, 0), 'ha': 7, 'ap': 62, 'floor': .02, 'th': (-1, 0, 0), 'el': (1, .1, -.5)}, root='pin', at='knees', leg='fk', arm='ik', hand='hip', rig='grip', gear=both(side_mine, lambda g: g.mat(-.8, .5)), camera=(.8, .25, 1))
to('d_hinge')
SIS = [dict(hip=(0, .965, -.005), lean=-2, fp=8), dict(hip=(0, .665, .125), lean=-33, fp=56, nod=10)]
ex('Landmine Sissy Squat', 'q hf.4 co.35', SIS, 3.8, LOWER, {**GOBLET, 'fw': .055, 'fo': 4, 'kn': (.08, 0, 1), 'th': (0, .4, 1)}, root='fix', af='c', arm='ik', rig='grip', gear=landmine('mid', 1.45), camera=(1, .22, .8))
to('c_legs')

# --- hips
ex('Banded Glute Kick', 'g h.6', [dict(hfL=14, kbL=34, lean=10), dict(hfL=-34, kbL=14, lean=18, bend=-4)], 2.8, None, {**e.STANDR, **HIPS, 'apL': -30}, gear=lambda g: e.loop(g, 'shin', .84, .065, .035), camera=(1, .2, .4), **e.FK1)
to('e_glutes')
ex('Standing Front To Back Kick', 'hf g.8 h.6 q.5 co.4', [dict(hfL=62, kbL=6, lean=-4), dict(hfL=14, kbL=48, lean=4), dict(hfL=-34, kbL=14, lean=16), dict(hfL=14, kbL=48, lean=4)], 2.6, [0, .25, .5, .75], {**e.STANDR, **HIPS, 'apL': -30}, flow=True, camera=(1, .2, .4), **e.FK1)
to('e_glutes')
def box_seat(g):
    c = g.pad(('pelvis', 'thigh'), UP_, (.44, .30, .08), centre=g.at('hips') * V(0, 1, 1)); g.feet(c, c[2] - .11, c[2] + .11, .4)
ex('Banded Seated Abduction', 'ab g.8', [dict(kn=(-.05, 1, .35)), dict(kn=(1.3, .8, .35))], 2.8, None, {**SITTING, **HIPS, 'fw': .10, 'fo': 16, 'lean': 4}, root='fix', rig='palm', gear=both(box_seat, lambda g: g.loop('thigh', .84, .05)), camera=(.55, .4, 1))
to('e_glutes')
def upright_back(g):
    keep = e.chair; e.chair = lambda g: keep(g, False)
    try: e.thigh_pads(1)(g)
    finally: e.chair = keep
ex('Lean Forward Hip Abduction', 'g ab.9', [dict(ha=4), dict(ha=36)], 3.0, None, {**e.ST, 'lean': 30, 'nod': -18}, gear=upright_back, **e.SK)
to('e_glutes')

# --- donkey kick under the Smith bar: the sole of one foot drives the bar up its rails
def smith_foot(g):
    q = np.array([g.sole('L', i, .055, -.02) for i in range(g.n)]); z = float((q[:, 2].min() + q[:, 2].max()) / 2); c = lambda i: V(0, q[i][1], z)
    g.rod(lambda i: c(i) - V(.75, 0, 0), lambda i: c(i) + V(.75, 0, 0), .0145)
    for x in (-1, 1):
        g.move(0, .36, .36, RUBBER, lambda i, x=x: c(i) + V(x * .63, 0, 0), lambda i, x=x: c(i) + V(x * .68, 0, 0))
        g.beam([x * .56, 0, z], [x * .56, 1.9, z], .05, color=STEEL); g.box([x * .56, .02, z], [.10, .04, .60])
    g.beam([-.56, 1.9, z], [.56, 1.9, z], .06); g.mat(-.75, .85)
ex('Smith Machine Donkey Kick', 'g h.6 q.4', [dict(hfL=42, kbL=108, apL=-4), dict(hfL=-10, kbL=90, apL=-4)], 3.0, None, {**QUAD}, gear=smith_foot, **{**FOURS, 'camera': (1, .25, .35)})
to('e_glutes')

# --- yoga
ex('Warrior 1 Alignment', 'q g.7 hf.6 sd.5 co.4', [dict(drop=.185, bend=0), dict(drop=.20, bend=-4)], 5.0, HOLD, {'fw': .085, 'fzR': .46, 'fzL': -.52, 'foL': 45, 'foR': 2, 'knR': (.08, 0, 1), 'knL': (.35, -.1, 1), 'lean': 0, 'nod': -6, 'u': (.16, 1, .04), 'el': (1, 0, -.2), 'eb': 6, 'tw': 175}, root='high', rig='palm', camera=(1, .18, .55))
to('q_mobility')

# --- transverse lunge: the foot steps out to the side and back and opens that way
def trans(): return {'drop': .20, 'lean': 30, 'hip': (-.30, 0, -.10), 'fwL': .27, 'fzL': -.30, 'foL': 100, 'knL': (1, 0, -.15), 'pturn': -35, 'knR': (.05, 0, 1)}
b.lunge('Dumbbell Transverse Lunges', 'g q.9 ad.8 ab.5 h.4', {}, {**trans(), **GOBLET}, GOBLET, prop='goblet-dumbbell', arm='ik', af='c', root='bal')
to('b_lunge')

# --- hack squat machine (gym3d): as in s_machines, with a staggered stance or bands
def hacker(name, m, stagger=0., extra=None):
    ex(name, m, [{}, {}]); to('s_machines')
    P = Piece('hack-squat'); plate, back, sh, hs = P.spot('^footplate'), P.spot('^back'), P.spots('^shoulder', least=.02), P.spots('^sled .foam'); dn = V(0, -.7071, .7071); f = lambda sw, p: dict(sled=s.bigger(p, sw, 2.7))
    along = unit(V(0, .56, .83))
    step = lambda k, sw, p: (P.face(plate, s.UP)[0] + V(s.SIDE(k) * .15 * p['S'], 0, 0) + along * (.06 - (stagger if k == 'L' else -.25 * stagger)), P.face(plate, s.UP)[1], V(0, .56, .83))
    hold = lambda k, sw, p: P.grab(hs[0 if k == 'L' else 1], (-s.SIDE(k), 0, 0), **f(sw, p))
    sit = s.pads(P, (('chest', 'pelvis'), back, (0, 1, 1), f)) + [('shoulders', lambda sw, p: P.point(sh[0]['mid'] + dn * (sh[0]['half'][2] + .062 * p['S']), 1, **f(sw, p)), tuple(dn))]
    def g_(g):
        g.place(P, sled=lambda i: f(g.W[i]['p']['swR'], g.W[i]['p'])['sled'])
        if extra: extra(g)
    fit(name, [dict(sw=.10), dict(sw=.76)], dict(hip=(0, .85, .3), lean=-45, bend=2, kn=(.35, .5, 1), el=(1, -.3, .5), nod=20, fo=10), times=LOWER, seconds=4.0, root='sit', still=False, sit=sit, leg='on', step=step, arm='on', hold=hold, gear=g_, camera=(1, .22, .5))
def sled_bands(g):
    for x, k in SIDES_: g.stretch(V(x * .42, .06, .25), lambda i, x=x, k=k: g.at('shoulder' + k, i) + V(x * .16, -.02, -.02), .035)
hacker('B-stance Squat Hack Squat Machine', 'q g.85 ad.35', stagger=.16)
hacker('Banded Hack Squat', 'q g.8 ad.35', extra=sled_bands)

# --- on one leg with a band in front to hold
def band_post(g):
    y = 1.35; z = float(max(g.grip('L', i)[2] for i in range(g.n))) + .55; g.beam([0, 0, z], [0, y + .05, z], .07); g.box([0, .02, z], [.4, .04, .4])
    for k in 'LR': g.stretch(V(0, y, z), lambda i, k=k: g.grip(k, i), .024); g.handle(k, .045, BAND)
ex('Band Single Leg Pistol Squat', 'q g.9 ad.4 hf.4', [dict(drop=.006, lean=4, hf=24, kb=14), dict(drop=.262, lean=34, hf=86, kb=6, ap=-8, hip=(0, 0, -.03))], 4.4, LOWER, {**b.ONE_, **FRONT}, legL='fk', lf='w', root='balx', rig='grip', gear=band_post)
to('b_lunge')
