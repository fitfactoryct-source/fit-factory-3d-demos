"""Fit Factory additions, batch B, written in the same style as the other sets."""
import numpy as np
from lib import *
from shapes import kettlebell
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP, BLUE
from sets.a_squat import UP_, SIDES_, FEET, UP, LOW
from sets.b_lunge import fwd, back, S0, ON, STEP
from sets.d_hinge import FT, D, ONEL, SL
from sets.e_glutes import calf, STANDR, FK1, loop
from sets.f_bench import over, on_floor, FM, db_press
from sets.g_push import pushup, gripped, plank, box, PU
from sets.h_press import STAND, SPLIT, REST, DBO, onearm, under, one, SP
from sets.i_raise import SW, LA, LB, UA, UB, UM, R1, one_arm, raise_, front, band_between, landmine
from sets.j_arms import push, BI, HM
from sets.k_rows import BO, KN, KNEEL, STAG, stagrow, down, band_post, vgrip, NT
from sets.l_pulls import pd_machine
from sets.n_power import seq, OL, CB, FLOOR_, KNEE, TALL, RACK, PRESSM, OH, LOWR, catch
from sets.q_mobility import PRO, PRW, UPP, matf

def alias(new, old, **change):
    """The same movement under our name: keeps the set it came from, so it keeps its mistakes."""
    e = dict(next(x for x in ALL if x['name'] == old)); e.update(id=slug(new), name=new, **change); ALL.append(e); return e
ALT8 = lambda n: [j / n for j in range(n)]

# --- push-ups
def trunk(g, i, x, y, z): return g.at('waist', i) + g.M[i][1][:, :3] @ V(x, y, z)
def band_back(g):
    """A band from hand to hand, across the upper back."""
    for s, k in SIDES_:
        a = lambda i, s=s: trunk(g, i, s * .29, .29, -.13); b = lambda i, s=s: trunk(g, i, s * .09, .28, -.175); g.handle(k, .05, BAND)
        g.stretch(lambda i, k=k: g.grip(k, i), a, .03); g.stretch(a, b, .03)
    g.stretch(lambda i: trunk(g, i, -.09, .28, -.175), lambda i: trunk(g, i, .09, .28, -.175), .03)
pushup('Band Pushups', PU, gear=band_back)
def plate_back(g):
    n = lambda i: -g.M[i][1][:, :3] @ Z; c = lambda i: trunk(g, i, 0, .16, 0) + n(i) * .155; g.move(0, .42, .42, RUBBER, c, lambda i: c(i) + n(i) * .05)
pushup('Weighted Push Up', PU, gear=plate_back)
gripped('Wide Dumbbell Push Up', 'ch fd.7 tr.5 co.4', .37, .062, (0, 0, 1), (.9, .1, -.4), low=.22)
gripped('Knuckle Push Ups', PU + ' fa.3', .25, .052, (0, 0, 1), (.4, .1, -1), prop=None, held=None, low=.20)
def parallettes(g):
    for k in 'LR':
        p = g.grip(k, 0); a = g.across(k, 0); g.rod(lambda i, p=p, a=a: p - a * .13, lambda i, p=p, a=a: p + a * .13, .017, WOOD)
        for s in (-1, 1): q = p + a * s * .12; g.beam([q[0], 0, q[2]], q, .03); g.box([q[0], .012, q[2]], [.20, .024, .05])
gripped('Parallettes Push-up', PU, .25, .17, (0, 0, 1), (.4, .1, -1), prop=None, held=None, gear=parallettes, low=.20)
# one hand behind the back, the feet wide
pushup('One Arm Push Ups', 'ch tr.9 fd.7 co.8 ob.6', wide=.05, low=.24, el=(.5, .1, -1), arm=.50,
    hand=dict(uR=(.16, -.55, -.80), elR=(.9, .2, .1), ebR=104, twR=170), base=dict(fw=.26), armR='fk', rig='palm-bend')

