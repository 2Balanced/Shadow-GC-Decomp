"""Wave 60 (agent G1): fn_8040BCD4 matched (35 rows -> 0); Game/SonicteamMatrix links.

Every variant below has retail's 137 instructions in retail's order unless its row says otherwise;
the differences are float register numbers. Columns: rows = differing rows (pprobe.diffrows),
n = instructions, gap = @N numbers the function takes (fn_8040BAC4 -> fn_8040BCD4 exception-record
names; retail 68, wave 59's source 65), wrong = values whose register differs from retail's
(labelled by value, tools/alloctrace.py; the allocator model, tools/colsim.py on the traced float
interference graph, reproduced every count). The table is self-contained: VARIANTS maps a name to
(helper, function) text, the function text carrying its own pragma lines, and REPL replaces the
current helper and the function with its pragma lines.

Kept: 'kept60' (0 rows, gap 68): row 0 read into locals a00, a01, a02 (in that order), r03 assigned
to a declared local inside its argument, d read in r21 and r11, `#pragma opt_dead_assignments off`
round the function. The base of each family is wave 59's 'kept' (35 rows, gap 65, 13 wrong).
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
KEPT59_D = {'r21': [('d', 0, 1)], 'r11': [('d', 0, 2)], 'r20': [('d', 1, 0)]}
KD = {'r21': [('d', 0, 1)], 'r11': [('d', 0, 2)]}
DA = ['opt_dead_assignments']
TRL = ''.join('    float a%d3 = M(c, %d, 3);\n' % (i, i) for i in range(3))


def r0(order='012'):
    """Row 0 read into locals a0<k> in the given order."""
    return ''.join('    float a0%s = M(c, 0, %s);\n' % (k, k) for k in order)


DEAD3 = '    float u = M(c, 0, 0);\n    u = M(c, 0, 1);\n    u = M(c, 0, 2);\n'  # one dead local reused
DEAD2 = '    float u0 = M(c, 0, 0);\n    float u1 = M(c, 0, 1);\n    u1 = M(c, 0, 2);\n'
DEADS = '    float u0 = M(c, 0, 0);\n    float u1 = M(c, 0, 1);\n    float u2 = M(c, 0, 2);\n'


def variant(reads=None, locals_='tr', extra='', extra_pos='after_locals', pragma=None, locs=(), assign=(), comma=False,
            row0loc=False, det='DeterminantRow0(c, m)', tr=True):
    """(helper, function). reads: {result: [(alias, row, column), ...]} entries read through another
    alias; locals_: the declarations after inv ('tr' = the translation locals, or the text itself);
    extra: statements put after the determinant ('after_det') or after the locals; row0loc: the
    results read row 0 from the locals a00/a01/a02; locs: results computed into locals before the
    call; tr: m03/m13/m23 read from the locals a03/a13/a23; assign: results assigned to a declared local inside their argument ((r = ...), or with
    comma, (r = ..., r)); pragma: optimizer pragmas set off round the function."""
    reads = KEPT59_D if reads is None else reads
    helper = 'inline void SetValuesReversed(Mtx34f *m, %s) {\n%s}\n' % (
        ', '.join('float %s' % r for r in ROWREV), ''.join('    M(m, %s, %s) = %s;\n' % (r[1], r[2], r) for r in RES))
    fn = 'void fn_8040BCD4(Mtx34f *m) {\n    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n'
    fn += '    float det = %s;\n' % det
    if extra_pos == 'after_det':
        fn += extra
    fn += '    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n'
    fn += TRL if locals_ == 'tr' else locals_
    if extra_pos == 'after_locals':
        fn += extra

    def expr(r):
        x = re.sub(r'M\(c, (\d), 3\)', r'a\g<1>3', COF[r]) if tr else COF[r]
        for alias, i, j in reads.get(r, []):
            x = x.replace('M(c, %d, %d)' % (i, j), 'M(%s, %d, %d)' % (alias, i, j), 1)
        if row0loc:
            x = re.sub(r'M\(c, 0, (\d)\)', r'a0\g<1>', x)
        return 'inv * ' + x
    for r in locs:
        fn += '    float %s = %s;\n' % (r, expr(r))
    for r in assign:
        fn += '    float %s;\n' % r
    args = []
    for r in ROWREV:
        if r in locs:
            args.append(r)
        elif r in assign:
            args.append('(%s = %s, %s)' % (r, expr(r), r) if comma else '(%s = %s)' % (r, expr(r)))
        else:
            args.append(expr(r))
    fn += '    SetValuesReversed(m, %s);\n}\n' % ', '.join(args)
    if pragma:
        fn = ''.join('#pragma %s off\n' % p for p in pragma) + fn + ''.join('#pragma %s reset\n' % p for p in pragma)
    return helper, fn


K = dict(locals_=r0() + TRL, row0loc=True, reads=KD, assign=['r03'], pragma=DA)  # the kept shape


def _k(**kw):
    d = dict(K)
    d.update(kw)
    return variant(**d)


VARIANTS = {
    # wave 59's shape and the pragma alone
    'kept59': variant(),                                              # 35 rows, gap 65, 13 wrong
    'kept59_da': variant(pragma=DA),                                  # 31, 67, 11 (r00/r01 next to the locals)
    # dead reads of row 0 kept by the pragma (deleted before allocation; they number row 0)
    'dead3': variant(extra=DEAD3, pragma=DA),                         # 5, 69, 2 (R03, m01*m10)
    'dead3_np': variant(extra=DEAD3),                                 # 35, 65, 13 (deleted before numbering)
    'dead3_afterdet': variant(extra=DEAD3, extra_pos='after_det', pragma=DA),  # 5, 69, 2
    'dead_sep': variant(extra=DEADS, pragma=DA),                      # 5, 67, 2
    'dead_void': variant(extra=DEADS.replace('float u0 = ', '(void)').replace('float u1 = ', '(void)')
                         .replace('float u2 = ', '(void)'), pragma=DA, assign=['r03']),   # 26, 67, 9
    'dead_sum': variant(extra='    float u = M(c, 0, 0) + M(c, 0, 1) + M(c, 0, 2);\n', pragma=DA),  # 141 instructions
    'dead3_r03': variant(extra=DEAD3, pragma=DA, assign=['r03']),     # 0 rows, gap 69
    'dead3_r03loc': variant(extra=DEAD3, pragma=DA, locs=['r03']),    # 9, 68, 4 (r00-r02 forwarded)
    'dead3_r03_kd': variant(extra=DEAD3, pragma=DA, assign=['r03'], reads=KD),  # 0, 70
    'dead3_r03_nod': variant(extra=DEAD3, pragma=DA, assign=['r03'], reads={}),  # 9, 72, 4
    'dead2_r03': variant(extra=DEAD2, pragma=DA, assign=['r03']),     # 0, 68
    'deads_r03': variant(extra=DEADS, pragma=DA, assign=['r03']),     # 0, 67
    'dead3_notr': variant(extra=DEAD3, pragma=DA, locals_='', tr=False),        # 45, 72, 18
    # row 0 in locals (kept family)
    'kept60': variant(**K),                                           # 0 rows, gap 68 (KEPT)
    'r0_np': _k(pragma=None),                                         # 19, 65, 9 (r00 forwarded, r03 in the parameter)
    'r0_np_noassign': _k(pragma=None, assign=()),                     # 19, 65, 9
    'r0_noassign': _k(assign=()),                                     # 5, 68, 2 (R03, m01*m10)
    'r0_kd59': _k(reads=KEPT59_D),                                    # 0, 67 (d read in r20 too)
    'r0_kd59_np': _k(reads=KEPT59_D, pragma=None),                    # 9, 65, 4
    'r0_r21only': _k(reads={'r21': [('d', 0, 1)]}),                   # 5, 69, 2
    'r0_r11only': _k(reads={'r11': [('d', 0, 2)]}),                   # 4, 69, 2
    'r0_nod': _k(reads={}),                                           # 9, 70, 4
    'r0_mreads': _k(reads={'r21': [('m', 0, 1)], 'r11': [('m', 0, 2)]}),  # 139 instructions
    'r0_r03loc': _k(assign=(), locs=['r03']),                         # 9, 67, 4 (r00-r02 forwarded)
    'r0_comma': _k(comma=True),                                       # 138 instructions
    'r0_tr_first': _k(locals_=TRL + r0()),                            # 0, 68
    'r0_before_test': _k(locals_=TRL, extra=r0(), extra_pos='after_det'),  # 0, 68
    'r0_210': _k(locals_=r0('210') + TRL),                            # 17, 68, 3
    'r0_102': _k(locals_=r0('102') + TRL),                            # 18, 68, 4
    'r0_021': _k(locals_=r0('021') + TRL),                            # 19, 68, 4
    'r0_120': _k(locals_=r0('120') + TRL),                            # 28, 68, 6
    'r0_201': _k(locals_=r0('201') + TRL),                            # 26, 68, 5
    'r0_trm': _k(locals_=r0() + TRL.replace('M(c,', 'M(m,')),          # 0, 68 (translation read through m)
    'r0_detm': _k(det='Determinant(m)'),                              # 62, 65, 21
    'r0_detcc': _k(det='DeterminantRow0(c, c)'),                      # 138 instructions
    'r0_r0m': _k(locals_=r0().replace('M(c,', 'M(m,') + TRL),         # 144 instructions
}
RESULTS = {
    # name: (rows, instructions, gap, wrong)
    'kept59': (35, 137, 65, 13), 'kept59_da': (31, 137, 67, 11), 'dead3': (5, 137, 69, 2),
    'dead3_np': (35, 137, 65, 13), 'dead3_afterdet': (5, 137, 69, 2), 'dead_sep': (5, 137, 67, 2),
    'dead_void': (26, 137, 67, 9), 'dead_sum': (144, 141, 67, None), 'dead3_r03': (0, 137, 69, 0),
    'dead3_r03loc': (9, 137, 68, 4), 'dead3_r03_kd': (0, 137, 70, 0), 'dead3_r03_nod': (9, 137, 72, 4),
    'dead2_r03': (0, 137, 68, 0), 'deads_r03': (0, 137, 67, 0), 'dead3_notr': (45, 137, 72, 18),
    'kept60': (0, 137, 68, 0), 'r0_np': (19, 137, 65, 9), 'r0_np_noassign': (19, 137, 65, 9),
    'r0_noassign': (5, 137, 68, 2), 'r0_kd59': (0, 137, 67, 0), 'r0_kd59_np': (9, 137, 65, 4),
    'r0_r21only': (5, 137, 69, 2), 'r0_r11only': (4, 137, 69, 2), 'r0_nod': (9, 137, 70, 4),
    'r0_mreads': (14, 139, 68, None), 'r0_r03loc': (9, 137, 67, 4), 'r0_comma': (80, 138, 69, None),
    'r0_tr_first': (0, 137, 68, 0), 'r0_before_test': (0, 137, 68, 0), 'r0_210': (17, 137, 68, 3),
    'r0_102': (18, 137, 68, 4), 'r0_021': (19, 137, 68, 4), 'r0_120': (28, 137, 68, 6),
    'r0_201': (26, 137, 68, 5), 'r0_trm': (0, 137, 68, 0), 'r0_detm': (62, 137, 65, 21),
    'r0_detcc': (79, 138, 67, None), 'r0_r0m': (119, 144, 65, None),
}
# Also measured (wave 60 harness, build/t in the worktree): all twelve entries in locals after the test
# (any of three declaration orders): 31 rows, gap 41, 22 wrong.

_SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'Game', 'SonicteamMatrix.cpp'),
            encoding='utf-8').read().replace('\r\n', '\n')
_H = _SRC.find('inline void SetValuesReversed(')
_F = _SRC.find('#pragma opt_dead_assignments off\nvoid fn_8040BCD4(Mtx34f *m) {', _H)
_E = '#pragma opt_dead_assignments reset\n'
OLD = (_SRC[_H:_SRC.index('\n}\n', _H) + 3], _SRC[_F:_SRC.index(_E, _F) + len(_E)]) if _H >= 0 and _F >= 0 else None
REPL = {k: [(OLD[0], h), (OLD[1], f)] for k, (h, f) in VARIANTS.items()} if OLD else {}
