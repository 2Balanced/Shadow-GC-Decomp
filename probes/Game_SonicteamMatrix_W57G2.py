"""Wave 57 (agent G2): fn_8040BCD4 under per-function optimization levels and source shapes."""
SCORE = ['fn_8040BCD4']
A = 'void fn_8040BCD4(Mtx34f *m) {'
E = '    SetValues(m, r00, r01, r02, r03, r10, r11, r12, r13, r20, r21, r22, r23);\n}\n'
def lvl(n):
    return [(A, '#pragma optimization_level %d\n' % n + A), (E, E + '#pragma optimization_level reset\n')]
REPL = {
    'base': [],
    'l1': lvl(1),
    'l2': lvl(2),
    'l3': lvl(3),
}
# l3best: optimization_level 3 with the declaration and statement orders a hill climb found
# (build/t/msearch.py, 3 x 500 rounds): 57 rows, but autowant finds instruction-order conflicts.
L3OLD = 'void fn_8040BCD4(Mtx34f *m) {\n    float r13;\n    float r10;\n    float r22;\n    float r11;\n    float r03;\n    float r12;\n    float r01;\n    float r00;\n    float r20;\n    float r21;\n    float r02;\n    float r23;\n    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n    float det = DeterminantRow0(c, m);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    r21 = inv * -(M(c, 0, 0) * M(c, 2, 1) - M(d, 0, 1) * M(c, 2, 0));\n    r22 = inv * (M(c, 0, 0) * M(c, 1, 1) - M(c, 0, 1) * M(c, 1, 0));\n    r10 = inv * -(M(c, 1, 0) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 0));\n    r03 = inv * -(M(c, 0, 1) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 1) + M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 1) - M(c, 0, 2) * M(c, 1, 1) * M(c, 2, 3) - M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 2));\n    r00 = inv * (M(c, 1, 1) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 1));\n    r02 = inv * (M(c, 0, 1) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 1));\n    r13 = inv * (M(c, 0, 0) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 0) - M(c, 0, 2) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 2));\n    r12 = inv * -(M(c, 0, 0) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 0));\n    r01 = inv * -(M(c, 0, 1) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 1));\n    r23 = inv * -(M(c, 0, 0) * M(c, 1, 1) * M(c, 2, 3) + M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 1) - M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 0) - M(c, 0, 1) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 1));\n    r20 = inv * (M(c, 1, 0) * M(c, 2, 1) - M(c, 1, 1) * M(c, 2, 0));\n    r11 = inv * (M(c, 0, 0) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 0));\n'
L3NEW = 'void fn_8040BCD4(Mtx34f *m) {\n    float r23;\n    float r01;\n    float r03;\n    float r02;\n    float r12;\n    float r22;\n    float r21;\n    float r13;\n    float r11;\n    float r10;\n    float r00;\n    float r20;\n    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n    float det = DeterminantRow0(c, m);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    r21 = inv * -(M(c, 0, 0) * M(c, 2, 1) - M(d, 0, 1) * M(c, 2, 0));\n    r22 = inv * (M(c, 0, 0) * M(c, 1, 1) - M(c, 0, 1) * M(c, 1, 0));\n    r12 = inv * -(M(c, 0, 0) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 0));\n    r11 = inv * (M(c, 0, 0) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 0));\n    r03 = inv * -(M(c, 0, 1) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 1) + M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 1) - M(c, 0, 2) * M(c, 1, 1) * M(c, 2, 3) - M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 2));\n    r20 = inv * (M(c, 1, 0) * M(c, 2, 1) - M(c, 1, 1) * M(c, 2, 0));\n    r13 = inv * (M(c, 0, 0) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 0) - M(c, 0, 2) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 2));\n    r02 = inv * (M(c, 0, 1) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 1));\n    r00 = inv * (M(c, 1, 1) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 1));\n    r01 = inv * -(M(c, 0, 1) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 1));\n    r10 = inv * -(M(c, 1, 0) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 0));\n    r23 = inv * -(M(c, 0, 0) * M(c, 1, 1) * M(c, 2, 3) + M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 1) - M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 0) - M(c, 0, 1) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 1));\n'
REPL['l3best'] = lvl(3) + [(L3OLD, L3NEW)]
# n*: the natural in-place inverse: the nine rotation entries in locals read first, the
# translation column read after the test, the results stored in address order (store) or as
# locals through SetValues (set).
FNOLD = 'void fn_8040BCD4(Mtx34f *m) {\n    float r13;\n    float r10;\n    float r22;\n    float r11;\n    float r03;\n    float r12;\n    float r01;\n    float r00;\n    float r20;\n    float r21;\n    float r02;\n    float r23;\n    const Mtx34f *c = m;\n    const Mtx34f *d = m;\n    float det = DeterminantRow0(c, m);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    r21 = inv * -(M(c, 0, 0) * M(c, 2, 1) - M(d, 0, 1) * M(c, 2, 0));\n    r22 = inv * (M(c, 0, 0) * M(c, 1, 1) - M(c, 0, 1) * M(c, 1, 0));\n    r10 = inv * -(M(c, 1, 0) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 0));\n    r03 = inv * -(M(c, 0, 1) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 1) + M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 1) - M(c, 0, 2) * M(c, 1, 1) * M(c, 2, 3) - M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 2));\n    r00 = inv * (M(c, 1, 1) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 1));\n    r02 = inv * (M(c, 0, 1) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 1));\n    r13 = inv * (M(c, 0, 0) * M(c, 1, 2) * M(c, 2, 3) + M(c, 0, 2) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 2) - M(c, 0, 3) * M(c, 1, 2) * M(c, 2, 0) - M(c, 0, 2) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 2));\n    r12 = inv * -(M(c, 0, 0) * M(c, 1, 2) - M(c, 0, 2) * M(c, 1, 0));\n    r01 = inv * -(M(c, 0, 1) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 1));\n    r23 = inv * -(M(c, 0, 0) * M(c, 1, 1) * M(c, 2, 3) + M(c, 0, 1) * M(c, 1, 3) * M(c, 2, 0) + M(c, 0, 3) * M(c, 1, 0) * M(c, 2, 1) - M(c, 0, 3) * M(c, 1, 1) * M(c, 2, 0) - M(c, 0, 1) * M(c, 1, 0) * M(c, 2, 3) - M(c, 0, 0) * M(c, 1, 3) * M(c, 2, 1));\n    r20 = inv * (M(c, 1, 0) * M(c, 2, 1) - M(c, 1, 1) * M(c, 2, 0));\n    r11 = inv * (M(c, 0, 0) * M(c, 2, 2) - M(c, 0, 2) * M(c, 2, 0));\n    SetValues(m, r00, r01, r02, r03, r10, r11, r12, r13, r20, r21, r22, r23);\n}\n'
REPL['n_store'] = [(FNOLD, 'void fn_8040BCD4(Mtx34f *m) {\n    float a00 = M(m, 0, 0);\n    float a01 = M(m, 0, 1);\n    float a02 = M(m, 0, 2);\n    float a10 = M(m, 1, 0);\n    float a11 = M(m, 1, 1);\n    float a12 = M(m, 1, 2);\n    float a20 = M(m, 2, 0);\n    float a21 = M(m, 2, 1);\n    float a22 = M(m, 2, 2);\n    float det = a00 * (a11 * a22 - a12 * a21) + a01 * (a12 * a20 - a10 * a22) + a02 * (a10 * a21 - a11 * a20);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    float a03 = M(m, 0, 3);\n    float a13 = M(m, 1, 3);\n    float a23 = M(m, 2, 3);\n    M(m, 0, 0) = inv * (a11 * a22 - a12 * a21);\n    M(m, 0, 1) = inv * -(a01 * a22 - a02 * a21);\n    M(m, 0, 2) = inv * (a01 * a12 - a02 * a11);\n    M(m, 0, 3) = inv * -(a01 * a12 * a23 + a02 * a13 * a21 + a03 * a11 * a22 - a03 * a12 * a21 - a02 * a11 * a23 - a01 * a13 * a22);\n    M(m, 1, 0) = inv * -(a10 * a22 - a12 * a20);\n    M(m, 1, 1) = inv * (a00 * a22 - a02 * a20);\n    M(m, 1, 2) = inv * -(a00 * a12 - a02 * a10);\n    M(m, 1, 3) = inv * (a00 * a12 * a23 + a02 * a13 * a20 + a03 * a10 * a22 - a03 * a12 * a20 - a02 * a10 * a23 - a00 * a13 * a22);\n    M(m, 2, 0) = inv * (a10 * a21 - a11 * a20);\n    M(m, 2, 1) = inv * -(a00 * a21 - a01 * a20);\n    M(m, 2, 2) = inv * (a00 * a11 - a01 * a10);\n    M(m, 2, 3) = inv * -(a00 * a11 * a23 + a01 * a13 * a20 + a03 * a10 * a21 - a03 * a11 * a20 - a01 * a10 * a23 - a00 * a13 * a21);\n}\n')]
REPL['n_set'] = [(FNOLD, 'void fn_8040BCD4(Mtx34f *m) {\n    float a00 = M(m, 0, 0);\n    float a01 = M(m, 0, 1);\n    float a02 = M(m, 0, 2);\n    float a10 = M(m, 1, 0);\n    float a11 = M(m, 1, 1);\n    float a12 = M(m, 1, 2);\n    float a20 = M(m, 2, 0);\n    float a21 = M(m, 2, 1);\n    float a22 = M(m, 2, 2);\n    float det = a00 * (a11 * a22 - a12 * a21) + a01 * (a12 * a20 - a10 * a22) + a02 * (a10 * a21 - a11 * a20);\n    if (det == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / det;\n    float a03 = M(m, 0, 3);\n    float a13 = M(m, 1, 3);\n    float a23 = M(m, 2, 3);\n    float r00 = inv * (a11 * a22 - a12 * a21);\n    float r01 = inv * -(a01 * a22 - a02 * a21);\n    float r02 = inv * (a01 * a12 - a02 * a11);\n    float r03 = inv * -(a01 * a12 * a23 + a02 * a13 * a21 + a03 * a11 * a22 - a03 * a12 * a21 - a02 * a11 * a23 - a01 * a13 * a22);\n    float r10 = inv * -(a10 * a22 - a12 * a20);\n    float r11 = inv * (a00 * a22 - a02 * a20);\n    float r12 = inv * -(a00 * a12 - a02 * a10);\n    float r13 = inv * (a00 * a12 * a23 + a02 * a13 * a20 + a03 * a10 * a22 - a03 * a12 * a20 - a02 * a10 * a23 - a00 * a13 * a22);\n    float r20 = inv * (a10 * a21 - a11 * a20);\n    float r21 = inv * -(a00 * a21 - a01 * a20);\n    float r22 = inv * (a00 * a11 - a01 * a10);\n    float r23 = inv * -(a00 * a11 * a23 + a01 * a13 * a20 + a03 * a10 * a21 - a03 * a11 * a20 - a01 * a10 * a23 - a00 * a13 * a21);\n    SetValues(m, r00, r01, r02, r03, r10, r11, r12, r13, r20, r21, r22, r23);\n}\n')]
def prag(name, *ps):
    on = ''.join('#pragma %s\n' % p for p in ps)
    off = ''.join('#pragma %s reset\n' % p.split()[0] for p in ps)
    new = REPL[name][0][1]
    return [(FNOLD, on + new + off)]
