"""Wave 56 (agent S1): ScreenReport's clear loop with a second strength-reduced product of i / 8.

GC/1.2.5n value numbering (pass 2, 0x51eb60) only tries to reuse a constant for a destination in
[first @-temp, register counter after code generation]; strength reduction's first new register
is exactly that upper bound, so the clear loop's `LI new,0` (24 * (i / 8), the first product) is
rewritten to `MR new,@T` against the dead start of the i / 8 induction and coalesced into it (an
early, two-node value). A dead product of i / 8 with another multiplier, processed first, takes
the bound instead, so 24 * (i / 8) is numbered past it and stays one late LI."""
SCORE = ['ScreenReport']
D0 = '    u32 i;\n    s32 xpos;\n    u8 *ptr;\n'
D1 = '    u8 *ptr;\n    u32 i;\n    s32 xpos;\n'
CL = '            j = 24 * (i / 8) + (i % 8);\n            image[j + 0] = 0;'
SIG = 'static void ScreenReport(void *xfb,'
PRE = '/* Draws `string` with the IPL font'
END = '\nstatic void ConfigureVideo('
PD = [(PRE, '#pragma opt_dead_assignments off\n' + PRE), (END, '\n#pragma opt_dead_assignments reset\n' + END)]


def dead(stmt, first=True, pragma=True):
    r = [(D0, D1) if first else (D0, D0)]
    r.append((CL, '            ' + stmt + '\n' + CL))
    return r + (PD if pragma else [])


REPL = {
    'pd_only': [(D0, D1)] + PD,
    'k3': dead('k = 3 * (i / 8);'),
    'j3': dead('j = 3 * (i / 8);'),
    'n3': dead('n = 3 * (i / 8);'),
    'texel3': dead('texel = 3 * (i / 8);'),
    'k3_nopf': dead('k = 3 * (i / 8);', first=False),
    'k3_nopd': dead('k = 3 * (i / 8);', pragma=False),
}
# Keep the dead product alive past the front end without the pragma (its dead IV starts renumber
# the whole function): a later read of k that only the back end can drop.
KL = '            for (k = 0; k < 24; ++k) {'
REPL['pf'] = [(D0, D1)]
for _n, _init in (('k3_ksub', 'k - k'), ('k3_kmul', 'k * 0'), ('k3_kand', 'k & 0'), ('k3_kxor', 'k ^ k')):
    REPL[_n] = dead('k = 3 * (i / 8);', pragma=False) + [(KL, KL.replace('k = 0;', 'k = %s;' % _init))]
# The pragma scoped to statements: does GC/1.2.5n read it per statement or per function?
CLR = '        for (i = 0; i < 24; ++i) {\n            j = 24 * (i / 8) + (i % 8);\n            image[j + 0] = 0;'
CALL = '        string = fn_8037490C(string, image, 0, 6, &width);'
OFF, RST = '#pragma opt_dead_assignments off\n', '#pragma opt_dead_assignments reset\n'
REPL['k3_scoped'] = dead('k = 3 * (i / 8);', pragma=False) + [
    ('        for (i = 0; i < 24; ++i) {\n            k = 3', OFF + '        for (i = 0; i < 24; ++i) {\n            k = 3'),
    (CALL, RST + CALL)]
REPL['k3_head'] = dead('k = 3 * (i / 8);', pragma=False) + [('    u32 image[24 / 8 * 24];\n', '    u32 image[24 / 8 * 24];\n' + OFF)]
REPL['k3_tail'] = dead('k = 3 * (i / 8);', pragma=False) + [('        xpos += width;\n    }\n}', '        xpos += width;\n    }\n' + OFF + '}\n' + RST)]
# A fresh local for the dead product (k as the target splits the glyph loop's k), pragma on.
def dvar(pos, mul='3 * (i / 8)'):
    r = dead('d = %s;' % mul)
    if pos == 'first':
        r.append((D1, '    u32 d;\n' + D1))
    elif pos == 'afteri':
        r.append(('    u32 i;\n    s32 xpos;\n', '    u32 i;\n    u32 d;\n    s32 xpos;\n'))
    elif pos == 'last':
        r.append(('    u32 n;\n', '    u32 n;\n    u32 d;\n'))
    elif pos == 'end':
        r.append(('    s32 unused1;\n', '    s32 unused1;\n    u32 d;\n'))
    return r
for _p in ('first', 'afteri', 'last', 'end'):
    REPL['d3_' + _p] = dvar(_p)
REPL['d5_last'] = dvar('last', '(i / 8) * 5')

# Results (rows against retail, 247 instructions each): pf 101, pd_only 113, k3 197, k3_nopf 197,
# j3/n3/texel3 187, d3_first/afteri/last/end 187, d5_last 187, k3_nopd 101, k3_ksub/kmul/kand/kxor
# 101, k3_scoped 101 (no effect: the pragma is read once per function), k3_head/k3_tail 197.
# Micro harness (the clear loop alone as `void f(u32 *image)`, build/t/mh3.py in the S1 worktree):
# a dead `d = 3 * (i / 8);` BEFORE j with opt_dead_assignments off drops the copy (`LI 132,0`, i in
# r4 and the induction in r5 as retail; +2 instructions only from the harness's register pressure);
# after the stores it keeps the copy (the derived list is walked in use order); without the pragma
# d = 3 * (i / 8), d = (i / 8) * 5 and j = 3 * (i / 8) are deleted by the front end (identical IR);
# d = i * 5 / i * 3 is reduced by the front end itself (dead starts left, copy kept); d read after
# the loop keeps it live (117 instructions). Proof run (no source form): the pointer first plus a
# debugger patch of v73's immediate before value-numbering pass 2 (build/t/tp.py) links with the
# unit flipped to main.dol: OK.
