"""Wave 55 (agent S1): every earlier ScreenReport probe again, now with the line pointer declared
first. colsim (build/t/an2.py, an3.py in the S1 worktree) gives retail's colouring exactly when
two things hold together: the clear loop's induction value is ONE node created late (no 'LI v73,0;
MR v191,v73' pair: the dead copy is the extra neighbour that makes xfb cost-pushed) AND the line
pointer's index is above the clear counter i's (declared before it). Each alone changes nothing,
which is why no earlier single probe moved."""
import os
SCORE = ['ScreenReport']
D0 = '    u32 i;\n    s32 xpos;\n    u8 *ptr;\n'
D1 = '    u8 *ptr;\n    u32 i;\n    s32 xpos;\n'
REPL = {'pfirst': [(D0, D1)]}
_here = os.path.join(os.path.dirname(os.path.abspath('tools/x')), '..', 'probes')
for _t in ('W43', 'W49', 'W49b', 'W49c', 'W49d', 'W49e', 'W49f', 'W52S1', 'W53S1'):
    _p = os.path.join('probes', 'dolphin_os_OSFatal_%s.py' % _t)
    _ns = {'__file__': _p}
    exec(compile(open(_p, encoding='utf-8').read(), _p, 'exec'), _ns)
    for _n, _pairs in _ns.get('REPL', {}).items():
        REPL['%s_%s' % (_t, _n)] = list(_pairs) + [(D0, D1)]
    for _k, (_old, _alts) in _ns.get('ALTS', {}).items():
        for _i, _a in enumerate(_alts):
            REPL['%s_%s%d' % (_t, _k, _i)] = [(_old, _a), (D0, D1)]