for nm in ['n_store', 'n_set']:
    REPL[nm + '_cs'] = prag(nm, 'opt_common_subs off')
    REPL[nm + '_l3'] = prag(nm, 'optimization_level 3')
    REPL[nm + '_l2'] = prag(nm, 'optimization_level 2')
    REPL[nm + '_pr'] = prag(nm, 'opt_propagation off')
    REPL[nm + '_lt'] = prag(nm, 'opt_lifetimes off')
import re as _re
def nbody(kind, det, locs, extra_pre=''):
    st = {}
    for l in FNOLD.split('\n'):
        mm = _re.match(r'    (r\d\d) = (.*);$', l)
        if mm:
            st[mm.group(1)] = _re.sub(r'M\([cd], (\d), (\d)\)', lambda x: 'a%s%s' % (x.group(1), x.group(2)), mm.group(2))
    order = ['r00','r01','r02','r03','r10','r11','r12','r13','r20','r21','r22','r23']
    L = ['void fn_8040BCD4(Mtx34f *m) {', extra_pre + '    float det = %s;' % det, '    if (det == 0.0f) {\n        return;\n    }', '    float inv = 1.0f / det;']
    for a in locs:
        L.append('    float %s = M(m, %s, %s);' % (a, a[1], a[2]))
    if kind == 'store':
        for r in order:
            L.append('    M(m, %s, %s) = %s;' % (r[1], r[2], st[r]))
    else:
        for r in order:
            L.append('    float %s = %s;' % (r, st[r]))
        L.append('    SetValues(m, %s);' % ', '.join(order))
    L.append('}\n')
    return '\n'.join(L)
ALL12 = ['a00','a01','a02','a03','a10','a11','a12','a13','a20','a21','a22','a23']
REPL['n2_store'] = [(FNOLD, nbody('store', 'Determinant(m)', ALL12))]
REPL['n2_set'] = [(FNOLD, nbody('set', 'Determinant(m)', ALL12))]
CDECL = '    const Mtx34f *c = m;\n'
REPL['n3_store'] = [(FNOLD, nbody('store', 'Determinant(c)', ALL12, CDECL))]
ROT9 = ['a00','a01','a02','a10','a11','a12','a20','a21','a22']
TR3 = ['a03','a13','a23']
def pre(locs):
    return ''.join('    float %s = M(m, %s, %s);\n' % (a, a[1], a[2]) for a in locs)
REPL['n4_store'] = [(FNOLD, nbody('store', 'Determinant(m)', TR3, pre(ROT9)))]
REPL['n4_set'] = [(FNOLD, nbody('set', 'Determinant(m)', TR3, pre(ROT9)))]
REPL['n4_rowdet'] = [(FNOLD, nbody('store', 'DeterminantRow0(m, m)', TR3, pre(ROT9)))]
