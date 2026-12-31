"""Fit Factory additions, batch D: stretches, yoga holds, jumps, drills and crunches."""
from lib import *
import numpy as np
from sets.a_squat import UP_
from sets.e_glutes import STANDR, FK1
from sets.i_raise import SW, landmine
from sets.m_core import matf, floor, FEET, LEGF, bk, OVER
from sets.n_power import seq, jump, SD, LO_, MID_, LN, fly, JB, JM_, STAND as BSTAND, sq, AIR, PL, LOWP, UPJ, TAKE, LAND, BU, BK, BM, box_
from sets.q_mobility import SLOW, CAM, HK, HKM, LYB, LYW, CROOK, PRO, PRW, QB, QW, wall
from sets.r_cardio import cycle, gait, both, foot, track, on_deck, run, GB, WB, WALK, WALKM, RUNM, ropes, sin, cos, soft
from gear import FRAME, STEEL, PAD, DARK, RUBBER, WOOD, BAND, STRAP, BLUE
HOLDS = [(0, 0), (.06, 0), (.34, 1), (.70, 1), (.94, 0), (1, 0)]
STILL = [(0, 0), (.5, 1), (1, 0)]
def mat(z0=-1.3, z1=1.0): return matf(z0, z1)

# --- ab wheel, kneeling: hands on the wheel's axle, the wheel rolls on the floor
def wheel(g):
    mid = lambda i: (g.grip('L', i) + g.grip('R', i)) / 2
    g.move(0, .19, .19, RUBBER, lambda i: mid(i) - V(.030, 0, 0), lambda i: mid(i) + V(.030, 0, 0))
    g.move(0, .08, .08, BLUE, lambda i: mid(i) - V(.036, 0, 0), lambda i: mid(i) + V(.036, 0, 0))
    g.move(0, .028, .028, STEEL, lambda i: g.grip('L', i) - V(.05, 0, 0), lambda i: g.grip('R', i) + V(.05, 0, 0))
    g.mat(-.8, 1.5)
AW = dict(pin=(0, .056, 0), kb=102, ha=3, ap=60, fl=1, th=(-1, 0, 0), el=(.5, .2, -1), nod=-12)
ex('Ab Wheel Rollout', 'co la.6 tr.3 fd.5 hf.3', [dict(lean=62, hf=12, bend=16, hw=(.105, .095, .36)), dict(lean=80, hf=-52, bend=6, kb=40, hw=(.105, .095, 1.02))], 4.2, REP, AW,
   root='pin', at='knees', leg='fk', lf='w', arm='mix', rig='grip', gear=wheel, camera=(1, .22, .4), fast=True)

# --- jumps
def ladder(g):
    for x in (-.24, .24): g.box([x, .004, 0], [.035, .008, 1.7], 0xE0B13C, .003)
    for z in (-.8, -.4, .0, .4, .8): g.box([0, .004, z], [.50, .007, .035], 0xE0B13C, .003)
def inout(narrow, wide, d): return [(0, dict(fw=narrow, drop=.045, fp=4, lean=14)), (.25, dict(fw=(narrow + wide) / 2, drop=-.052, fy=.07, fp=24, lean=12)), (.5, dict(fw=wide, drop=d, fp=2, lean=30)), (.75, dict(fw=(narrow + wide) / 2, drop=-.052, fy=.07, fp=24, lean=12))]
IO = dict(u=(.20, -.55, .80), eb=90, tw=75, el=(.5, -.5, -.6), fo=14, kn=(.3, 0, 1))
jump('Agility Ladder Squat Jump In Out', inout(.05, .19, .17), 1.5, JM_ + ' ad.4', IO, gear=ladder, camera=(.7, .35, 1))
jump('In & Out Jump', inout(.045, .175, .14), 1.3, JM_ + ' ad.4 ab.4', IO, camera=(.5, .2, 1))
def bench_z(z, h=.45): return lambda g: (g.box([0, h * g.S - .035, z], [1.15, .07, .34], PAD, .025), [g.beam([s * .46, 0, z], [s * .46, h * g.S - .06, z], .06) for s in (-1, 1)])
def boxjump(name, BX, gear, sec=4.4, m=JM_, base={}, **kw):
    top = lambda **k: {'fy': BX, 'fz': .60, 'hip': (0, 0, .60), **k}
    jump(name, [(0, SD), (.07, SD), (.21, LO_), (.285, {**MID_, 'hip': (0, 0, .08)}), (.355, dict(drop=-.40 / 1.82, fy=BX + .16, fz=.34, fp=18, lean=16, u=(.18, .1, 1), eb=30, hip=(0, 0, .34), kn=(.15, .4, 1))), (.43, top(drop=.13 - BX / 1.82, lean=30, u=(.2, -.5, 1), eb=30)), (.56, top(drop=.006 - BX / 1.82, u=(.2, -1, .05))), (.66, top(drop=.006 - BX / 1.82, u=(.2, -1, .05))), (.745, {'fzL': .28, 'fyL': BX * .95, 'fpL': 10, 'fzR': .60, 'fyR': BX, 'hip': (0, 0, .46), 'drop': .02 - BX / 1.82, 'lean': 6, 'u': (.28, -1, .1)}), (.83, {'fzL': .0, 'fyL': 0, 'fpL': 10, 'fzR': .56, 'fyR': BX, 'fpR': 22, 'hip': (0, 0, .08), 'drop': .03, 'lean': 10, 'u': (.28, -1, .1)}), (.92, {'fzR': .14, 'fyR': .16, 'fpR': 24, 'hip': (0, 0, .01), 'drop': .01, 'u': (.22, -1, .05)})], sec, m, base, root='high', gear=gear, camera=(1, .16, .55), **kw)
boxjump('Bench Jump', .45, bench_z(.66))
# single leg: the left foot stays tucked behind, the right one does all the work
def one_leg(BX=.30):
    top = lambda **k: {'fyR': BX, 'fzR': .56, 'hip': (0, 0, .56), **k}
    return [(0, dict(drop=.012, lean=4)), (.14, dict(drop=.11, lean=30, u=(.24, -.8, -.62))), (.22, dict(drop=-.016, lean=8, fpR=30, hip=(0, 0, .08), u=(.2, -1, .3))), (.31, dict(drop=-.38 / 1.82, fyR=BX + .12, fzR=.32, fpR=16, hip=(0, 0, .30), lean=16, u=(.18, .1, 1))), (.40, top(drop=.11 - BX / 1.82, lean=28, u=(.2, -.5, 1))), (.54, top(drop=.01 - BX / 1.82, u=(.2, -1, .05))), (.66, top(drop=.01 - BX / 1.82, u=(.2, -1, .05))), (.76, dict(drop=-.30 / 1.82, fyR=BX + .02, fzR=.34, fpR=20, hip=(0, 0, .28), lean=10, u=(.3, -.6, .6))), (.85, dict(drop=.08, fzR=.0, hip=(0, 0, 0), lean=22, u=(.24, -.6, .7)))]
