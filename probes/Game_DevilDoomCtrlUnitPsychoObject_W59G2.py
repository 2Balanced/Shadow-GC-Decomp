"""Wave 59 (agent G2): Tick. Dead assignments under opt_dead_assignments off (wave 58 lever)."""
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
A = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
E = '    return false;\n}\n\n// fn_80324070: update angles'
PR0 = [(A, '#pragma opt_dead_assignments off\n' + A),
       (E, E.replace('}\n', '}\n#pragma opt_dead_assignments reset\n', 1))]
# under the pragma element.get() keeps its result as one more neighbour of this
PX = [('            fn_80425E4C(element.get(), &position);', '            fn_80425E4C(element.px, &position);')]
PR = PR0 + PX
F2 = '        first2 = first + lbl_8050D710[1];\n'
F3 = '        first3 = first2 + lbl_8050D710[2];\n'
L3 = '''                                     m_owner, &list, first3 + (int)(lbl_8050D710[3] * fn_8040EE90())));
        }
'''
L2 = '''                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));
        }
'''
L1 = '''                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));
        }
'''
LT = '        left = total;\n'
SH = '            row = 1 - row;\n        }\n'


def after(anchor, text):
    return [(anchor, anchor + text)]


REPL = {
    'base': [],
    'pragma': PR0,
    'px': PX,
    'pragma_px': PR,
    'd_first': PR + after(F2, '        first = 0;\n'),
    'd_first2': PR + after(F3, '        first2 = 0;\n'),
    'd_first3': PR + after(L3, '        first3 = 0;\n'),
    'd_cnt1': PR + after(L1, '        count = 0;\n'),
    'd_cnt2': PR + after(L2, '        count = 0;\n'),
    'd_cnt3': PR + after(L3, '        count = 0;\n'),
    'd_total': PR + after(LT, '        total = 0;\n'),
    'd_rowleft': PR + after(SH, '        row = 0;\n'),
}

F0 = '        first = lbl_8050D710[0];\n'
C1 = '        count = lbl_8055C970[m_owner->m_healthLevel][1];\n'
T1 = '        total += count;\n'
REPL.update({
    'g1_cf': [(F0 + C1, C1 + F0)],
    'g1_ctf': [(F0 + C1 + T1, C1 + T1 + F0)],
})


def prag(*names):
    on = ''.join('#pragma %s off\n' % n for n in names)
    off = ''.join('#pragma %s reset\n' % n for n in names)
    return [(A, on + A), (E, E.replace('}\n', '}\n' + off, 1))]


REPL.update({
    'prop': prag('opt_propagation'),
    'prop_px': prag('opt_propagation') + PX,
    'prop_da_px': prag('opt_propagation', 'opt_dead_assignments') + PX,
    'cse_px': prag('opt_common_subs') + PX,
    'life_px': prag('opt_lifetimes') + PX,
})

PP = prag('opt_propagation') + PX
D = '        int first;\n        int first2;\n        int first3;\n        int count;\n'
G2L = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));
        }
        first3 = first2 + lbl_8050D710[2];