alias('Plyometric Push-ups', 'Plyometric Push-Up Test')
a, bk, L = plank(0, 0, .50); a2, _, _ = plank(0, 0, .20, share=.3); af, _, _ = plank(.24, 0, .47)
top_, air = dict(lean=90 - a, ap=a - 24), dict(lean=90 - af, ap=af - 24, hy=0)
ex('Clap Push Up', 'ch tr.9 fd.8 co.5', [top_, dict(lean=90 - a2, ap=a2 - 24), dict(lean=90 - a - .5, ap=a - 24), {**air, 'h': (.22, .22, .03)}, {**air, 'h': (.015, .30, .06)}, {**air, 'h': (.22, .22, .03)}, dict(lean=90 - a - .5, ap=a - 24)], 2.6,
    [0, .34, .53, .62, .68, .74, .82], {'h': (.27, 0, 0), 'el': (.75, .1, -.75), 'pin': (0, 0, -bk - L), 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', flow=True, fast=True, camera=(1, .25, .6))
# one hand leaves the floor
def lift_keys(hand):
    def f(k):
        t, b = k; l = {**t, 'hL': hand}; return [t, b, t, l, t, b, t, mirror(l)]
    return f
pushup('Push Up Arm Lift', 'ch tr.8 fd.8 co.8 ob.5', wide=.25, keys=lift_keys((.20, .50, .48)), sec=8.0, times=[(0, 0), (.04, 0), (.12, 1), (.18, 1), (.25, 2), (.33, 3), (.39, 3), (.46, 4), (.54, 4), (.62, 5), (.68, 5), (.75, 6), (.83, 7), (.89, 7), (.96, 0), (1, 0)], base=dict(fw=.17))
a, bk, L = plank(0, 0, .512)
t = dict(lean=90 - a, ap=66 - 90 + a); tap = {**t, 'hL': (-.11, .34, .15), 'hyL': -55}
ex('Shoulder taps', 'co ob.8 fd.6 tr.4 ch.3', [t, tap, mirror(tap)], 4.0, ALT, {'h': (.22, 0, 0), 'el': (.4, .1, -1), 'pin': (0, 0, -bk - L), 'fw': .17, 'kb': 3, 'ha': 2.5, 'nod': -10}, root='pin', at='tips', leg='fk', arm='flat', camera=(.8, .35, .9))
# feet on a box, hips high
def toe_box(h): return lambda g: g.box([0, h * g.S / 2, g.at('ankleR')[2] - .02], [.70, h * g.S, .40], WOOD, .015)
ex('Elevated Pike Push-up', 'fd sd.6 tr.8 tp.3 co.3', [dict(lean=146, hip=(0, .99, -.34)), dict(lean=156, hip=(0, .87, -.22), nod=-24)], 3.4, (.05, .46, .52, .93), {'h': (.23, 0, .06), 'el': (.7, .3, -.8), 'fw': .06, 'fo': 2, 'fp': 48, 'fy': .45, 'fz': -.90, 'kn': (.05, -.2, 1), 'nod': -14}, root='fix', arm='flat', gear=toe_box(.45), camera=(1, .25, .4))
# upside down against a wall
def wall_behind(g): q = g.skin(('footL', 'footR')); z = q[:, 2].min() - .012; g.box([0, 1.15, z - .03], [1.3, 2.3, .06], 0xDDE3E6, .01)
HS = {'h': (.25, 0, .06), 'el': (.5, .3, .8), 'hf': 0, 'kb': 3, 'ha': 3, 'ap': 30, 'nod': -22, 'hy': 150}
ex('Handstand Push-up', 'fd sd.7 tr.9 tp.6 co.4', [dict(lean=180, hip=(0, 1.07, -.02)), dict(lean=174, hip=(0, .87, -.07))], 3.6, (.05, .46, .52, .93), HS, root='fix', leg='fk', arm='flat', gear=wall_behind, camera=(1, .12, .45))
# prone, the hips stay down
ex('Diamond Cobra Push Up', 'tr.9 ch.6 lb co.3', [dict(lean=86, bend=-9, hf=-3, nod=-6), UPP], 3.6, (.05, .42, .56, .94), {**PRO, 'h': (.085, 0, .40), 'hy': 8, 'el': (.7, .2, -.8)}, **PRW)
PH = dict(hd=(.12, .142, .0), el=(1, .05, .5))
ex('Prone Back Extension', 'lb g.6 ub.5 h.3', [dict(lean=85, bend=-8, hf=-5, nod=-4), dict(lean=80, bend=-28, hf=-10, nod=-6)], 3.6, REP, {**PRO, **PH}, **{**PRW, 'arm': 'fk', 'af': 'c', 'rig': 'palm'})

# --- pull-ups and pulldowns
alias('Negative Pull Up', 'Pull Ups', seconds=6.0, spec={**next(x for x in ALL if x['name'] == 'Pull Ups')['spec'], 'times': [(0, 1), (.12, 1), (.78, 0), (.82, 0), (1, 1)]})
def cross_high(g):
    z = g.at('shoulderR')[2] + .50
    for s, k in ((1, 'L'), (-1, 'R')): p = g.side_tower(s * 1.0, 2.15, z + .03 * s); g.cable(p, g.d_handle(k, p))
ex('Cross Lat Pulldown', 'la ub.7 bi.5 rd.5', [dict(h=(-.10, .55, .20), sh=(0, .012, 0)), dict(h=(.13, -.02, .08), sh=(0, -.022, -.008))], 3.4, REP, {**KN, 'lean': 4, 'th': (-.4, .1, -1), 'el': (.9, -1, -.1)}, arm='ik', rig='grip', gear=lambda g: (g.mat(-.6, .45), cross_high(g)), camera=(.45, .2, 1), **KNEEL)

# --- rows
def band_under(g):
    for s, k in SIDES_: g.wrap(g.underfoot(k), lambda i, k=k: g.grip(k, i), V(s, 0, .25)); g.handle(k)
def hang_c(lean, x=.10): r = np.radians(lean); return (x, -np.cos(r), np.sin(r))
RT = [dict(u=hang_c(55), eb=8), dict(u=(.12, -1, -.30), eb=100), dict(u=(.12, -1, -.45), eb=6), dict(u=(.12, -1, -.30), eb=100)]
ex('Band Row To Triceps', 'la ub.8 tr.9 rd.5 bi.4', RT, 4.6, ALT8(4), {**BO, 'lean': 55, 'el': (0, 0, -1), 'tw': 90}, af='c', flow=True, rig='grip', gear=band_under, camera=(1, .22, .6))

stagrow('Banded One Arm Row', None, lo=(.02, -.60, .06), hi=(.06, -.24, -.20), gear=lambda g: (g.wrap(g.underfoot('R'), lambda i: g.grip('L', i), V(-1, 0, .25)), g.handle('L')))
def low_front(y, z, x=0): return lambda g: g.tower(z, y, x=x, back=1)
def kneel_low(g):
    g.mat(-.6, .45); p = g.tower(1.15, .45, x=-.19, back=1); g.cable(p, g.d_handle('L', p))
ex('Cable Kneeling Row (meadow Alternate)', 'la ub.9 rd.6 bi.6 ob.3', [dict(hL=(-.02, -.30, .50), twist=8), dict(hL=(.08, -.42, -.02), twist=-9)], 3.2, REP, {**KN, 'lean': 22, 'thL': (0, 1, 0), 'elL': (.5, -.4, -1), 'uR': (.30, -1, .30), 'elR': (.5, 0, -1), 'ebR': 40, 'twR': 100}, armL='ik', rig='grip', gear=kneel_low, camera=(-1, .22, .7), **KNEEL)
A, _, L = plank(.062, 0, .572, share=0)
ex('Renegade Row', 'ub la.9 co.9 tr.4 bi.5 rd.5', [dict(), dict(hL=(.20, .46, -.17), twist=-7), dict(hR=(.20, .46, -.17), twist=7)], 5.0, ALT, {'lean': 90 - A, 'ap': A - 24, 'pin': (0, 0, .075 - L), 'th': (0, 0, 1), 'el': (.3, .4, -1), 'kb': 3, 'ha': 9, 'nod': -10}, own=lambda S: dict(h=(.15, .062 / S, 0)), root='pin', at='tips', leg='fk', arm='ik', hand='w', prop='dumbbell', held='LR', camera=(.9, .25, .7))
ex('Gorilla Row', 'ub la.9 rd.6 bi.6 tp.5 lb.4 co.4', [dict(h=down(74, .60, .05)), dict(hL=(.06, -.12, .12), hR=down(74, .60, .05), twist=-9), dict(hR=(.06, -.12, .12), hL=down(74, .60, .05), twist=9)], 4.6, ALT, {**BO, 'fw': .175, 'fo': 24, 'kn': (.5, 0, 1), 'drop': .15, 'lean': 74, 'th': NT(74), 'el': (.3, -.1, -1)}, prop='dumbbell', held='LR', arm='ik', af='c', load=.3, camera=(1, .24, .9), fit={0: ('hands', .17)})

# --- band work standing
FR_, TT = dict(u=(-.02, .0, 1), el=(.9, -.5, 0), eb=10, tw=92), dict(u=(1, .02, .10), el=(0, -.3, -1), eb=12, tw=92)
ex('Band Pull-Apart', 'rd ub.8 tp.6', [FR_, TT], 3.0, REP, SW, rig='grip', gear=band_between, camera=(.5, .3, 1))

def band_behind(g):
    for s, k in SIDES_:
        a = lambda i, s=s: trunk(g, i, s * .24, .17, -.11); g.handle(k, .045, BAND); g.stretch(lambda i, k=k: g.grip(k, i), a, .024); g.stretch(a, lambda i, s=s: trunk(g, i, s * .09, .18, -.165), .024)
    g.stretch(lambda i: trunk(g, i, -.09, .18, -.165), lambda i: trunk(g, i, .09, .18, -.165), .024)
ex('Resistance Band Chest Press', 'ch fd.6 tr.6', [dict(h=(.17, -.12, .12)), dict(h=(-.02, -.10, .58))], 3.2, REP, {**SPLIT, 'lean': 6, 'th': (-1, 0, 0), 'el': (.9, -.6, -.3)}, root='high', arm='ik', rig='grip', gear=band_behind, camera=(.9, .24, .7))
CURLS = [dict(u=(.05, -1, .02), el=(.05, 0, -1), eb=9, tw=4), dict(u=(.05, -1, .14), el=(-.08, 0, -1), eb=130, tw=4)]
BIS = [CURLS[0], CURLS[1], CURLS[0], LA, LB, LA]
ex('Banded Biceps To Shoulder Raise', 'bi sd.9 fa.4 tp.4', BIS, 6.4, [0, .17, .34, .48, .66, .84], SW, flow=True, rig='grip', gear=under, camera=(.7, .22, 1))
HR_ = [dict(h=(.03, -.56, .16), th=(-1, 0, 0), el=(.2, -.2, -1)), dict(h=(.03, -.14, .27), th=(-1, 0, 0), el=(.2, -1, -.1)), dict(h=(.02, -.04, .56), th=(-1, 0, 0), el=(1, -.3, 0)), dict(h=(.13, .06, .13), th=(-1, 0, 0), el=(1, .05, -.35))]
ex('Banded Curls To High Rows', 'bi rd.9 ub.8 tp.6', [HR_[0], HR_[1], HR_[0], HR_[2], HR_[3], HR_[2]], 6.4, [0, .17, .34, .48, .68, .84], {**SW, 'lean': 0}, flow=True, arm='ik', rig='grip', gear=band_post(1.25, 1.15), camera=(1, .24, .6))
raise_('Resistance Band Arms Raise', 'fd sd.4 ch.3', dict(u=(.10, -1, .16), el=(1, 0, -.4), eb=10, tw=92), dict(u=(.02, .02, 1), el=(1, -.25, 0), eb=9, tw=92), prop=None, gear=under)
ROLL = [dict(sh=(0, .055, .0)), dict(sh=(0, .022, -.045)), dict(sh=(0, -.016, .0)), dict(sh=(0, .022, .035))]
ex('Resistance Band Shoulder Roll', 'tp ub.6', ROLL, 3.0, ALT8(4), {**SW, **HANG}, flow=True, rig='grip', gear=under, camera=(1, .2, .35))
WR_ = [dict(u=(.10, -1, .12), el=(.6, 0, -1), eb=95, tw=4), dict(u=(.55, -1, -.14), el=(-.75, 0, -.8), eb=115, tw=4)]
ex('Resistance Band W-raise', 'rd ub.8 tp.6', WR_, 3.0, REP, SW, rig='grip', gear=band_between, camera=(.45, .3, 1))
ex('Resistance Band Squat With Lateral Raise', 'q g.9 sd.8 ad.4', [{**UP, **LA}, dict(drop=.20, lean=26, **LA), {**UP, **LA}, {**UP, **LB}], 5.0, [(0, 0), (.04, 0), (.28, 1), (.34, 1), (.54, 2), (.72, 3), (.78, 3), (.97, 0), (1, 0)], {**FEET, 'fw': .10}, rig='grip', gear=under, camera=(.8, .22, 1))
def band_heel(g):
    p = V(0, .05, g.at('ankleL')[2] - .55); g.box([0, .03, p[2]], [.40, .06, .08], DARK)
    for k in 'LR': g.stretch(p, lambda i, k=k: g.grip(k, i), .022); g.handle(k, .045, BAND)
OT = dict(u=(.02, 1, .28), el=(.12, .3, 1), tw=92)
ex('Resistance Band Overhead Triceps Extension', 'tr', [dict(eb=112), dict(eb=10)], 3.2, REP, {**SPLIT, 'lean': 10, **OT, 'nod': 6}, root='high', rig='overhead', gear=band_heel, camera=(1, .24, .5))
def band_back_low(g):
    g.mat(-.65, .30); p = V(0, .08, -1.0); g.box([0, .05, -1.02], [.5, .10, .08])
    for k in 'LR': g.stretch(p, lambda i, k=k: g.grip(k, i), .022); g.handle(k, .045, BAND)
ex('Kneeling Overhead Tricep Extension', 'tr', [dict(eb=112), dict(eb=10)], 3.2, REP, {**KN, 'lean': 8, **OT, 'nod': 6}, rig='overhead', gear=band_back_low, camera=(1, .24, .5), **KNEEL)

# --- glutes with a band
def post_front(g):
    for k in 'LR': x, y, z = g.grip(k, 0); g.tube([x, 0, z], [x, y + .08, z], .022, FRAME); g.box([x, .02, z], [.12, .04, .30], DARK)
ex('Banded Straight Leg Kickback', 'g h.6', [dict(hfL=8, kbL=5, lean=20), dict(hfL=-38, kbL=5, lean=28, bend=-5)], 3.0, REP, {**STANDR, 'fyR': .06, 'drop': .014 - .06 / 1.82, 'h': (.17, 1.10, .50), 'th': (-1, 0, 0), 'el': (.7, -1, 0)}, arm='ik', hand='w', rig='grip', gear=lambda g: (post_front(g), loop(g, 'shin', .84, .05), g.box([g.at('ankleR')[0], .03 * g.S, g.at('ankleR')[2] + .04], [.18, .06 * g.S, .32], WOOD)), camera=(1, .2, .35), **FK1)
def bench_band(g): c = g.pad(('shinR',), UP_, (.34, 1.25, .08), centre=V(0, 0, .22)); g.feet(c, c[2] - .42, c[2] + .42); g.stretch(lambda i: g.at('kneeR', i) + V(0, .02, .02), lambda i: g.sole('L', i, .0, .02), .025)
ex('Banded Bench Kickback', 'g h.6', [dict(hfL=82, kbL=100), dict(hfL=-10, kbL=8)], 3.0, REP, {**QUAD, 'pin': (0, .496, 0), 'h': (.12, .44, .56), 'ha': 0, 'apL': 20}, gear=bench_band, **FOURS)
UPF = {'fyR': .42, 'fzR': -.30, 'fpR': 70, 'knR': (.05, -1, .25)}
lc = {**S0, **HIPS}; up_r = {**lc, **UPF, 'drop': .006, 'lean': 6}
ex('Alternate Leg Curl (Single Leg)', 'h ca.3 g.3', [lc, up_r, mirror(up_r)], 4.4, ALT, {**ON, 'fw': .055}, root='high', stepping=True, lift=0, camera=(1, .2, .35))

# --- calves
calf('Standing Calf Raise'); calf('Dumbbell Calf Raise', base=HANG, prop='dumbbell', held='LR')
calf('Barbell Standing Calf Raise', base=back_bar(), prop='bar-heavy', arm='bar', barf='back', root='high')

# --- barbell combinations
def bb(u=.03, z=.10): return dict(u=(u, -1, z), el=(0, 0, -1), eb=8, tw=2)
hinge = dict(drop=.21, lean=62, nod=-6, **bb(.03, -.02)); stood = dict(drop=.004, lean=0, **bb(.04, .14)); curled = dict(drop=.004, lean=0, u=(.04, -1, .16), el=(0, 0, -1), eb=128, tw=2)
ex('Barbell Deadlift To Curl', 'bi g.8 h.8 lb.6 fa.5', [hinge, stood, curled, stood], 5.6, [(0, 0), (.04, 0), (.30, 1), (.36, 1), (.54, 2), (.60, 2), (.74, 3), (.96, 0), (1, 0)], {**FT, 'fw': .078}, prop='bar', rig='grip', load=.4, camera=(1, .22, .7))
seq('Barbell Deadlift To Press', 'g q.8 h.8 fd.8 tr.6 tp.6 lb.5', [(0, FLOOR_), (.13, KNEE), (.24, TALL), (.34, catch(.05, 4)), (.43, RACK), (.53, PRESSM), (.63, OH), (.70, OH), (.79, RACK), (.86, LOWR), (.91, TALL), (.96, KNEE)], 7.6, CB, **OL)
GMB = dict(bar=(.02, -.005), el=(.6, -1, -.1))
ex('Barbell Good Morning To Behind Neck Shoulder Press', 'h g.8 lb.8 fd.7 sd.6 tr.6', [{**UP, **GMB}, dict(drop=.045, lean=68, **GMB), {**UP, **GMB}, dict(drop=.004, lean=2, bar=(.62, .02), el=(1, -.4, .1), sh=(-.004, .03, 0))], 6.4,
    [(0, 0), (.04, 0), (.28, 1), (.32, 1), (.52, 2), (.72, 3), (.78, 3), (.97, 0), (1, 0)], {**FT, 'th': (-1, 0, 0), 'gw': .215}, prop='bar', arm='bar', barf='back2', rig='overhead', load=.3, camera=(1, .22, .75))
FRK = front_bar(); R_ = dict(bar=(0, 0), el=(.22, -1, .3)); P_ = dict(bar=(.585, -.13), el=(1, -.3, .3))
def lunge_press(name, step):
    l = {**step, **R_}; st = {**S0, **R_}; pr = {**S0, **P_}
    ex(name, 'q g.9 fd.8 tr.6 h.4 co.4', [st, l, st, pr, st, mirror(spread_(l)), st, pr], 9.0, [(0, 0), (.02, 0), (.13, 1), (.17, 1), (.27, 2), (.37, 3), (.41, 3), (.50, 4), (.52, 4), (.63, 5), (.67, 5), (.77, 6), (.87, 7), (.91, 7), (.98, 0), (1, 0)], {**ON, 'gw': .138, 'th': FRK['th']}, prop='bar', arm='bar', barf='front', rig='overhead', load=.4, **STEP)
spread_ = dict
lunge_press('Barbell Lunge To Press', fwd()); lunge_press('Barbell Reverse Lunge Press', back())
ex('Standing Barbell Overhead Extension', 'tr', [dict(eb=112), dict(eb=10)], 3.2, REP, {**SW, 'lean': 0, 'u': (.0, 1, .16), 'el': (.05, .3, 1), 'tw': 172, 'nod': 4}, prop='bar-light', rig='overhead', camera=(1, .24, .6))


# --- trap bar and T-bar
TB_ = dict(fw=.070, fo=6, gw=.3175, th=(0, 0, 1), el=(.5, 0, -1), bz=.03)
ex('Hex Bar Deadlift To Shrug', 'q g.95 h.6 tp.9 lb.5 fa.4', [dict(drop=.20, lean=40, nod=-6), dict(drop=.004, lean=0), dict(drop=.004, lean=0, sh=(-.006, .062, -.012))], 4.8, [(0, 0), (.04, 0), (.32, 1), (.40, 1), (.52, 2), (.60, 2), (.70, 1), (.96, 0), (1, 0)], TB_, prop='trapbar', arm='hang', free=True, load=.7, fit={0: ('hands', .411)}, real=('gw',))
def tb(lean, drop, h): return dict(lean=lean, drop=drop, h=h, th=NT(lean))
T0, T1 = tb(52, .17, (-.12, -.56, .03)), tb(0, .004, (-.12, -.56, .08))
T2, T3 = tb(50, .085, (-.12, -.565, .02)), tb(50, .085, (-.12, -.36, -.14))
ex('T-bar Deadlift To Row', 'g h.8 la.9 ub.9 lb.6 bi.5', [T0, T1, T2, T3, T2, T1], 7.0, [0, .18, .36, .52, .68, .84], dict(fw=.115, fo=14, kn=(.3, 0, 1), el=(.4, -.1, -1), nod=-8), arm='ik', flow=True, load=.35, rig='grip', gear=vgrip((0, .06, -1.25)), camera=(1, .22, .75))

# --- landmine
def ls(drop, lean, h): return dict(drop=drop, lean=lean, h=h)
ex('Landmine Squat To Press', 'q g.8 fd.8 ch.5 tr.6 co.4', [ls(.22, 12, (-.14, -.17, .12)), ls(.004, 4, (-.14, -.20, .42)), ls(.004, 15, (-.14, .15, .52))], 4.4, [(0, 0), (.05, 0), (.34, 1), (.40, 1), (.56, 2), (.64, 2), (.76, 1), (.96, 0), (1, 0)],
    {**FEET, 'th': (.2, 1, .3), 'el': (.6, -1, -.2)}, arm='ik', root='high', rig='grip', gear=landmine(z=2.7), camera=(1, .22, .8))

# --- dumbbells: curls, raises, presses
def bicep(u1=(.10, -1, .14), tw=4): return [dict(u=(.10, -1, .02), el=(.05, 0, -1), eb=9, tw=tw), dict(u=u1, el=(-.08, 0, -1), eb=130, tw=tw)]
ex('Biceps Isolation Curl', 'bi fa.5', bicep(), 3.2, REP, SW, prop='dumbbell', held='LR', rig='grip')
H0, H1 = bicep(tw=88); S_0, S_1 = bicep()
ex('Dumbbell Hammer To Biceps Curl', 'bi fa.7', [H0, H1, H0, S_0, S_1, S_0], 6.4, [0, .18, .36, .50, .68, .86], SW, prop='dumbbell', held='LR', rig='grip', flow=True)
WC = [dict(h=(-.135, -.50, .17)), dict(h=(-.135, -.34, .40)), dict(h=(-.135, -.07, .28)), dict(h=(-.135, -.34, .40))]
ex('Dumbbell Waiter Curl', 'bi fa.4', WC, 3.4, [0, .26, .5, .76], {**SW, 'th': (0, 1, .1), 'el': (.35, -1, -.5)}, prop='goblet-dumbbell', arm='ik', flow=True)
ex('Dumb Waiter Dumbbell', 'rd ub.5 bi.3', [dict(el=(.35, 0, -1)), dict(el=(-.85, 0, -.7))], 3.2, REP, {**SW, 'u': (.12, -1, .03), 'eb': 90, 'tw': 6}, prop='dumbbell', held='LR', rig='grip', camera=(.45, .35, 1))
raise_('Dumbbell Y-raise', 'tp sd.8 ub.7 fd.6', keys=[LA, dict(u=(.55, .80, .28), el=(.6, -.3, -.6), eb=10, tw=94)], rig='overhead')
raise_('Hammer Raise Front', 'fd sd.4 bi.3 fa.4', dict(u=(.10, -1, .16), el=(.4, 0, -1), eb=10, tw=88), dict(u=(.02, .02, 1), el=(.05, -1, -.1), eb=9, tw=88))
FA_ = dict(drop=.155, lean=60, nod=-6, u=(.12, -1, .06), el=(.4, 0, -1), eb=5, tw=95); ST2 = dict(drop=.004, lean=0, u=(.12, -1, .10), el=(.05, 0, -1), eb=9, tw=80); CU = dict(drop=.004, lean=0, u=(.10, -1, .16), el=(-.08, 0, -1), eb=130, tw=10)
ex('Dumbbell Deadlift To Biceps Curl', 'bi g.8 h.8 lb.6 fa.4', [FA_, ST2, CU, ST2], 5.6, [(0, 0), (.04, 0), (.30, 1), (.36, 1), (.54, 2), (.60, 2), (.74, 3), (.96, 0), (1, 0)], FT, prop='dumbbell', held='LR', rig='grip', load=.35, camera=(1, .22, .7))
alias('Dumbbell Farmer Carry Squat', 'Dumbbell Squat')
db_press('Dumbbell Hammer Press', 'ch tr.8 fd.6', th=(-.25, 1, 0), low=(.10, -.20, .10), el=(.35, -1, -.6))
db_press('Dumbbell Incline Close Chest Press', 'ch.9 fd.8 tr.8', 30, th=(-.25, 1, 0), low=(-.07, -.10, .15), top=(-.09, *over(30, .06, .62)), el=(.5, -1, -.5))
# press, then curl, on the incline
N_ = (-.25, 1, 0); IC = dict(th=N_)
P0 = dict(h=(.02, *over(30, .02, .62)), el=(1, -.6, -.2), **IC); P1 = dict(h=(.11, -.10, .13), el=(.4, -1, -.5), **IC)
C0 = dict(h=(.09, *over(30, -.02, -.55)), el=(.2, 0, -1), th=(0, *over(30, 1, .2))); C1 = dict(h=(.09, *over(30, .20, -.14)), el=(.2, -.6, -1), th=(0, *over(30, -.2, 1)))
M0 = dict(h=(.16, *over(30, .45, -.30)), el=(.5, -.8, -.6), th=(0, *over(30, .5, 1)))
ex('Incline Hammer Press To Hammer Curl', 'ch fd.7 tr.6 bi.8 fa.5', [P0, P1, P0, P1, M0, C0, C1, C0, M0, P1], 9.0, [0, .10, .20, .30, .38, .48, .62, .76, .84, .91], lying(30), flow=True, prop='dumbbell', held='LR', arm='ik', rig='grip', gear=lambda g: g.bench(False), **LIE(30))
# kneeling: curl then press
K0 = dict(h=(.04, -.55, .04), el=(.2, 0, -1), th=(0, .2, 1)); K1 = dict(h=(.04, -.10, .24), el=(.2, -1, -.1), th=(0, .8, -.5)); K2 = dict(h=(.05, .06, .17), el=(.15, -1, .5), th=(0, 0, -1)); K3 = dict(h=(-.01, .64, .0), el=(.7, -.4, .8), th=(0, 0, -1), sh=(-.004, .03, 0))
ex('Kneeling Hammer Curl To Hammer Shoulder Press', 'bi fd.9 sd.6 tr.7 fa.5', [K0, K1, K2, K3, K2, K1], 6.4, [0, .20, .34, .52, .70, .84], {**KN, 'lean': 0}, flow=True, prop='dumbbell', held='LR', arm='ik', rig='overhead', load=.15, gear=lambda g: g.mat(-.6, .45), camera=(.9, .22, 1), **KNEEL)

AR = [dict(hL=(-.03, .02, .20), thL=(1, .1, .1), elL=(.25, -1, .2)), dict(hL=(.13, .20, .10), thL=(.1, .1, -1), elL=(.8, -1, .4)), dict(hL=(-.01, .64, -.01), thL=(-1, 0, -.15), elL=(1, -.4, .3), sh=(-.004, .03, 0))]
ex('Kneeling Single Arm Arnold Shoulder Press', 'fd sd.7 tr.7 co.4 ob.3', [AR[0], AR[1], AR[2], AR[1]], 3.8, [0, .22, .48, .76], {**KN, 'lean': 0, **REST}, flow=True, prop='dumbbell', held='L', armL='ik', rig='overhead', load=.15, gear=lambda g: g.mat(-.6, .45), camera=(.7, .22, 1), **KNEEL)
alias('Standing Single Arm Overhead Extension', 'Single-Arm Tricep Extension')

# --- on one leg
def behind(k='L'): return {f'fy{k}': .30, f'fz{k}': -.30, f'fp{k}': 70, f'kn{k}': (.05, -1, .25)}
ONE_LEG = {**ON, 'fw': .055, **behind()}
db = dict(prop='dumbbell', arm='ik', rig='overhead', load=.15, root='high', lift=0, stepping=True, camera=(.9, .22, 1))
ex('Single Leg Dumbbell Shoulder Press', 'fd sd.7 tr.7 co.5 g.3', [{**DBO[0], 'drop': .006}, {**DBO[1], 'drop': .006}], 3.2, REP, {**ONE_LEG, 'th': (-1, 0, 0)}, held='LR', **db)
ex('Single Leg & Arm Dumbbell Shoulder Press', 'fd sd.7 tr.7 co.6 ob.5', [{**k, 'drop': .006} for k in onearm(DBO)], 3.2, REP, {**ONE_LEG, **REST, 'th': (-1, 0, 0)}, held='L', **{**db, 'arm': 'fk', 'armL': 'ik'})
sq0, sq1 = onearm(DBO)
ex('Dumbbell Single Leg & Arm Squat Press', 'q g.8 fd.7 tr.6 co.6', [{**sq0, 'drop': .012, 'lean': 2}, {**sq0, 'drop': .13, 'lean': 24}, {**sq1, 'drop': .012, 'lean': 0}], 4.4, [(0, 0), (.05, 0), (.34, 1), (.40, 1), (.58, 0), (.72, 2), (.80, 2), (.96, 0), (1, 0)], {**ONE_LEG, **REST, 'th': (-1, 0, 0)}, held='L', **{**db, 'arm': 'fk', 'armL': 'ik'})
def deadrow(name, arms, stand_, hinge_, row0, row1, held):
    st = dict(drop=.006, lean=2, hf=6, kb=62, ap=6, **stand_); hg = dict(drop=.045, lean=72, hf=-70, kb=10, ap=20, pside=0, **hinge_)
    ex(name, 'h g.9 sd.6 tp.7 lb.5 co.5', [st, hg, st, {**st, **row1}], 6.4, [(0, 0), (.04, 0), (.30, 1), (.36, 1), (.60, 2), (.74, 3), (.80, 3), (.96, 0), (1, 0)], {'fwR': .018, 'foR': 3, 'knR': (.05, 0, 1), **arms}, prop='dumbbell', held=held, rig='grip', load=.25, **SL, camera=(1, .22, .6))
deadrow('Dumbbell Single Leg Deadlift To Upright Row', D, dict(u=(.10, -1, .20), el=(1, 0, -.15), eb=10, tw=100), dict(u=(.10, -1, -.16), el=(.4, 0, -1), eb=5, tw=168), UA, dict(u=(.96, .10, .22), el=(.10, 1, -.05), eb=122, tw=92), 'LR')
deadrow('Dumbbell Single Leg & Arm Deadlift To Upright Row', REST, dict(uL=(.06, -1, .20), elL=(1, 0, -.15), ebL=10, twL=100), dict(uL=(.08, -1, -.14), elL=(.4, 0, -1), ebL=5, twL=168), None, dict(uL=(.96, .10, .22), elL=(.10, 1, -.05), ebL=118, twL=92), 'L')


# --- on a Bosu ball
BH = .18; BY = BH / 1.82
def bosu(g): g.move(2, .64, .64, BLUE, lambda i: V(0, -BH * g.S, .02), lambda i: V(0, BH * g.S, .02)); g.tube([0, 0, .02], [0, .03, .02], .33, DARK)
BOS = {**FT, 'fw': .058, 'fy': BH}
def on_bosu(k): return {**k, 'drop': k['drop'] - BY}
B0, B1, B2 = on_bosu(FA_), on_bosu(ST2), on_bosu(CU)
RK = dict(drop=.004 - BY, lean=0, u=(.20, -.62, .80), el=(.2, -1, .1), eb=141, tw=92); PR = dict(drop=.004 - BY, lean=0, u=(.12, 1, .10), el=(1, 0, .3), eb=8, tw=100, sh=(-.004, .03, 0))
ex('Bosu Ball Dumbbell Deadlift To Curl Press', 'g bi.8 fd.8 h.7 tr.5 co.6', [B0, B1, B2, RK, PR, RK, B1], 8.0, [(0, 0), (.03, 0), (.20, 1), (.34, 2), (.46, 3), (.58, 4), (.62, 4), (.74, 5), (.84, 6), (.97, 0), (1, 0)], BOS, prop='dumbbell', held='LR', rig='overhead', load=.25, gear=bosu, camera=(.9, .22, 1))
ex('Bosu Ball Dumbbell Deadlift To Lateral Raises', 'g sd.8 h.7 lb.5 co.6 tp.4', [B0, {**B1, **LA}, {**B1, **LB}, {**B1, **LA}], 6.0, [(0, 0), (.04, 0), (.30, 1), (.36, 1), (.54, 2), (.62, 2), (.76, 3), (.96, 0), (1, 0)], BOS, prop='dumbbell', held='LR', rig='grip', load=.25, gear=bosu, camera=(.9, .22, 1))
ex('Sumo Kettlebell Single Arm Upright Row', 'sd tp.9 fd.5 bi.3 q.4 ad.4', [dict(uL=(.02, -1, .18), elL=(1, 0, -.15), ebL=10, twL=92), dict(uL=(.96, .10, .22), elL=(.10, 1, -.05), ebL=118, twL=92)], 3.2, REP, {'fw': .19, 'fo': 32, 'kn': (.62, 0, 1), 'drop': .10, 'lean': 8, **REST}, prop='kettlebell', held='L', rig='grip', camera=(.7, .22, 1))

# --- lunges
def curl_lunge():
    a = dict(u=(.10, -1, .02), el=(.05, 0, -1), eb=12, tw=4); b = dict(u=(.10, -1, .12), el=(-.08, 0, -1), eb=128, tw=4)
    ex('Lunges Alternate Biceps Curl', 'q g.9 bi.6 h.4 ad.4', alt({**S0, **a}, {**fwd(), **b}), 5.6, ALT, ON, **STEP)
curl_lunge()
def slider(g): g.move(0, .22, .22, DARK, lambda i: g.sole('L', i, -.004, .02) * V(1, 0, 1), lambda i: g.sole('L', i, -.004, .02) * V(1, 0, 1) + V(0, .013, 0))
ex('Reverse Lunges Slider Lateral Raise', 'q g.9 sd.7 h.4 co.4', [{**S0, **LA}, {**back(), **LB}], 4.0, (.05, .46, .54, .95), {**ON, 'fw': .065, 'fyL': .012}, rig='grip', gear=slider, root='high', lift=0, stepping=True, camera=(.9, .22, .9))

# --- cables with one hand
def high_curl(g):
    p = g.side_tower(-1.05, 1.62, g.at('shoulderL')[2]); g.cable(p, g.d_handle('L', p))
ex('Single Arm High Cable Curl', 'bi fa.4', [dict(ebL=12), dict(ebL=122)], 3.2, REP, {**SW, **REST, 'uL': (1, -.04, .12), 'elL': (0, -1, -.1), 'twL': 4}, rig='grip', gear=high_curl, camera=(.45, .22, 1))
def conc(g): p = g.tower(.90, .18, x=-.10, back=1); g.cable(p, g.d_handle('L', p))
ex('Standing Cable Concentration Curls', 'bi fa.4', [dict(ebL=12), dict(ebL=122)], 3.2, REP, {'fw': .15, 'fo': 18, 'kn': (.4, 0, 1), 'drop': .11, 'lean': 40, 'twist': 5, 'uL': (-.10, -1, .12), 'elL': (0, 0, -1), 'twL': 6, 'uR': (.10, -1, .45), 'elR': (.8, 0, -.8), 'ebR': 40, 'twR': 90}, rig='grip', gear=conc, camera=(-.6, .24, 1))
push('Supinated Triceps Extension (one Arm)', None, lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.tower(.56, 1.98, x=-.2, back=1)), keys=[dict(ebL=108, uL=(.04, -1, .10), twL=6), dict(ebL=8, uL=(.04, -1, .10), twL=6)], base={**REST, 'tw': 6})

# --- floor and ball
def press_bridge(name, t0, t1, hold_=False):
    lo = dict(h=(.22, .25, .10), el=(1, -.4, .2)); hi = dict(h=(.02, .62, .02), el=(1, -.2, .2))
    def k(t, a): return {'lean': -90 - t, 'bend': .22 * t, 'nod': 5 + .6 * t, **a}
    ex(name, 'ch g.8 tr.7 fd.5 h.5 co.4', [k(t0, hi), k(t1, lo), k(t1, hi)], 4.6, [(0, 0), (.05, 0), (.34, 1), (.40, 1), (.64, 2), (.72, 2), (.96, 0), (1, 0)], {**BRIDGE, 'th': (-1, 0, 0)}, prop='dumbbell', held='LR', arm='ik', rig='grip', gear=lambda g: g.mat(-1.5, .2), root='pin', at='back', axes=(0, 1, 1), camera=(1, .22, .5))
press_bridge('Dumbbell Glute Bridge Chest Press', 26, 26)
def kpo(t, h): return {'lean': -90 - t, 'bend': .22 * t, 'nod': 5 + .6 * t, 'h': h}
OVR, BHD, HIP_ = (-.135, .60, .04), (-.135, .12, -.56), (-.135, .60, .04)
ex('Kettlebell Pullover To Glute Raise', 'g la.9 h.6 ch.5 co.5', [kpo(-4, OVR), kpo(-4, BHD), kpo(-4, OVR), kpo(27, HIP_)], 6.0, [(0, 0), (.04, 0), (.26, 1), (.32, 1), (.52, 2), (.72, 3), (.80, 3), (.97, 0), (1, 0)], {**BRIDGE, 'th': (-1, 0, 0), 'el': (1, .2, -.2)}, prop='goblet-kettlebell', arm='ik', rig='grip', gear=lambda g: g.mat(-1.9, .2), root='pin', at='back', axes=(0, 1, 1), camera=(1, .22, .5))
# upper back on a ball
def ball_at(z, top): return lambda g: g.move(2, .56, top * g.S, BLUE, lambda i: V(0, 0, z), lambda i: V(0, top * g.S, z))
def on_ball(a, hip_y=None):
    """The shoulders rest at one place on the ball, the trunk slopes a degrees up towards the head."""
    r = np.radians(a); return dict(lean=-90 + a, hip=(0, .56 - .50 * np.sin(r), -.86 + .50 * np.cos(r)), nod=10)
BALLK = dict(fw=.14, fo=14, kn=(.3, .8, .8), th=(-1, 0, 0), bend=-3)
def ball_press(name, m, a, keys=None, sec=3.4, times=(.05, .47, .52, .93), **kw):
    low = dict(h=(.235, *over(a, .12, .11)), el=(.8, -.6, -.6)); top = dict(h=(.02, *over(a, .02, .64)), el=(1, -.6, -.2))
    if a > 0: low = dict(h=(.235, -.09, .11), el=(.8, -.6, -.6))
    ex(name, m, keys(low, top) if keys else [top, low], sec, times, {**BALLK, **on_ball(a), 'fz': .03 if a < 20 else -.02}, prop='dumbbell', held='LR', arm='ik', rig='grip', gear=ball_at(-.80, .41 if a < 20 else .38), **LIE())
ball_press('Ball Chest Press', 'ch fd.6 tr.6 co.4', 0); ball_press('Ball Incline Chest Press', 'ch.9 fd.8 tr.6 co.4', 30)
ball_press('Ball Dumbbell Press Glute Bridge', 'g ch.9 tr.6 h.6 co.6 fd.5', 0, sec=5.6, times=[(0, 0), (.05, 0), (.26, 1), (.32, 1), (.54, 2), (.74, 3), (.80, 3), (.96, 0), (1, 0)],
    keys=lambda lo, hi: [{**hi, **on_ball(24)}, {**hi, **on_ball(0)}, {**lo, **on_ball(0)}, {**hi, **on_ball(0)}])

# --- the rest
ex('Kneeling Quad Extension', 'q hf.5 co.5', [dict(lean=0, kb=90), dict(lean=-34, kb=124)], 4.4, LOWER, {'pin': (0, .085, 0), 'hf': 0, 'ha': 3, 'ap': 62, 'floor': .02, 'u': (.10, -.15, 1), 'el': (1, -.5, 0), 'eb': 10, 'tw': 180}, root='pin', at='knees', leg='fk', gear=lambda g: g.mat(-.65, .35), camera=(1, .2, .45))
ex('Reach To W', 'ub rd.8 tp.7 sd.4', [dict(u=(.30, 1, .06), el=(1, -.2, .2), eb=8, tw=96), dict(u=(.85, -.50, -.10), el=(.1, -1, .15), eb=128, tw=92, sh=(-.008, -.01, -.02))], 3.6, REP, SW, rig='overhead', camera=(.35, .2, 1))
SV = lambda y, z: dict(h=(-.163, y, z))
ex('Svend Press Chest', 'ch fd.6 tr.4', [SV(-.17, .20), SV(-.11, .53)], 3.0, REP, {**SW, 'th': (0, .7, 1), 'el': (1, -.6, -.2)}, arm='ik', rig='palm', camera=(.9, .22, .8))
alias('Trx Band With Glute Raise Curl', 'Suspension Hamstring Curl')
PRESS_ = (.05, .47, .52, .93)
def lap_press(name):
    lo = dict(h=(.22, .25, .10), el=(1, -.4, .2)); hi = dict(h=(.02, .62, .02), el=(1, -.2, .2))
    k = {'lean': -117, 'bend': 5.9, 'nod': 21, 'hfR': 118, 'kbR': 6}
    ex(name, 'g ch.8 h.6 tr.6 co.6 fd.4', [{**k, **hi}, {**k, **lo}], 3.4, PRESS_, {**BRIDGE, 'th': (-1, 0, 0), 'fwR': .03}, prop='dumbbell', held='LR', arm='ik', rig='grip', gear=lambda g: g.mat(-1.5, .2), legR='fk', lf='w', root='pin', at='back', axes=(0, 1, 1), camera=(1, .22, .5))
lap_press('Single Leg Glute Raise Holds With Dumbbell Chest Press')