jump('Single Leg Box Jump', one_leg(), 3.8, 'q g.9 ca.8 ab.5', dict(fwR=.028, hfL=6, kbL=95, apL=14, eb=30), root='high', legL='fk', lf='w', stand='R', gear=box_(.30, .62, .50), camera=(1, .16, .55))
DB_ = .32
jump('Depth Jump', [(0, dict(fy=DB_, fz=-.55, hip=(0, 0, -.55), drop=.006 - DB_ / 1.82)), (.12, dict(fy=DB_, fz=-.55, hip=(0, 0, -.52), drop=.02 - DB_ / 1.82)), (.19, dict(fzR=-.22, fyR=DB_ * .9, fzL=-.55, fyL=DB_, hip=(0, 0, -.34), drop=.04 - DB_ / 1.82, lean=10, u=(.24, -.8, .3))), (.27, dict(fz=.0, fy=.02, fp=18, hip=(0, 0, -.06), drop=-.01, lean=10, u=(.24, -.9, -.4))), (.34, {**LO_, 'fz': 0, 'hip': (0, 0, 0)}), (.42, {**MID_, 'fz': 0}), (.52, fly(.30, u=(.24, .9, .9), eb=20, fz=0)), (.62, {**LN, 'fz': 0, 'drop': .05, 'lean': 12, 'fp': 10}), (.70, {**LN, 'fz': 0}), (.80, dict(fz=0, drop=.01, u=(.2, -1, .05))), (.88, dict(fzL=-.30, fyL=DB_ + .06, fzR=.0, hip=(0, 0, -.16), drop=.01 - .10, lean=8)), (.94, dict(fzL=-.55, fyL=DB_, fzR=-.30, fyR=DB_ * .7, hip=(0, 0, -.44), drop=.02 - DB_ / 1.82, lean=10))], 5.0, JM_ + ' h.4', root='high', gear=box_(DB_, -.66, .50), camera=(1, .16, .45))
SPL = dict(fzR=.30, fzL=-.34, fpR=0, fpL=44, knL=(.05, -.3, 1))
def splitj():
    low = dict(SPL, drop=.19, lean=12, uL=(.2, -.6, .8), uR=(.2, -.8, -.6)); air = dict(fz=-.02, drop=-.11, fy=.17, fp=28, lean=4, u=(.2, -1, .1))
    return [(0, low), (.14, dict(SPL, drop=.07, lean=8, fpR=12, u=(.2, -1, .2))), (.25, air), (.40, mirror(dict(SPL, drop=.11, lean=10, u=(.2, -1, .2)))), (.50, mirror(low)), (.64, mirror(dict(SPL, drop=.07, lean=8, fpR=12, u=(.2, -1, .2)))), (.75, air), (.90, dict(SPL, drop=.11, lean=10, u=(.2, -1, .2)))]
jump('Split Squat Jump', splitj(), 2.4, 'q g.9 h.5 ca.6 hf.4', dict(eb=80, kn=(.08, 0, 1), fw=.05))
jump('Dumbbell Jump Squat', [(0, dict(drop=.19, lean=36)), (.26, MID_), (.42, fly(.20)), (.58, {**LN, 'drop': .05, 'lean': 10, 'fp': 12})], 2.1, 'q g.9 ca.7 h.4 fa.3', dict(u=(.24, -1, .05), eb=10, tw=80), prop='dumbbell', held='LR', load=.2)
def shin_loop(r=.085):
    def g_(g):
        a = lambda i, k, d: g.at('ankle' + k, i) * .72 + g.at('knee' + k, i) * .28 + V(0, 0, d)
        for d in (-r, r): g.move(0, .022, .022, 0xC2553F, lambda i, d=d: a(i, 'L', d), lambda i, d=d: a(i, 'R', d))
        for s, k in ((-1, 'L'), (1, 'R')): g.move(0, .022, .022, 0xC2553F, lambda i, k=k, s=s: a(i, k, -r) + V(s * .05, 0, 0), lambda i, k=k, s=s: a(i, k, r) + V(s * .05, 0, 0))
    return g_
JJ = dict(eb=10, tw=90, el=(.2, -.2, -1))
jack = [dict(fw=.045, u=(.16, -1, .05), drop=.012, fp=4), dict(fw=.12, u=(1, -.05, .10), drop=-.064, fy=.06, fp=26), dict(fw=.165, u=(.24, 1, .05), drop=.028, fp=8)]
jump('Jumping Jack With Resistance Band', [(0, jack[0]), (.25, jack[1]), (.5, jack[2]), (.75, jack[1])], 1.3, 'ca sd.8 ab.9 q.6', JJ, gear=shin_loop(), camera=(.4, .16, 1))
def knee_up(k): o = 'R' if k == 'L' else 'L'; return {'fw': .045, 'drop': .012, f'fz{k}': .22, f'fy{k}': .50, f'fp{k}': 20, f'kn{k}': (.08, .3, 1), f'fp{o}': 14, 'u': (.3, -.3, 1), 'eb': 30}
hop = dict(fw=.045, u=(.3, -.7, .5), drop=-.03, fy=.05, fp=26)
jump('Jumping Jack With High Knee', [(0, jack[0]), (.09, jack[1]), (.17, jack[2]), (.25, jack[1]), (.34, jack[0]), (.42, knee_up('L')), (.50, hop), (.58, jack[1]), (.67, jack[2]), (.75, jack[1]), (.84, jack[0]), (.92, knee_up('R'))], 3.6, 'ca sd.7 ab.5 q.7 hf.7 co.4', JJ, camera=(.5, .16, 1))
def step_low(g): g.box([0, .06 * g.S, 0], [.34, .12 * g.S, .42], WOOD, .015); shin_loop()(g)
jump('Resistance Band Stepper In Out Jump', [(0, dict(fw=.05, fy=.12, drop=.05 - .12 / 1.82, lean=18)), (.25, dict(fw=.10, fy=.20, drop=-.04 - .12 / 1.82, fp=22, lean=12)), (.5, dict(fw=.155, fy=0, drop=.12, lean=28)), (.75, dict(fw=.10, fy=.20, drop=-.04 - .12 / 1.82, fp=22, lean=12))], 1.5, JM_ + ' ab.6', dict(IO, fo=8), root='high', gear=step_low, camera=(.6, .3, 1))
# burpees with a jump at the end
FLOORPART = [(0, BSTAND), (.10, sq()), (.17, AIR), (.23, PL), (.31, LOWP), (.39, PL), (.45, AIR), (.52, sq()), (.60, TAKE)]
tuck = dict(hip=(0, 1.34, .0), fy=.55, fz=.20, fp=14, lean=10, kn=(.15, .5, 1), h=(.06, -.30, .40), el=(1, -.2, .3), th=(-1, .1, 0))
seq('Burpee To Tuck Jump', BM + ' hf.5', FLOORPART + [(.68, {**UPJ, 'hip': (0, 1.05, -.02), 'fy': .03, 'fp': 32, 'lean': 4, 'h': (.05, .20, .40)}), (.77, tuck), (.85, {**UPJ, 'hip': (0, 1.08, -.02), 'fy': .03, 'fp': 30, 'h': (.06, -.2, .3)}), (.92, {**LAND, 'th': (-1, .1, 0)})], 5.0, BU, **BK)
Z_ = .55
seq('Burpee To Broad Jump', BM, FLOORPART + [(.67, {**UPJ, 'hip': (0, 1.02, .20), 'fy': .04, 'fz': .0, 'fp': 36, 'lean': 22, 'h': (.05, .0, .45)}), (.73, {**UPJ, 'hip': (0, 1.14, .30), 'fy': .24, 'fz': .34, 'fp': 6, 'lean': 16}), (.79, {**LAND, 'hip': (0, .80, .38), 'fz': Z_, 'fp': -4, 'th': (-1, .1, 0)}), (.87, {**BSTAND, 'hip': (0, .945, Z_ - .015)}), (.93, {**BSTAND, 'hip': (0, .93, .28), 'fzR': Z_, 'fzL': .14, 'fyL': .09, 'fpL': 20})], 6.0, BU, **BK)

