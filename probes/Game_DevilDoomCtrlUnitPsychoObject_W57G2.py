"""Wave 57 (agent G2): optimization_level around Tick, with and without a named table pointer."""
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
A = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
E = '    return false;\n}\n\n// fn_80324070: update angles'
def lvl(n):
    return [(A, '#pragma optimization_level %d\n' % n + A),
            (E, E.replace('}\n', '}\n#pragma optimization_level reset\n', 1))]
G1 = '''        first = lbl_8050D710[0];
        count = lbl_8055C970[m_owner->m_healthLevel][1];
        total += count;
        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));
        }
        first2 = first + lbl_8050D710[1];'''
P1 = '''        types = lbl_8050D710;
        first = types[0];
        count = lbl_8055C970[m_owner->m_healthLevel][1];
        total += count;
        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(types[1] * fn_8040EE90())));
        }
        first2 = first + types[1];'''
D = '        int first;\n        int first2;\n'
DP = '        int first;\n        const s32 *types;\n        int first2;\n'
REPL = {
    'base': [],
    'l1': lvl(1),
    'l2': lvl(2),
    'l3': lvl(3),
    'p': [(G1, P1), (D, DP)],
    'p_l1': lvl(1) + [(G1, P1), (D, DP)],
    'p_l2': lvl(2) + [(G1, P1), (D, DP)],
    'p_l3': lvl(3) + [(G1, P1), (D, DP)],
}
def grp1(init, f0, f1, f1b, decl):
    return [(G1, G1.replace('        first = lbl_8050D710[0];', init + '        first = %s;' % f0)
                   .replace('first + (int)(lbl_8050D710[1]', 'first + (int)(%s' % f1)
                   .replace('first2 = first + lbl_8050D710[1];', 'first2 = first + %s;' % f1b)),
            (D, '        int first;\n' + decl + '        int first2;\n')]
REPL.update({
    'ref': grp1('        const s32 (&types)[4] = lbl_8050D710;\n', 'types[0]', 'types[1]', 'types[1]', ''),
    'cp': grp1('        types = &lbl_8050D710[0];\n', 'types[0]', 'types[1]', 'types[1]', '        const s32 *const_types;\n'.replace('const_types', 'types')),
    'inc': grp1('        types = lbl_8050D710;\n', '*types++', '*types', '*types++', '        const s32 *types;\n'),
    'inc2': grp1('        types = lbl_8050D710;\n', '*types', 'types[1]', 'types[1]', '        const s32 *types;\n') ,
    'nc': grp1('        types = (s32 *)lbl_8050D710;\n', 'types[0]', 'types[1]', 'types[1]', '        s32 *types;\n'),
    'long': [(D, '        long first;\n        int first2;\n')],
    's32': [(D, '        s32 first;\n        int first2;\n')],
    'u32': [(D, '        u32 first;\n        int first2;\n')],
})
GALL = '        first = lbl_8050D710[0];\n        count = lbl_8055C970[m_owner->m_healthLevel][1];\n        total += count;\n        for (; count != 0; count--) {\n            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(\n                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));\n        }\n        first2 = first + lbl_8050D710[1];\n        count = lbl_8055C970[m_owner->m_healthLevel][2];\n        total += count;\n        for (; count != 0; count--) {\n            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(\n                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));\n        }\n        first3 = first2 + lbl_8050D710[2];\n        count = lbl_8055C970[m_owner->m_healthLevel][3];\n        total += count;\n        for (; count != 0; count--) {\n            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(\n                                     m_owner, &list, first3 + (int)(lbl_8050D710[3] * fn_8040EE90())));\n        }\n'
LOOP = '''        first = lbl_8050D710[0];
        for (int g = 1; g < 4; g++) {
            count = lbl_8055C970[m_owner->m_healthLevel][g];
            total += count;
            for (; count != 0; count--) {
                fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                         m_owner, &list, first + (int)(lbl_8050D710[g] * fn_8040EE90())));
            }
            first += lbl_8050D710[g];
        }
'''
REPL.update({
    'gloop': [(GALL, LOOP)],
    'gloop_u': [(GALL, LOOP), (A, '#pragma opt_unroll_loops on\n' + A)],
})