'''
G2T = G2L.replace('lbl_8050D710[2]', 'types[2]')


def decl(where):
    lines = D.splitlines(True)
    lines.insert(where, '        const s32 *types;\n')
    return [(D, ''.join(lines))]


for w in range(5):
    REPL['t2_d%d' % w] = PP + decl(w) + [(F2, F2 + '        types = lbl_8050D710;\n'), (G2L, G2T)]
    REPL['t2b_d%d' % w] = PP + decl(w) + [(F2, '        types = lbl_8050D710;\n' + F2), (G2L, G2T)]

PPD = prag('opt_propagation', 'opt_dead_assignments') + PX
C2T2 = '        count = lbl_8055C970[m_owner->m_healthLevel][2];\n        total += count;\n'
for w in (0, 2, 4):
    # types set after group 2's count (its lis is then created after the count temporaries)
    REPL['t3_d%d' % w] = PP + decl(w) + [(C2T2, C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2T)]
    REPL['t3k_d%d' % w] = PPD + decl(w) + [(C2T2, C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2T + '        types = 0;\n')]
    REPL['t3j_d%d' % w] = PPD + decl(w) + [(C2T2, '        types = 0;\n' + C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2T)]

T3 = decl(0) + [(C2T2, C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2T)]
for combo in (('opt_propagation', 'opt_lifetimes'), ('opt_propagation', 'opt_common_subs'),
              ('opt_propagation', 'opt_dead_assignments', 'opt_lifetimes'),
              ('opt_propagation', 'opt_dead_assignments', 'opt_common_subs'),
              ('opt_propagation', 'opt_dead_assignments', 'opt_lifetimes', 'opt_common_subs'),
              ('opt_lifetimes',), ('opt_common_subs',)):
    nm = 'c_' + '_'.join(c.split('_')[1][:4] for c in combo)
    REPL[nm] = prag(*combo) + PX
    REPL[nm + '_t'] = prag(*combo) + PX + T3

GET = '            fn_80425E4C(element.get(), &position);'
for nm, sp in (('star', '            fn_80425E4C(&*element, &position);'),
               ('arrow', '            fn_80425E4C(element.operator->(), &position);')):
    REPL['g_' + nm] = [(GET, sp)]
    REPL['g_' + nm + '_da'] = PR0 + [(GET, sp)]
    REPL['g_' + nm + '_pr'] = prag('opt_propagation') + [(GET, sp)]

# B17: a dead load from the count table (uses the table's addi, so that addi frees something)
CT1 = C1 + T1
REPL.update({
    'a_l1': PR + [(CT1, CT1 + '        left = lbl_8055C970[0][1];\n')],
    'a_l0': PR + [(CT1, CT1 + '        left = lbl_8055C970[0][0];\n')],
    'a_l1b': PR + [(C1, C1 + '        left = lbl_8055C970[0][1];\n')],
    # B39: dead uses of group 2's table address after first3
    'b_ld1': PR + [(F3, F3 + '        row = lbl_8050D710[1];\n')],
    'b_ad1': PR + [(F3, F3 + '        row = (int)&lbl_8050D710[1];\n')],
    'b_ad2': PR + [(F3, F3 + '        row = (int)&lbl_8050D710[1];\n        left = (int)&lbl_8050D710[3];\n')],
    'b_ad2t': PR + [(F3 + '        count = lbl_8055C970[m_owner->m_healthLevel][3];\n        total += count;\n',
                     F3 + '        count = lbl_8055C970[m_owner->m_healthLevel][3];\n        total += count;\n'
                     '        row = (int)&lbl_8050D710[1];\n        left = (int)&lbl_8050D710[3];\n')],
})

WH = '        while (nodes[0] != 0 || nodes[1] != 0) {'
REPL.update({
    'pxfor': PR + [(WH, '        for (; nodes[0] != 0 || nodes[1] != 0;) {')],
    'pxfor0': PX + [(WH, '        for (; nodes[0] != 0 || nodes[1] != 0;) {')],
})

C3T3 = '        count = lbl_8055C970[m_owner->m_healthLevel][3];\n        total += count;\n'
for k in range(4):
    REPL['e_f2_%d' % k] = PR + [(F3, F3 + '        first2 = lbl_8050D710[%d];\n' % k)]
    REPL['e_f2t_%d' % k] = PR + [(C3T3, C3T3 + '        first2 = lbl_8050D710[%d];\n' % k)]

G2S = '''        for (; count != 0; count--) {
            const s32 *save = types;
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first2 + (int)(types[2] * fn_8040EE90())));
            types = save;
        }
        first3 = first2 + types[2];
'''
for w in (0, 2, 4):
    REPL['s_d%d' % w] = PP + decl(w) + [(C2T2, C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2S)]
    REPL['s0_d%d' % w] = prag('opt_propagation') + decl(w) + [(C2T2, C2T2 + '        types = lbl_8050D710;\n'), (G2L, G2S)]

B1 = '        first2 = ((const u8 *)&lbl_8050D710[2])[%d];\n'
B2 = '        first2 = *(const u8 *)&lbl_8050D710[%d];\n'
B3 = '        first2 = (u8)lbl_8050D710[%d];\n'
REPL.update({
    'f_b1': PR + [(F3, F3 + B1 % 1 + B1 % 2)],
    'f_b0': PR + [(F3, F3 + B1 % 0 + B1 % 3)],
    'f_b2': PR + [(F3, F3 + B2 % 2 + B2 % 2)],
    'f_b3': PR + [(F3, F3 + B3 % 2 + B3 % 2)],
    'f_b1t': PR + [(C3T3, C3T3 + B1 % 1 + B1 % 2)],
})