# --- running in place, shuffles and walking
def jog(name, m, sec, lift, hf=None, kbmax=None, **kw):
    def f(p):
        def ft(q):
            a = max(0., np.sin(2 * np.pi * q)); return dict(fz=-.02 - kw.get('back', 0) * a, fy=lift * a, fp=36 * a, hf=0)
        a = lambda q: dict(u=(.20, -1, .12 + .5 * cos(q)), eb=90)
        return {**both({**ft(p), **a(p)}, {**ft(p + .5), **a(p + .5)}), 'drop': .030 + .012 * cos(2 * p + .5), 'lean': 7, 'twist': 4 * sin(p)}
    cycle(name, m, f, sec, base={**GB}, rig='palm')
jog('Place Jog', 'ca q.7 h.5 hf.5 g.4', .66, .17)
def kicks(p):
    def ft(q):
        a = max(0., np.sin(2 * np.pi * q)) ** 2; return dict(hf=-6 * a + 3, kb=8 + 128 * a, ap=34 * a ** 3 - 8 * a * (1 - a), ha=1.5)
    a = lambda q: dict(u=(.20, -1, .10 + .45 * cos(q)), eb=90)
    return {**both({**ft(p), **a(p)}, {**ft(p + .5), **a(p + .5)}), 'hip': (0, .969 + .012 * sin(p) ** 2, 0), 'lean': 6}
cycle('Butt Kick', 'h q.3 ca.7 g.4', kicks, 1.3, base=dict(el=(.35, 0, -1), tw=78), root='fix', leg='fk', lf='w', rig='palm', camera=(1, .14, .5))
def hkbk(p):
    s = (p * 2) % 1; a = max(0., np.sin(np.pi * s)) ** 1.0; knee = p < .5
    def leg(on, back):
        if not on: return dict(hf=2, kb=8, ap=6, ha=1.5)
        return dict(hf=-6 * a, kb=8 + 128 * a, ap=34 * a, ha=1.5) if back else dict(hf=2 + 88 * a, kb=8 + 92 * a, ap=18 * a, ha=1.5)
    q = (p * 4) % 2 < 1      # left, then right
    return {**both({**leg(q, not knee), 'u': (.2, -1, -.4 * a if q else .5 * a), 'eb': 90}, {**leg(not q, not knee), 'u': (.2, -1, -.4 * a if not q else .5 * a), 'eb': 90}), 'hip': (0, .945 + .02 * a, 0), 'lean': 5}
def marchk(p):
    j = int(p * 4) % 4; s = (p * 4) % 1; a = np.sin(np.pi * s) ** 2; left = j % 2 == 0; high = j < 2
    def leg(on):
        if not on: return dict(hf=2, kb=8, ap=-2, ha=1.5)
        return dict(hf=2 + 88 * a, kb=8 + 92 * a, ap=-4 * a, ha=1.5) if high else dict(hf=2 - 8 * a, kb=8 + 128 * a, ap=34 * a ** 3 - 2 - 8 * a * (1 - a), ha=1.5)
    arm = lambda on: dict(u=(.2, -1, -.45 * a if on else .55 * a), eb=90)
    return {**both({**leg(left), **arm(left)}, {**leg(not left), **arm(not left)}), 'hip': (0, .958 + .022 * a, 0), 'lean': 5}
cycle('High Knee Butt Kick', 'hf q.8 h.9 ca.7 co.4', marchk, 2.8, N=32, base=dict(el=(.35, 0, -1), tw=78), root='fix', leg='fk', lf='w', rig='palm', camera=(1, .14, .6))
def fast(p):
    ft = lambda q: dict(fy=.065 * max(0., np.sin(2 * np.pi * q)), fp=18 * max(0., np.sin(2 * np.pi * q)) + 8)
    a = lambda q: dict(u=(.20, -.85, .45 + .4 * cos(q)), eb=92)
    return {**both({**ft(p), **a(p)}, {**ft(p + .5), **a(p + .5)}), 'drop': .155 + .006 * cos(2 * p), 'lean': 38, 'nod': -18}
cycle('Fast Feet Sprint (low Stance)', 'q ca.9 g.8 h.6 co.4', fast, .38, N=12, base=dict(fw=.11, fo=10, kn=(.25, .1, 1), el=(.4, -.2, -1), tw=78), rig='palm', camera=(.8, .18, 1))
on_deck('Treadmill Walk', 1.15, 0, WALKM, **WALK)

# sideways: two quick steps each way. The trailing foot closes up but the feet never cross
def shuffle(W=.11, T=.36, low=.12, lift=.09, arms=None, hz=0.):
    N = [(0, -T, -W, W), (.125, -T / 2, -W, W + .12), (.25, 0, -W, W), (.375, T / 2, -W - .12, W), (.5, T, -W, W), (.625, T / 2, -W - .12, W), (.75, 0, -W, W), (.875, -T / 2, -W, W + .12)]
    steps = []
    for t, x, l, r in N:
        widel = r - l > 2 * W + .05
        k = dict(hip=(x, 0, hz), fwL=(x + l) * -1 / 1.82, fwR=(x + r) / 1.82, drop=low - (.012 if not widel else 0), lean=24, nod=-10, **(arms or {}))
        if widel: k['fyL' if x > 0 and t < .5 or x < 0 and t > .5 else 'fyR'] = 0
        steps.append((t, k))
    return steps
def shuffle2(T=.30, W=.20, low=.12, arms={}, lift=.07):
    """Feet at x = hip -/+ W/2. Out: the leading foot goes, then the trailing one follows."""
    def at(x, xl, xr, yl=0, yr=0, d=0): return dict(hip=(x, 0, 0), fwL=-xl / 1.82, fwR=xr / 1.82, fyL=yl, fyR=yr, fpL=8 + 120 * yl, fpR=8 + 120 * yr, drop=low + d, lean=24, nod=-12, **arms)
    w = W / 2; out = [at(-T, -T - w, -T + w), at(-T / 2 - .06, -T - w, w - .03, yr=lift, d=-.01), at(0, -w, w, yl=lift, d=-.012), at(T / 2 - .06, -w, T + w, yr=lift, d=-.01)]
    back = [at(T, T - w, T + w), at(T / 2 + .06, -w + .03, T + w, yl=lift, d=-.01), at(0, -w, w, yr=lift, d=-.012), at(-T / 2 + .06, -T - w, w, yl=lift, d=-.01)]
    return [(j / 8, k) for j, k in enumerate(out + back)]
