"""Wave 59 (agent G1): fn_8040BCD4 as the arguments of a setter taking them last first.

Every variant below has retail's 137 instructions in retail's order unless its row says otherwise;
the differences are float register numbers. Columns: rows = differing rows (pprobe.diffrows),
n = instructions, gap = @N numbers the function takes (fn_8040BAC4 -> fn_8040BCD4 exception-record
names; retail 68, the wave 58 source 45), wrong = values whose register differs from retail's
(labelled by value, tools/alloctrace.py + tools/colsim.py). The table is self-contained: VARIANTS
maps a name to (helper, function) text, and REPL replaces the current helper + function with it.

Kept: 'kept' (35 rows, gap 65; fuzzy 96.31% -> 98.58%).
"""
import os
import re

SCORE = ['fn_8040BCD4']
RES = ['r00', 'r01', 'r02', 'r03', 'r10', 'r11', 'r12', 'r13', 'r20', 'r21', 'r22', 'r23']
COF = {
    'r00': '(M(c, 1, 1) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 1))',
    'r01': '-(M(c, 0, 1) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 1))',
    'r02': '(M(c, 0, 1) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 1))',
    'r03': '-(M(c, 0, 1) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 1) + M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 2)'
           ' - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 1) - M(c, 0, 2) * M(c, 1, 1) * M(c, 2, 3) - M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 2))',
    'r10': '-(M(c, 1, 0) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 0))',
    'r11': '(M(c, 0, 0) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 0))',
    'r12': '-(M(c, 0, 0) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 0))',
    'r13': '(M(c, 0, 0) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 2)'
           ' - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 0) - M(c, 0, 2) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 2))',
    'r20': '(M(c, 1, 0) * M(c, 2, 1) - M(c, 1, 1) * M(c, 2, 0))',
    'r21': '-(M(c, 0, 0) * M(c, 2, 1) - M(c, 0, 1) * M(c, 2, 0))',
    'r22': '(M(c, 0, 0) * M(c, 1, 1) - M(c, 0, 1) * M(c, 1, 0))',
    'r23': '-(M(c, 0, 0) * M(c, 1, 1) * M(c, 2, 3) + M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 1)'
           ' - M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 0) - M(c, 0, 1) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 1))',
}
ROWREV = RES[::-1]
COLREV = ['r00', 'r10', 'r20', 'r01', 'r11', 'r21', 'r02', 'r12', 'r22', 'r03', 'r13', 'r23'][::-1]
KEPT_D = {'r21': [('d', 0, 1)], 'r11': [('d', 0, 2)], 'r20': [('d', 1, 0)]}


def variant(order=ROWREV, reads=None, tr=True, cref=False, locs=(), det='DeterminantRow0(c, m)', last=None):
    """(helper, function). reads: {result: [(alias, row, column), ...]} entries read through another
    alias; tr: m03/m13/m23 in locals after inv; cref: const float & parameters; locs: results
    computed into locals before the call; last: the result moved to the last parameter."""
    reads = reads or {}
    order = list(order)
    if last:
        order = [r for r in order if r != last] + [last]
    par = ('const float &%s' if cref else 'float %s')
    helper = 'inline void SetValuesReversed(Mtx34f *m, %s) {\n%s}\n' % (
        ', '.join(par % r for r in order), ''.join('    M(m, %s, %s) = %s;\n' % (r[1], r[2], r) for r in RES))
    fn = 'void fn_8040BCD4(Mtx34f *m) {\n    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n'
    fn += '    float det = %s;\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n' % det
    if tr:
        fn += ''.join('    float a%d3 = M(c, %d, 3);\n' % (i, i) for i in range(3))

    def expr(r):
        x = COF[r]
        if tr:
            x = re.sub(r'M\(c, (\d), 3\)', r'a\g<1>3', x)
        for alias, i, j in reads.get(r, []):
            x = x.replace('M(c, %d, %d)' % (i, j), 'M(%s, %d, %d)' % (alias, i, j), 1)
        return 'inv * ' + x
    for r in locs:
        fn += '    float %s = %s;\n' % (r, expr(r))
    fn += '    SetValuesReversed(m, %s);\n}\n' % ', '.join(r if r in locs else expr(r) for r in order)
    return helper, fn


def _with(**kw):
    d = dict(KEPT_D)
    d.update(kw)
    return d


