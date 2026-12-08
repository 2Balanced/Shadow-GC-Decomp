"""Wave 58 (agent G1): fn_8040BCD4, source shapes measured against the unit's @N gaps.

The gap between the exception-record names of fn_8040BAC4 and fn_8040BCD4 counts the @N numbers
fn_8040BCD4 takes: retail 68 (@322 -> @390), the current source 45 (@326 -> @371); the next gap
(fn_8040BEF8, matching) is 58 in both. Scores (rows, instructions, gap) were taken with
build/t/h.py (score_gap); semorder = differing positions of the semantic instruction sequence.
"""
import os
import re

SCORE = ['fn_8040BCD4']
_SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'Game', 'SonicteamMatrix.cpp'),
            encoding='utf-8').read().replace('\r\n', '\n')
_A = 'void fn_8040BCD4(Mtx34f *m) {'
_i0 = _SRC.index(_A)
FNOLD = _SRC[_i0:_SRC.index('\n}\n', _i0) + 3]

RES = ['r00', 'r01', 'r02', 'r03', 'r10', 'r11', 'r12', 'r13', 'r20', 'r21', 'r22', 'r23']
EXPR = {}
for _line in FNOLD.split('\n'):
    _mo = re.match(r'    (r\d\d) = (inv \* .*);$', _line)
    if _mo:
        EXPR[_mo.group(1)] = _mo.group(2).replace('M(d, ', 'M(c, ')
DECL = re.findall(r'    float (r\d\d);', FNOLD)
STMT = re.findall(r'    (r\d\d) = inv', FNOLD)
HEAD = ('void fn_8040BCD4(Mtx34f *m) {\n    const Mtx34f *c = m;\n    float det = DeterminantRow0(c, m);\n'
        '    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n')


def named(decl, stmt, tr=False):
    """The current shape (named results, alias d for m01 in r21); tr: m03/m13/m23 in locals."""
    s = 'void fn_8040BCD4(Mtx34f *m) {\n' + ''.join('    float %s;\n' % r for r in decl)
    s += '    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n    float det = DeterminantRow0(c, m);\n'
    s += '    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n'
    if tr:
        s += ''.join('    float a%d3 = M(c, %d, 3);\n' % (i, i) for i in range(3))
    for r in stmt:
        e = EXPR[r]
        if r == 'r21':
            e = 'inv * -(M(c, 0, 0) * M(c, 2, 1) - M(d, 0, 1) * M(c, 2, 0))'
        if tr:
            e = re.sub(r'M\(c, (\d), 3\)', r'a\g<1>3', e)
        s += '    %s = %s;\n' % (r, e)
    return s + '    SetValues(m, %s);\n}\n' % ', '.join(RES)


def args(order=RES, store=RES):
    """The twelve results as the arguments of a setter whose parameters come in `order`."""
    pre = ''
    name = 'SetValues'
    if list(order) != RES or list(store) != RES:
        name = 'SetP'
        pre = 'inline void SetP(Mtx34f *m, %s) {\n%s}\n' % (
            ', '.join('float %s' % r for r in order), ''.join('    M(m, %s, %s) = %s;\n' % (r[1], r[2], r) for r in store))
    return pre + HEAD + '    %s(m, %s);\n}\n' % (name, ', '.join(EXPR[r] for r in order))


def fields(order=RES, kind='mtx'):
    """The results stored into a local Mtx34f (or float[12]) first, then SetValues."""
    if kind == 'mtx':
        s = HEAD + '    Mtx34f r;\n'
        ref = lambda x: 'r.values[%s][%s]' % (x[1], x[2])
    else:
        s = HEAD + '    float r[12];\n'
        ref = lambda x: 'r[%d]' % (int(x[1]) * 4 + int(x[2]))
    s += ''.join('    %s = %s;\n' % (ref(x), EXPR[x]) for x in order)
    return s + '    SetValues(m, %s);\n}\n' % ', '.join(ref(x) for x in RES)


def cofactors(named_set=RES):
    """The cofactors in locals k.. (inv applied in SetValues' arguments)."""
    s = HEAD + ''.join('    float k%s;\n' % r[1:] for r in RES if r in named_set)
    s += ''.join('    k%s = %s;\n' % (r[1:], EXPR[r][len('inv * '):]) for r in RES if r in named_set)
    return s + '    SetValues(m, %s);\n}\n' % ', '.join(
        ('inv * k%s' % r[1:]) if r in named_set else EXPR[r] for r in RES)


ROWREV = RES[::-1]
COL = ['r00', 'r10', 'r20', 'r01', 'r11', 'r21', 'r02', 'r12', 'r22', 'r03', 'r13', 'r23']
ROT_T = ['r00', 'r01', 'r02', 'r10', 'r11', 'r12', 'r20', 'r21', 'r22', 'r03', 'r13', 'r23']
T = ['r03', 'r13', 'r23']
# best named orders from a hill climb on rows with the translation locals (build/t/climb2.py)
C36_DECL = ['r00', 'r23', 'r02', 'r22', 'r12', 'r11', 'r21', 'r20', 'r01', 'r10', 'r13', 'r03']
C36_STMT = ['r21', 'r20', 'r00', 'r22', 'r10', 'r02', 'r03', 'r12', 'r11', 'r13', 'r23', 'r01']

V = {
    'base': named(DECL, STMT),                       # 62 rows, 137 instructions, gap 45
    'tr_locals': named(DECL, STMT, True),            # 43, 137, gap 42 (away from retail)
    'tr_locals_climb': named(C36_DECL, C36_STMT, True),  # 36, 137, gap 42 (away from retail)
    'args_row': args(),                              # 136, 141, gap 68 (= retail), semorder 13
    'args_rowrev': args(ROWREV),                     # 89, 137, gap 68, semorder 0 (reversed parameters)
    'args_colrev': args(COL[::-1]),                  # 87, 137, gap 68, semorder 0
    'args_rot_trev': args(ROT_T[::-1]),              # 88, 137, gap 68, semorder 0
    'args_T_first': args(T[::-1] + [r for r in ROT_T if r not in T]),  # 91, 137, gap 68, semorder 13
    'fields_mtx': fields(),                          # 89, 137, gap 78, semorder 0
    'fields_arr': fields(kind='arr'),                # 89, 137, gap 78, semorder 0
    'cofactors': cofactors(),                        # 89, 137, gap 45, semorder 13
    'cofactors_T': cofactors(T),                     # 89, 137, gap 62
}
REPL = {k: [(FNOLD, v)] for k, v in V.items() if k != 'base'}
REPL['base'] = []