SH = dict(kn=(.28, 0, 1), fo=8, u=(.30, -.8, .55), el=(.6, -.5, -.6), eb=95, tw=80)
def shuf(name, m, sec=2.0, base={}, **kw): seq(name, m, kw.pop('steps', None) or shuffle2(**kw.pop('sh', {})), sec, {**SH, **base}, **{'root': 'high', 'rig': 'palm', 'camera': (.25, .2, 1), **kw})
shuf('Lateral Sprint Shuffles', 'q g.9 ab.9 ad.6 ca.7', 1.7)
def vipr(g):
    mid = lambda i: (g.grip('L', i) + g.grip('R', i)) / 2; end = lambda i, s: mid(i) + V(s * .55, 0, 0)
    g.move(0, .11, .11, 0x2F6A4F, lambda i: end(i, -1), lambda i: end(i, 1))
    for s in (-1, 1): g.move(0, .125, .125, DARK, lambda i, s=s: end(i, s) - V(.03, 0, 0), lambda i, s=s: end(i, s) + V(.03, 0, 0))
shuf('Vipr Lateral Shuffle', 'q g.9 ab.8 ad.6 co.6 fa.4', 1.9, dict(h=(.02, -.34, .30), th=(-1, 0, 0), el=(.6, -.5, -.6)), arm='ik', rig='grip', gear=vipr)
def waved():
    out = []
    for j, (t, k) in enumerate(shuffle2(T=.22, W=.26, low=.12)):
        hd = lambda q: (.02, -.34 + .19 * cos(q), .42 + .05 * cos(q)); out.append((t, {**k, 'lean': 26, 'hL': hd(j / 2 + .5), 'hR': hd(j / 2)}))
    return out
shuf('Lateral Shuffle Battle Rope', 'fd sd.7 co.7 q.8 g.7 ab.7', 2.2, dict(th=(-.5, .2, 1), el=(.6, -1, -.3)), steps=waved(), arm='ik', rig='grip', gear=ropes, camera=(.5, .35, 1))
def over_box(h, w):
    """One foot on the box, the other beside it; hop over to the other side."""
    def side_(s): return dict(hip=(s * .20, 0, 0), fwL=(.34 - .20) / 1.82 if s < 0 else .02 / 1.82, fwR=.02 / 1.82 if s < 0 else (.34 - .20) / 1.82, fyL=0 if s < 0 else h, fyR=h if s < 0 else 0, drop=.10 - h / 1.82 * .45, lean=18, nod=-8)
    air = dict(hip=(0, 0, 0), fw=.085, fy=h + .08, fp=24, drop=-.05 - h / 1.82, lean=10)
    return [(0, side_(-1)), (.14, side_(-1)), (.25, air), (.40, side_(1)), (.64, side_(1)), (.75, air), (.90, side_(-1))]
def plat(h, w): return lambda g: g.box([0, h * g.S / 2, 0], [w, h * g.S, .42], WOOD, .015)
def latwalk(T=.30, low=.19, W=.34, arms={}):
    w = W / 2
    def at(x, xl, xr, yl=0, yr=0): return dict(hip=(x, 0, -.08), fwL=-xl / 1.82, fwR=xr / 1.82, fyL=yl, fyR=yr, drop=low, lean=26, nod=-12, **arms)
    out = [at(-T, -T - w, -T + w), at(-T + .08, -T - w, -T / 2 + w + .06, yr=.06), at(-T / 2, -T - w, w), at(-.08, -T / 2 - w, w, yl=.06), at(0, -w, w), at(.08, -w, T / 2 + w + .06, yr=.06), at(T / 2, -w, T + w), at(T - .08, T / 2 - w, T + w, yl=.06), at(T, T - w, T + w)]
    back = [out[j] for j in (7, 6, 5, 4, 3, 2, 1)]
    return [(j / 16, k) for j, k in enumerate(out + back)]
seq('Kettlebell Walking Lateral Squat', 'q g.9 ab.8 ad.6 co.4', latwalk(arms=dict(h=(-.130, -.14, .24), th=(.1, 1, .15), el=(.55, -1, -.1))), 5.6, dict(kn=(.3, 0, 1), fo=12), prop='goblet-kettlebell', arm='ik', af='c', root='high', camera=(.3, .2, 1))
# side lunges that travel: step wide, sit into it, bring the other foot in. Two one way, two back
def sidewalk(T=.50):
    a = dict(u=(.06, -.1, 1), el=(.9, -.5, 0), eb=20, tw=95)
    def at(x, xl, xr, d, lean, yl=0, yr=0): return dict(hip=(x, 0, -.10 if d > .1 else 0), fwL=-xl / 1.82, fwR=xr / 1.82, fyL=yl, fyR=yr, drop=d, lean=lean, **a)
    w = .11; stand = lambda x: at(x, x - w, x + w, .012, 2)
    def step(x0, s):
        x1 = x0 + s * T; lead = lambda xf, y: (x0 - w, xf, 0, y) if s > 0 else (xf, x0 + w, y, 0)
        l, r, yl, yr = lead(x0 + s * (T + w), 0); mid = lead(x0 + s * (T + w) * .7, .08)
        low = at(x0 + s * (T * .5 + .30), l, r, .19, 34)
        trail = (x0 + s * T / 2 - w, x1 + w, .07, 0) if s > 0 else (x1 - w, x0 + s * T / 2 + w, 0, .07)
        return [stand(x0), at(x0 + s * T * .35, mid[0], mid[1], .05, 14, mid[2], mid[3]), low, at(x0 + s * T * .75, *trail[:2], .05, 12, *trail[2:])]
    k = step(-T, 1) + step(0, 1) + step(T, -1) + step(0, -1); return [(j / len(k), v) for j, v in enumerate(k)]
seq('Lateral Walking Lunges', 'ad g.9 q.9 h.35', sidewalk(), 11.0, dict(kn=(.2, 0, 1), fo=8), root='high', rig='palm', camera=(.2, .2, 1))

# --- standing stretches and drills
ST = dict(root='high', rig='palm', camera=(.6, .16, 1))
CROSS_ = dict(hL=(-.34, -.05, .32), elL=(.3, -1, .2), thL=(0, 1, 0), hR=(-.06, -.16, .24), elR=(.6, -1, 0), thR=(-.3, 1, 0))
for n in ('Cross-body Shoulder Stretch', 'Shoulder Stretch', 'Shoulder Stretch Warm Up'):
    if n == 'Cross-body Shoulder Stretch':
        ex(n, 'rd sd.6 ub.4', [dict(), CROSS_, dict(), mirror(CROSS_)], 9.0, [(0, 0), (.04, 0), (.16, 1), (.40, 1), (.50, 2), (.54, 2), (.66, 3), (.90, 3), (1, 0)], {**SW, 'h': (.05, -.56, .06), 'el': (.4, 0, -1), 'th': (0, 0, 1)}, arm='ik', soft=True, **ST)