VARIANTS = {
    'rowrev_no': variant(tr=False),                                    # 89 rows, gap 68 (wave 58)
    'colrev_no': variant(COLREV, tr=False),                            # 87 rows, gap 68, 57 wrong
    'colrev_tr': variant(COLREV),                                      # 89 rows, gap 65, 62 wrong
    'rowrev_tr': variant(),                                            # 90 rows, gap 65, 61 wrong
    'd_r21': variant(reads={'r21': [('d', 0, 1)]}),                    # 54 rows, gap 65, 29 wrong
    'd_r21_r11': variant(reads={'r21': [('d', 0, 1)], 'r11': [('d', 0, 2)]}),  # 45 rows, 18 wrong
    'kept': variant(reads=KEPT_D),                                     # 35 rows, gap 65, 13 wrong (KEPT)
    'kept_no_tr': variant(reads=KEPT_D, tr=False),                     # 63 rows, gap 68, 28 wrong
    'd_r21_r11_r00d': variant(reads={'r21': [('d', 0, 1)], 'r11': [('d', 0, 2)], 'r00': [('d', 1, 1)]}),  # as d_r21_r11
    'kept_cref': variant(reads=KEPT_D, cref=True),                     # 34 rows, gap 54, 14 wrong
    'kept_cref_r01d': variant(reads=_with(r01=[('d', 2, 2)]), cref=True),  # 31 rows, gap 54, 11 wrong
    'kept_cref_no_tr': variant(reads=_with(r01=[('d', 2, 2)]), cref=True, tr=False),  # 61 rows, gap 57
    'r03_local': variant(reads=KEPT_D, locs=['r03']),                  # 35 rows, gap 63, 16 wrong (r01/r02 forwarded)
    'r03_local_r01d': variant(reads=_with(r01=[('d', 2, 2)]), locs=['r03']),  # 32 rows, gap 63, 13 wrong (not kept:
    # three rows fewer than 'kept' for one more contrivance and two @N numbers further from retail)
    'r03_local_r02d': variant(reads=_with(r02=[('d', 0, 1)]), locs=['r03']),  # 104 rows, order lost
    'det_c_r10d': variant(reads=_with(r01=[('d', 2, 2)], r10=[('d', 1, 0), ('d', 1, 2)]), cref=True,
                          det='DeterminantRow0(c, c)'),               # 47 rows, gap 51, 20 wrong
    'det_c': variant(reads=_with(r01=[('d', 2, 2)]), cref=True, det='DeterminantRow0(c, c)'),  # 138 instr.
    'r03_d11': variant(reads=_with(r01=[('d', 2, 2)], r03=[('d', 1, 1)]), cref=True),  # 79 rows, 40 wrong
    'r03_d12': variant(reads=_with(r01=[('d', 2, 2)], r03=[('d', 1, 2)]), cref=True),  # order lost
    'r12_d10': variant(reads=_with(r01=[('d', 2, 2)], r12=[('d', 1, 0)]), cref=True),  # 141 instructions
    'r21_first': variant(reads=_with(r01=[('d', 2, 2)], r21=[('m', 2, 1), ('m', 2, 0)]), cref=True,
                         last='r21'),                                  # 147 instructions
    'r11_first': variant(reads=_with(r01=[('d', 2, 2)], r11=[('d', 0, 2), ('m', 2, 2), ('m', 2, 0)]), cref=True,
                         last='r11'),                                  # 139 instructions
    'reads_m': variant(reads={'r21': [('m', 0, 1)], 'r11': [('m', 0, 2)], 'r20': [('m', 1, 0)]}),  # 149
}
RESULTS = {
    # name: (rows, instructions, gap, wrong)
    'rowrev_no': (89, 137, 68, 62), 'colrev_no': (87, 137, 68, 57), 'colrev_tr': (89, 137, 65, 62),
    'rowrev_tr': (90, 137, 65, 61), 'd_r21': (54, 137, 65, 29), 'd_r21_r11': (45, 137, 65, 18),
    'kept': (35, 137, 65, 13), 'kept_no_tr': (63, 137, 68, 28), 'd_r21_r11_r00d': (45, 137, 65, 18),
    'kept_cref': (34, 137, 54, 14), 'kept_cref_r01d': (31, 137, 54, 11), 'kept_cref_no_tr': (61, 137, 57, 26),
    'r03_local': (35, 137, 63, 16), 'r03_local_r01d': (32, 137, 63, 13), 'r03_local_r02d': (104, 137, 63, None),
    'det_c_r10d': (47, 137, 51, 20), 'det_c': (92, 138, 52, None), 'r21_first': (135, 147, 54, None),
    'r11_first': (34, 139, 54, None),
    'r03_d11': (79, 137, 53, 40), 'r12_d10': (136, 141, 54, None), 'reads_m': (119, 149, 65, None),
}
# Allocator model (tools/colsim.py over the shared interference graph; build/t/mprobe*.py in the
# worktree): from 'kept', numbering the row-0 entries m02 < m01 < m00 above every shared product
# leaves 4 wrong (C01/r00, r03/m01*m10); r00 kept in its parameter leaves 2; r03 as a declared
# local (or made right after its chain) leaves 0. The cofactor chains must stay in address order.

_SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'Game', 'SonicteamMatrix.cpp'),
            encoding='utf-8').read().replace('\r\n', '\n')
_H = _SRC.find('inline void SetValuesReversed(')
_F = _SRC.find('void fn_8040BCD4(Mtx34f *m) {', _H)
OLD = (_SRC[_H:_SRC.index('\n}\n', _H) + 3], _SRC[_F:_SRC.index('\n}\n', _F) + 3]) if _H >= 0 else None
REPL = {k: [(OLD[0], h), (OLD[1], f)] for k, (h, f) in VARIANTS.items()} if OLD else {}