swing_open = dict(u=(1, .05, -.25), el=(0, -1, -.2), eb=10, tw=60, lean=-2)
ex('Crossbody Arm Swing', 'ch fd.6 rd.6 ub.5', [swing_open, dict(uL=(-.55, -.12, 1), uR=(-.55, .10, 1), elL=(.3, -1, 0), elR=(.3, -1, 0), eb=14, tw=100, lean=3), swing_open, dict(uL=(-.55, .10, 1), uR=(-.55, -.12, 1), elL=(.3, -1, 0), elR=(.3, -1, 0), eb=14, tw=100, lean=3)], 3.2, None, {**SW}, flow=True, **ST)
ex('Shoulder Car', 'sd fd.7 rd.7 ub.5 tp.4', [dict(uR=(.14, -1, .02), twR=80), dict(uR=(.08, -.05, 1), twR=85), dict(uR=(.14, 1, .15), twR=100, shR=(0, .045, 0)), dict(uR=(.55, .80, -.35), twR=170, shR=(0, .03, -.02)), dict(uR=(.75, -.10, -.65), twR=198, shR=(0, -.01, -.02)), dict(uR=(.25, -.95, -.22), twR=190)], 7.0, None, {**SW, 'elR': (.6, -.2, -1), 'ebR': 6, 'uL': (.16, -1, .05), 'ebL': 8}, flow=True, **ST)
roll_ = [dict(sh=(0, .004, .032)), dict(sh=(0, .06, .012)), dict(sh=(0, .036, -.042)), dict(sh=(0, -.018, -.022))]
ex('Shoulder Circle', 'tp ub.7 sd.5', roll_, 2.6, None, {**SW, 'u': (.18, -1, .06), 'eb': 10, 'el': (.3, 0, -1), 'tw': 85}, flow=True, af='c', **{**ST, 'camera': (.9, .15, 1)})
ex('Neck Half Circle', 'ne tp.5', [dict(tilt=32, nod=0, look=0), dict(tilt=18, nod=24, look=8), dict(tilt=0, nod=34), dict(tilt=-18, nod=24, look=-8), dict(tilt=-32, nod=0, look=0), dict(tilt=-18, nod=24, look=-8), dict(tilt=0, nod=34), dict(tilt=18, nod=24, look=8)], 7.0, None, {**SW, 'u': (.18, -1, .05), 'eb': 10, 'el': (.3, 0, -1), 'tw': 85}, flow=True, **{**ST, 'camera': (.2, .12, 1)})
# knee lift crunch: hands by the head, the knee comes up to meet the elbows
KL = dict(HEAD, fwR=.03, hfL=0, kbL=6)
ex('Knee Lift Crunch', 'co hf.8 ob.4', [dict(hfL=16, kbL=70, apL=-5), dict(hfL=96, kbL=108, apL=16, lean=8, bend=30, el=(.55, -.55, 1)), dict(hfL=16, kbL=70, apL=-5)], 2.6, [0, .45, .75], {**KL, 'drop': .006}, flow=True, root='bal', legL='fk', lf='w', stand='R', rig='palm', camera=(1, .16, .6))
ALL[-1]['spec']['keys'] = [ALL[-1]['spec']['keys'][0], ALL[-1]['spec']['keys'][1], ALL[-1]['spec']['keys'][2]]
# quadriceps: heel to the seat, the hand holds the foot
ex('Standing Quadriceps Stretch', 'q hf.7', [dict(hfL=16, kbL=68, apL=-5, hL=(.06, -.56, .06)), dict(hfL=-6, kbL=146, apL=20, hL=(.02, -.50, -.22), hip=(.012, 0, 0))], 8.0, [(0, 0), (.06, 0), (.28, 1), (.74, 1), (.94, 0), (1, 0)], {'fwR': .03, 'foR': 4, 'knR': (.05, 0, 1), 'drop': .006, 'el': (.5, 0, -1), 'th': (0, 0, 1), 'uR': (.75, -.6, .25), 'elR': (.3, -.3, -1), 'ebR': 20, 'twR': 90, 'lean': 3}, legL='fk', lf='w', root='balx', armL='ik', soft=True, rig='palm', camera=(-1, .14, .35))
HIPS2 = dict(HIPS)
ex('Standing Hamstring Stretch', 'h ca.5 g.3 lb.3', [dict(hip=(0, .935, -.02), lean=2, fzR=.0, fpR=0), dict(hip=(0, .84, -.22), lean=46, fzR=.30, fpR=-24, knR=(0, .1, 1), nod=-14)], 8.0, HOLDS, {**HIPS2, 'fzL': -.02, 'fw': .05, 'fo': 5, 'kn': (.05, 0, 1)}, root='fix', rig='palm', camera=(1, .14, .3))
# figure four on one leg: the ankle on the other knee, sit back
ex('Standing Hips Stretch', 'g ab.8 q.5', [dict(hfL=16, haL=2, hrL=0, kbL=68, apL=-5, drop=.006, lean=2, hfR=2), dict(hfL=78, haL=26, hrL=66, kbL=104, drop=.14, lean=34, apL=-6)], 8.0, HOLDS, {'fwR': .022, 'foR': 5, 'knR': (.05, 0, 1), 'u': (.10, -.25, 1), 'el': (.8, -.8, 0), 'eb': 70, 'tw': 85, 'nod': -12}, legL='fk', lf='w', root='balx', rig='palm', camera=(.7, .18, 1))
# leg swings, holding a post
def rail(g): [g.beam([.62, 0, z], [.62, 1.04 * g.S, z], .045) for z in (-.45, .55)]; g.tube([.62, 1.04 * g.S, -.52], [.62, 1.04 * g.S, .62], .02, STEEL); [g.box([.62, .02, z], [.40, .04, .07]) for z in (-.45, .55)]
HOLDR = {'fwR': .022, 'foR': 4, 'knR': (.06, 0, 1), 'hR': (.62, 1.06, .10), 'th': (0, 0, 1), 'el': (.6, 0, -1), 'uL': (.55, -1, -.05), 'elL': (.4, 0, -1), 'ebL': 16, 'twL': 86, 'drop': .003}
LS = dict(root='high', arm='fk', armR='ik', hand='w', soft=True, rig='grip', gear=rail, legL='fk', lf='w', stand='R')
for n in ('Leg Swing Side To Side',):
    ex(n, 'ab ad.8 g.5', [dict(haL=46, hfL=12, apL=6), dict(haL=8, hfL=24, apL=10), dict(haL=-26, hfL=24, apL=6), dict(haL=8, hfL=24, apL=10)], 1.9, None, {**HOLDR, 'kbL': 6}, flow=True, camera=(.3, .18, 1), **LS)
ex('Leg Swing In Circle', 'hf ab.8 ad.7 g.6', [dict(hfL=55, haL=4), dict(hfL=42, haL=36), dict(hfL=18, haL=42), dict(hfL=6, haL=20), dict(hfL=14, haL=-6), dict(hfL=36, haL=-14)], 2.8, None, {**HOLDR, 'kbL': 62, 'apL': -5}, flow=True, camera=(.5, .2, 1), **LS)
# forward folds
FD = dict(fw=.05, fo=5, kn=(.04, 0, 1), th=(0, .1, 1), el=(.5, -.2, -1), hw=(.18, 0, .12), flL=0, flR=0, h=(.02, -.58, .06))
TALL_ = dict(hip=(0, .945, -.01), lean=0, bend=0, nod=0)
FOLD = dict(hip=(0, .915, -.17), lean=104, bend=34, nod=14, h=(-.02, -.50, .07))
HINGE = dict(hip=(0, .91, -.20), lean=74, bend=0, nod=-10, h=(.0, -.56, .03))
HALF = dict(hip=(0, .93, -.16), lean=86, bend=-8, nod=-20, h=(-.02, -.50, .08))
def fold(name, m, keys, times, sec, **kw): ex(name, m, keys, sec, times, {**FD}, flow=False, root='fix', arm='ik', soft=True, rig='palm', camera=(1, .14, .35), **kw)
fold('Uttanasana (standing Forward Fold)', 'h lb.5 ca.4', [TALL_, FOLD], HOLDS, 9.0)
fold('Fold With Hinge', 'h g.6 lb.5', [TALL_, HINGE, FOLD], [(0, 0), (.08, 0), (.30, 1), (.40, 1), (.56, 2), (.72, 2), (.94, 0), (1, 0)], 7.0)
fold('Mountain Pose - Mountain-to-forward-fold-flow', 'h lb.5 co.3 fd.3', [TALL_, {**HINGE, 'h': (.30, -.35, .10)}, FOLD], [(0, 0), (.14, 0), (.34, 1), (.56, 2), (.76, 2), (.94, 0), (1, 0)], 8.0)
fold('Half Lift Transition Yoga', 'ub lb.8 h.8', [FOLD, HALF], [(0, 0), (.14, 0), (.38, 1), (.66, 1), (.90, 0), (1, 0)], 6.0)
SG = dict(fw=.05, fo=5, kn=(.04, 0, 1), th=(0, 0, 1), el=(.4, 0, -1), h=(.02, -.57, .05))
ex('Warm Up Squat+goodmorning', 'q g.9 h.8 lb.5', [dict(drop=.006, lean=2), dict(drop=.235, lean=34), dict(drop=.006, lean=2), dict(drop=.04, lean=78, nod=-14)], 6.0, [(0, 0), (.05, 0), (.23, 1), (.30, 1), (.48, 2), (.54, 2), (.74, 3), (.80, 3), (.96, 0), (1, 0)], {'fw': .095, 'fo': 14, 'kn': (.3, 0, 1), **HEAD}, root='bal', rig='palm', camera=(1, .18, .6))
# neck down to the floor: half kneeling
ex('Ankle Mobility', 'ca ti.7', [dict(), dict(hip=(0, .475, .17), lean=6)], 3.4, REP, {**HK, 'fzR': .40, 'lean': 3, 'fzL': -.44, **HIPS}, root='fix', rig='palm', gear=HKM, camera=(1, .2, .35))
ex('Hip Stretch', 'hf q.6 g.3', [dict(), dict(hip=(0, .462, .15), lean=-5)], 8.0, HOLDS, {**HK, **HIPS}, root='fix', rig='palm', gear=HKM, camera=(1, .2, .45))
HF_ = dict(hip=(0, .47, .15), lean=-4, fzR=.44, fpR=0, knR=(.12, .3, 1))
HS_ = dict(hip=(0, .50, -.30), lean=36, fzR=.36, fpR=-26, knR=(.05, .4, 1), nod=-10)
ex('Hip Flexor To Hamstring Mobility Exercise', 'hf h.9 q.5 g.4', [HF_, HS_], 6.0, [(0, 0), (.14, 0), (.40, 1), (.64, 1), (.90, 0), (1, 0)], {**HK, **HIPS}, root='fix', rig='palm', gear=HKM, camera=(1, .2, .3))

# --- triangle pose: wide stance, the hips shift and the trunk tips to the side over a straight leg
TP = dict(fwL=.22, fwR=.22, foL=4, foR=72, knL=(.05, 0, 1), knR=(1, 0, .15), el=(0, -.2, -1), eb=4, tw=90, sh=(0, 0, 0))
T_UP = dict(hip=(0, .875, 0), side=0, pside=0, uL=(1, 0, 0), uR=(1, 0, 0), tilt=0)
T_DOWN = dict(hip=(-.12, .845, 0), pside=44, side=14, uL=(.08, 1, 0), uR=(.42, -1, .55), look=30)
T_REACH = dict(hip=(-.14, .855, 0), pside=30, side=6, uL=(.5, .85, 0), uR=(.85, -.25, .35), look=0)

# --- on the floor, sitting: legs straight ahead
SEAT = dict(hip=(0, .118, -.35), ha=3, kb=3, ap=-4, el=(.5, -.3, -1), th=(0, .1, 1), flL=0, flR=0)
def seated(name, m, a, b, sec=9.0, **kw): ex(name, m, [a, b], sec, HOLDS, SEAT, root='fix', leg='fk', lf='w', arm='ik', soft=True, rig='palm', gear=mat(-.8, 1.0), camera=(1, .2, .4), **kw)
seated('Gentle Fold Seated Forward Fold', 'h lb.6 ca.3', dict(lean=0, hf=92, bend=4, h=(-.02, -.40, .26)), dict(lean=26, hf=92, bend=30, nod=14, h=(-.03, -.28, .40)))
seated('Tall Spine Seated Forward Fold', 'h lb.4 ca.3', dict(lean=-4, hf=92, bend=0, h=(-.02, -.46, .20)), dict(lean=40, hf=92, bend=-3, nod=-8, h=(-.02, -.28, .44)))
# boat: balanced on the seat, legs and trunk up, arms forward
floor('Boating', 'co hf.9 q.4', [dict(lean=-32, hf=134, kb=8, bend=4), dict(lean=-35, hf=138, kb=8, bend=2)], 5.0, STILL, dict(ha=2, ap=26, u=(.12, -.08, 1), el=(1, -.5, 0), eb=6, tw=90, hip=(0, 0, 0), nod=-4), **{'on': ('pelvis',)}, **LEGF)

# --- on the back
LY = {**LYB, 'hip': (0, 0, 0)}
def back_(name, m, keys, sec, times, base={}, **kw): ex(name, m, keys, sec, times, {**LY, **base}, **{**LYW, **kw})
def hams(name, sec, times, keys):
    back_(name, 'h g.3 ca.4', keys, sec, times, dict(hfL=96, kbL=4, hfR=93, kbR=5, h=(-.04, .02, .40), th=(-.3, 1, 0), el=(.8, -.6, 0)))
HL = lambda a, hz: dict(hfR=a, kbR=8, apR=-6, h=(-.07, -.36, .26))
back_('Supine Setup - Pnf Hamstring Stretch', 'h g.3 ca.4', [dict(hfR=93, apR=10), HL(152, 0)], 8.0, HOLDS, dict(hfL=93, kbL=4, hfR=93, kbR=5, h=(.06, -.50, .09), th=(0, 1, 0), el=(1, -.3, -.5)), arm='ik', soft=True)
back_('Contract Release - Pnf-hamstring Stretch', 'h g.6 ca.3', [dict(hfR=150, apR=4), dict(hfR=136, apR=20), dict(hfR=162, apR=-8)], 10.0, [(0, 0), (.10, 0), (.24, 1), (.48, 1), (.64, 2), (.86, 2), (1, 0)], dict(hfL=93, kbL=4, kbR=7, h=(-.07, -.36, .26), th=(0, 1, 0), el=(1, -.3, -.3)), arm='ik', soft=True)
floor('Bench Abs Crunch', 'co ob.3', [dict(bend=0), dict(bend=34, nod=14)], 2.8, REP, {**{k: v for k, v in dict(lean=-90, hip=(0, .53, -.40), fw=.165, fo=20, fz=.03, kn=(.35, .8, .8), nod=6).items()}, **HEAD}, gear=lambda g: g.flat_bench(1.22, .27), root='fix', camera=(1, .3, .7))
ALL[-1]['spec']['modes'].pop('on', None)
MB = dict(h=(-.02, -.12, .24), th=(0, 1, 0), el=(.9, -.6, 0))
floor('Medicine Ball Abs Crunch', 'co ob.3', [dict(bend=0, lean=-87), dict(bend=40, lean=-86, nod=12)], 2.8, REP, {**FEET, 'h': (-.02, -.10, .30), 'th': (0, 1, 0), 'el': (1, -.6, 0)}, prop='medball', arm='ik')
floor('Medicine Ball Straight Crunch', 'co ob.3 fd.3', [dict(bend=0, lean=-87), dict(bend=38, lean=-84, nod=12)], 2.8, REP, {**FEET, 'h': (-.06, .02, .58), 'th': (0, 1, 0), 'el': (1, -.2, 0)}, prop='medball', arm='ik')
TLEG = dict(ha=2, ap=20, lean=-87, u=(.08, .08, 1), el=(1, -.2, 0), eb=6, tw=90)
floor('Toe Touch Crunch', 'co hf.3', [dict(bend=0, hf=178, kb=6, u=(.06, .25, 1)), dict(bend=42, nod=14, hf=178, kb=6, u=(.04, .62, .80))], 2.6, REP, TLEG, **LEGF)
floor('Half Reverse Crunch', 'co hf.4', [dict(hf=176, kb=92, lean=-84), dict(hf=196, kb=100, lean=-108, bend=26)], 2.6, REP, {'ha': 2, 'ap': 10, 'u': (.22, -1, -.05), 'el': (1, 0, -.2), 'eb': 8, 'tw': 86, 'wr': -2, 'pin': (0, .042, -.95)}, root='pin', rig='palm-flat', at='back', axes=(0, 1, 1), **LEGF)
HUG0 = dict(hfL=140, kbL=100, hfR=140, kbR=100, lean=-87, bend=0, u=(.30, -.25, 1), eb=14)
floor('Crunch Hug', 'co hf.7', [HUG0, dict(hfL=212, kbL=132, hfR=212, kbR=132, bend=36, lean=-84, nod=14, u=(.05, .10, 1), eb=62, el=(1, -.3, 0), tw=60)], 2.8, REP, dict(ha=3, ap=10, el=(1, 0, -.2), tw=90), **LEGF)
UK = dict(hf=140, kb=100, ha=3, ap=8)
def under(k): return {f'hf{k}': 188, f'kb{k}': 60, 'bend': 36, 'lean': -84, 'nod': 14, 'u': (-.12, .20, 1), 'eb': 40, 'el': (1, -.4, 0)}
OPEN_ = dict(bend=4, u=(.9, .10, .55), eb=10, el=(.3, -1, 0))
floor('Under Knee Ab Crunch', 'co hf.6', [OPEN_, under('L'), OPEN_, under('R')], 3.6, [(0, 0), (.04, 0), (.22, 1), (.27, 1), (.48, 2), (.53, 2), (.72, 3), (.77, 3), (.96, 0), (1, 0)], {**UK, 'tw': 90, 'lean': -87}, **LEGF)
ALL[-1]['spec']['modes']['on'] = ('pelvis', 'chest')
# opposite elbow to the knee
CB0 = dict(hf=140, kb=100, lean=-87, bend=0)
def cbk(k): o = 'R' if k == 'L' else 'L'; return {f'hf{k}': 196, f'kb{k}': 114, f'hf{o}': 140, f'kb{o}': 100, 'bend': 38, 'lean': -84, 'nod': 14, 'twist': -28 if k == 'L' else 28}
floor('Cross-body Knee Crunch', 'ob co.9 hf.5', [CB0, cbk('L'), CB0, cbk('R')], 3.8, [(0, 0), (.04, 0), (.22, 1), (.27, 1), (.48, 2), (.53, 2), (.72, 3), (.77, 3), (.96, 0), (1, 0)], dict(ha=3, ap=8, **HEAD), **LEGF)
# heel taps: shoulders off the floor, reach to the right heel and then the left
TAP0 = dict(lean=-88, bend=22, nod=10, u=(.42, -.28, 1), eb=8, el=(1, 0, 0), tw=90)
floor('Side To Side Crunch', 'ob co.8', [dict(TAP0, side=26, look=10), dict(TAP0, side=-26, look=-10)], 2.4, [0, .5], dict(**FEET), flow=True, camera=(.35, 1, .25))
# star: opposite hand to foot
STAR = dict(uL=(.55, .85, .05), uR=(.55, .85, .05), hf=92, ha=28, kb=5, lean=-88, bend=0, eb=8, el=(1, 0, .2), tw=90)
def star(k): o = 'R' if k == 'L' else 'L'; return {f'u{o}': (-.35, .55, .80), f'hf{k}': 162, f'ha{k}': 4, 'bend': 34, 'lean': -82, 'nod': 14, 'twist': 22 if o == 'L' else -22}
floor('Starfish Crunch', 'co ob.8 hf.5', [STAR, {**STAR, **star('L')}, STAR, {**STAR, **star('R')}], 4.2, [(0, 0), (.04, 0), (.22, 1), (.27, 1), (.48, 2), (.53, 2), (.72, 3), (.77, 3), (.96, 0), (1, 0)], dict(ap=20), **LEGF)
# windscreen wipers lying: bent knees fall from side to side
WP = dict(hfL=166, kbL=90, hfR=166, kbR=90, u=(1, .0, .04), el=(0, 1, -.2), eb=6, tw=180, lean=-90, ha=2, ap=14)
floor('Warm Up Wiper', 'ob co.7 lb.4', [dict(haL=62, haR=-62, look=-14), dict(haL=-62, haR=62, look=14)], 4.6, [(0, 0), (.08, 0), (.44, 1), (.56, 1), (.92, 0), (1, 0)], WP, camera=(.2, .7, 1), **LEGF)
ALL[-1]['spec']['modes']['on'] = ('chest',)

# --- child's pose: seat on the heels, chest down, arms long on the floor
ex("Child Pose", 'lb la.6 g.3', [dict(lean=68, bend=28, hf=68, hw=(.17, .0, .70)), dict(lean=70, bend=30, hf=69, hw=(.17, .0, .72))], 6.0, STILL, dict(pin=(0, .056, 0), kb=158, ha=10, ap=78, fl=1, th=(0, 0, 1), el=(.6, .3, -.4), nod=-6), root='pin', at='knees', leg='fk', lf='w', arm='mix', palm=True, rig='palm-bend', gear=mat(-.7, 1.1), fast=True, camera=(1, .28, .4))

# --- hands and feet on the floor
BKY = {k: v for k, v in BK.items() if k not in ('camera',)}
DOG = dict(hip=(0, .80, -.49), lean=132, bend=-6, nod=8, fz=-1.02, fp=4, kn=(.05, 0, 1))
UPDOG = dict(hip=(0, .15, -.05), lean=45, bend=-30, nod=-14, fz=-1.05, fp=84, kn=(.02, -1, .2), el=(.4, .0, -1))
PLK = dict(PL); CHAT = dict(LOWP, el=(.3, .2, -1))
def floorex(name, m, keys, sec, times, base={}, **kw): ex(name, m, keys, sec, times, {**BU, 'fl': 1, **base}, **{**BKY, 'camera': (1, .2, .35), **kw})
floorex('Downward Dog Hold', 'h ca.8 fd.6 la.5 ub.4', [DOG, {**DOG, 'hip': (0, .785, -.50)}], 5.0, STILL)
floorex('Plank To Downward Dog', 'co fd.6 h.6 ca.5', [PLK, DOG], 4.0, (.08, .40, .60, .92))
floorex('Chaturanga To Upward Dog', 'tr ch.8 lb.6 co.5 fd.5', [PLK, CHAT, UPDOG], 6.0, [(0, 0), (.08, 0), (.28, 1), (.38, 1), (.58, 2), (.76, 2), (.94, 0), (1, 0)])
# inchworm: fold, walk the hands out to a plank and walk them back
def inch():
    ft = -1.02; stand = dict(hip=(0, .945, ft), lean=0, bend=0, fl=0, h=(.04, -.56, .08), nod=0)
    fold_ = dict(hip=(0, .86, ft - .14), lean=122, bend=26, nod=6)
    def walk(z, lean, hip, l=0, r=0): return dict(hip=hip, lean=lean, bend=6, nod=-10, hwL=(.19, l, z[0]), hwR=(.19, r, z[1]))
    out = [walk((ft + .40, ft + .40), 118, (0, .84, ft - .10)), walk((ft + .66, ft + .40), 110, (0, .76, ft + .06), l=.0), walk((ft + .66, ft + .90), 100, (0, .64, ft + .26)), walk((ft + 1.12, ft + .90), 90, (0, .52, ft + .52)), walk((.30, .30), 78, (0, .405, -.195))]
    k = [stand, {**fold_, **walk((ft + .48, ft + .48), 122, (0, .87, ft - .14))}] + out[1:4] + [out[4], out[4]] + out[3:0:-1] + [{**fold_, **walk((ft + .48, ft + .48), 122, (0, .87, ft - .14))}]
    return [(j / len(k), v) for j, v in enumerate(k)]
# plank jacks
PJ = dict(PL, hip=(0, .39, -.195), kn=(.1, -.3, 1))
floorex('Plank Jack', 'co ab.7 ad.6 ca.5 fd.4', [dict(PJ, fw=.05), dict(PJ, fw=.11, fy=.06, hip=(0, .42, -.195)), dict(PJ, fw=.19), dict(PJ, fw=.11, fy=.06, hip=(0, .42, -.195))], 1.2, None, flow=True)
floorex('Plank Jack Modification', 'co ab.6 ad.5 fd.4', [dict(PJ, fw=.06), dict(PJ, fwL=.11, fyL=.08), dict(PJ, fwL=.18, fwR=.06), dict(PJ, fwL=.11, fyL=.08), dict(PJ, fw=.06), dict(PJ, fwR=.11, fyR=.08), dict(PJ, fwR=.18, fwL=.06), dict(PJ, fwR=.11, fyR=.08)], 3.6, None, flow=True)

# --- bands, bars, bells and the rest
def band_bell(g):
    g.stretch(V(0, .02, 0), lambda i: g.mid(i) + V(0, -.16, 0), .022); g.box([0, .012, 0], [.34, .024, .10], BAND, .008)
_gb = next(e for e in ALL if e['id'] == 'glute-bridge')
ALL.append(dict(_gb, id=slug('Bridge Pose - Wheel Prep Bridge'), name='Bridge Pose - Wheel Prep Bridge', seconds=8.0, spec=dict(_gb['spec'], times=HOLDS), set='zz_ff_D'))
_sw = next(e for e in ALL if e['id'] == 'kettlebell-swing')
ALL.append(dict(_sw, id=slug('Resistance Band Kettlebell Swing'), name='Resistance Band Kettlebell Swing', gear=band_bell, set='zz_ff_D'))
def band_high(g):
    top = V(0, 2.02 * g.S, .95); g.beam([0, 0, 1.0], [0, 2.1 * g.S, 1.0], .08); g.box([0, .03, 1.0], [.6, .06, .5]); [g.stretch(top, lambda i, k=k: g.grip(k, i), .016) for k in 'LR']; g.mat(-.6, .6); [g.handle(k, .045, BAND) for k in 'LR']
_kc = next(e for e in ALL if e['id'] == 'kneeling-cable-crunch')
ALL.append(dict(_kc, id=slug('Resistance Band Kneeling Crunch'), name='Resistance Band Kneeling Crunch', gear=band_high, set='zz_ff_D'))
# wood chop with one dumbbell in both hands: high beside one shoulder to low outside the other hip
def chop2(x, y, z, d=.04): return dict(hL=(-x, y - d, z), hR=(x, y + d, z))
ex('Dumbbell Chopper', 'ob co.9 fd.5 q.4', [dict(**chop2(.40, 1.58, .30), twist=30, look=6, drop=.03), dict(**chop2(-.40, .78, .34), twist=-30, look=-6, drop=.12, lean=16)], 3.0, REP, dict(fw=.135, fo=14, kn=(.3, 0, 1), th=(0, 1, 0), el=(.8, -.6, -.3), pturn=0), arm='ik', hand='w', soft=True, far=.93, root='high', rig='grip', prop='goblet-dumbbell', load=.15, camera=(.3, .2, 1))
ex('Dumbbell Weighted Arm Circle', 'sd fd.7 rd.7 tp.4 fa.3', [dict(u=(1, .22 * np.sin(np.radians(a)), .22 * np.cos(np.radians(a)) + .05)) for a in range(0, 360, 45)], 2.6, None, {**SW, 'el': (.0, -.3, -1), 'eb': 6, 'tw': 110}, flow=True, prop='dumbbell-small', held='LR', camera=(.5, .18, 1))
ex('Viking Press Trunk Rotation', 'fd ob.8 co.7 tr.6 ch.4', [dict(h=(-.14, -.10, .22), el=(.6, -1, -.2), twist=0), dict(h=(-.14, .30, .46), el=(.9, -.6, .1), twist=0), dict(h=(-.14, -.10, .22), el=(.6, -1, -.2), twist=0), dict(h=(-.14, -.06, .30), el=(.6, -1, -.2), twist=34, turn=8), dict(h=(-.14, -.06, .30), el=(.6, -1, -.2), twist=-34, turn=-8)], 6.0, [(0, 0), (.04, 0), (.20, 1), (.26, 1), (.42, 2), (.58, 3), (.76, 4), (.82, 4), (.96, 0), (1, 0)], dict(fw=.11, fo=12, drop=.02, lean=6, kn=(.2, 0, 1), th=(.2, 1, .3)), arm='ik', root='high', rig='grip', gear=landmine(), camera=(1, .22, .8))
# hanging windscreen wipers: legs up to the bar, then swung from side to side
from sets.m_core import hang
hang('Hanging Windshield Wipers', 'ob co.9 la.6 hf.6 fa.5', dict(hf=150, kb=5, bend=20, lean=-52, bar=(.60, .30), nod=8, pturn=0))
_hw = ALL[-1]['spec']; up_ = _hw['keys'][1]; _hw['keys'] = [dict(up_, haL=46, haR=-46), dict(up_, haL=-46, haR=46)]; _hw['times'] = [0, .5]; _hw['flow'] = True; ALL[-1]['seconds'] = 3.4
