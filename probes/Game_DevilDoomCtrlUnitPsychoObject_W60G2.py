"""Wave 60 (agent G2): Tick. Copies of `this` (coalesced into this: neighbours for the values
around them, none for this) and the group-1/group-2 table addresses' push passes."""
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
A = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
E = '    return false;\n}\n\n// fn_80324070: update angles'


def prag(*names):
    on = ''.join('#pragma %s off\n' % n for n in names)
    off = ''.join('#pragma %s reset\n' % n for n in names)
    return [(A, on + A), (E, E.replace('}\n', '}\n' + off, 1))]


PX = [('            fn_80425E4C(element.get(), &position);', '            fn_80425E4C(element.px, &position);')]
PP = prag('opt_propagation') + PX
F2 = '        first2 = first + lbl_8050D710[1];\n'
C2 = '        count = lbl_8055C970[m_owner->m_healthLevel][2];\n'
L2 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));
        }
'''
F3 = '        first3 = first2 + lbl_8050D710[2];\n'
C3 = '        count = lbl_8055C970[m_owner->m_healthLevel][3];\n'
D = '        int first;\n'
SELF = '        DevilDoomCtrlUnit_PsychoObjectControl *self;\n'
REPL = {
    'base': [],
    'pp': PP,
    # self = this before group 2; group 2's loop reads the owner through it
    's_l2': PP + [(D, SELF + D), (F2, F2 + '        self = this;\n'),
                  (L2, L2.replace('m_owner', 'self->m_owner'))],
    's_l2c3': PP + [(D, SELF + D), (F2, F2 + '        self = this;\n'),
                    (L2, L2.replace('m_owner', 'self->m_owner')), (C3, C3.replace('m_owner', 'self->m_owner'))],
    's_l2_np': [(D, SELF + D), (F2, F2 + '        self = this;\n'),
                (L2, L2.replace('m_owner', 'self->m_owner'))],
}
L1 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));
        }
'''
F0 = '        first = lbl_8050D710[0];\n'
REPL.update({
    # no first variable: group 1 reads the first type where it is used
    'nofirst': [(F0, ''), (L1, L1.replace('first +', 'lbl_8050D710[0] +')),
                (F2, '        first2 = lbl_8050D710[0] + lbl_8050D710[1];\n')],
})
L3 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first3 + (int)(lbl_8050D710[3] * fn_8040EE90())));
        }
'''
L0 = '''            for (; count != 0; count--) {
                fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(m_owner, &list, 0));
            }
'''


def objloop(loop, decl):
    """The loop body with the new object in a local of the loop body (decl True) or not."""
    head, rest = loop.split('fn_803358D0(m_owner, new ', 1)
    args, tail = rest.split(');\n', 1)
    ind = head.split('\n')[-1]
    return head + 'DevilDoomCtrlUnit_PsychoObject *object = new ' + args.replace('\n                    ', '\n') + ';\n' + ind + 'fn_803358D0(m_owner, object);\n' + tail


REPL.update({
    'obj1': [(L1, objloop(L1, 1))],
    'obj2': [(L2, objloop(L2, 1))],
    'obj3': [(L3, objloop(L3, 1))],
    'obj0': [(L0, objloop(L0, 1))],
    'obj123': [(L1, objloop(L1, 1)), (L2, objloop(L2, 1)), (L3, objloop(L3, 1))],
    'obj0123': [(L0, objloop(L0, 1)), (L1, objloop(L1, 1)), (L2, objloop(L2, 1)), (L3, objloop(L3, 1))],
})
REPL.update({
    'f_deref': [(F0, '        first = *lbl_8050D710;\n')],
    'f_cast': [(F0, '        first = *(const s32 *)&lbl_8050D710;\n')],
    'f_ref': [(F0, '        first = (&lbl_8050D710[1])[-1];\n')],
})
DF = '        int first;\n        int first2;\n'
G1 = F0 + '''        count = lbl_8055C970[m_owner->m_healthLevel][1];
        total += count;
''' + L1 + F2
G1T = G1.replace(F0, '        types = lbl_8050D710;\n        first = types[0];\n').replace(
    'first + (int)(lbl_8050D710[1]', 'first + (int)(types[1]').replace('first + lbl_8050D710[1]', 'first + types[1]')
REPL.update({
    'tp': PP + [(DF, '        int first;\n        const s32 *types;\n        int first2;\n'), (G1, G1T)],
    'tp_np': [(DF, '        int first;\n        const s32 *types;\n        int first2;\n'), (G1, G1T)],
})
DT = '        int first;\n        const s32 *types;\n        int first2;\n'
L1T = L1.replace('first + (int)(lbl_8050D710[1]', 'first + (int)(types[1]')
SB_END = L1T.replace('        }\n', '            types = lbl_8050D710;\n        }\n')
SB_BEG = L1T.replace('{\n            fn_803358D0', '{\n            types = lbl_8050D710;\n            fn_803358D0', 1)
G1B = G1.replace(F0, '        types = lbl_8050D710;\n        first = types[0];\n').replace('first + lbl_8050D710[1]', 'first + types[1]')
REPL.update({
    'sb_end': [(DF, DT), (G1, G1B.replace(L1, SB_END))],
    'sb_beg': [(DF, DT), (G1, G1B.replace(L1, SB_BEG))],
    'sb_end_pp': PP + [(DF, DT), (G1, G1B.replace(L1, SB_END))],
    'sb_beg_pp': PP + [(DF, DT), (G1, G1B.replace(L1, SB_BEG))],
})
ID = ('// fn_80324070: update angles', '''/* Not the original's code: returns its argument (an identity inline that keeps a copy). */
inline const s32 *SameTypes(const s32 *types) {
    return types;
}

// fn_80324070: update angles''')
TK = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
ID0 = (TK, '''/* Not the original's code: returns its argument (an identity inline that keeps a copy). */
inline const s32 *SameTypes(const s32 *types) {
    return types;
}

''' + TK)
def sb(stmt, where='end'):
    body = L1T.replace('        }\n', '            %s\n        }\n' % stmt) if where == 'end' else \
        L1T.replace('{\n            fn_803358D0', '{\n            %s\n            fn_803358D0' % stmt, 1)
    return [(DF, DT), (G1, G1B.replace(L1, body))]
REPL.update({
    'sb_amp': sb('types = &types[0];'),
    'sb_pe': sb('types += 0;'),
    'sb_self': sb('types = types;'),
    'sb_id': [ID0] + sb('types = SameTypes(types);'),
    'sb_id_pp': [ID0] + PP + sb('types = SameTypes(types);'),
    'sb_amp_b': sb('types = &types[0];', 'beg'),
    'sb_id_b': [ID0] + sb('types = SameTypes(types);', 'beg'),
    'sb_id_pp_b': [ID0] + PP + sb('types = SameTypes(types);', 'beg'),
})
L1C = '''        for (; count != 0; count--) {
            const s32 *t = types;
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(t[1] * fn_8040EE90())));
            types = t;
        }
'''
L1C2 = '''        for (; count != 0; count--) {
            const s32 *t = types;
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(types[1] * fn_8040EE90())));
            types = t;
        }
'''
REPL.update({
    'sbt': [(DF, DT), (G1, G1B.replace(L1, L1C))],
    'sbt_pp': PP + [(DF, DT), (G1, G1B.replace(L1, L1C))],
    'sbt2': [(DF, DT), (G1, G1B.replace(L1, L1C2))],
    'sbt2_pp': PP + [(DF, DT), (G1, G1B.replace(L1, L1C2))],
})
# H1: a named copy of the count table's address (kept under opt_propagation off) gives the count
# addi a successor of its own, so the first scheduling pass puts it ahead of the type addi.
C1 = '        count = lbl_8055C970[m_owner->m_healthLevel][1];\n'
DC = '        int first;\n        const s32 (*counts)[4];\n        int first2;\n'
def cnt(*groups):
    r = [(DF, DC)]
    for c in groups:
        r.append((c, '        counts = lbl_8055C970;\n' + c.replace('lbl_8055C970', 'counts')))
    return r
REPL.update({
    'cnt1': PP + cnt(C1),
    'cnt123': PP + cnt(C1, C2, C3),
    'cnt1_np': cnt(C1),
})
# R4's idea: the group bases as an int array the optimizer splits into registers (numbered by
# their first assignment?).
DFF = '        int first;\n        int first2;\n        int first3;\n'
BODY = G1 + C2 + '        total += count;\n' + L2 + F3 + C3 + '        total += count;\n' + L3
def arr(names, decl):
    def f(s):
        for n, r in names:
            s = s.replace('first%s =' % n, r + ' =').replace('first%s +' % n, r + ' +')
        return s
    return [(DFF, decl), (BODY, f(BODY))]
REPL.update({
    'arr_f': arr([('3', 'firsts[2]'), ('2', 'firsts[1]'), ('', 'firsts[0]')], '        int firsts[3];\n'),
    'arr_f1': arr([('', 'first[0]')], '        int first[1];\n        int first2;\n        int first3;\n'),
})
def arrc(decl_extra=''):
    b = BODY
    parts = b.split('        count = ')
    out = parts[0]
    for i, p in enumerate(parts[1:]):
        out += '        counts[%d] = ' % i + p.replace('total += count;', 'total += counts[%d];' % i).replace(
            'count != 0; count--', 'counts[%d] != 0; counts[%d]--' % (i, i))
    return [(DFF, DFF + '        int counts[3];\n' + decl_extra), (BODY, out)]
REPL.update({
    'arr_c': arrc(),
    'arr_fc': arr([('', 'first[0]')], '        int first[1];\n        int first2;\n        int first3;\n'),
})
REPL['arr_fc'] = [(DFF, '        int first[1];\n        int first2;\n        int first3;\n        int counts[3];\n'),
                  (BODY, arrc()[1][1].replace('first =', 'first[0] =').replace('first +', 'first[0] +'))]
# The brief's stored-back copy: `self` (a copy of this) set twice, before group 2 and group 3, so
# the back end cannot propagate it (two definitions); it reads the owner in loop 2 and group 3.
SELF2 = [(D, SELF + D), (F2, F2 + '        self = this;\n'), (L2, L2.replace('m_owner', 'self->m_owner')),
         (F3, F3 + '        self = this;\n'), (C3, C3.replace('m_owner', 'self->m_owner')),
         (L3, L3.replace('m_owner', 'self->m_owner'))]
REPL.update({
    'self2': SELF2,
    'self2_pp': PP + SELF2,
})
# Results (rows against retail; base 6): pp 6, s_l2 6, s_l2c3 6, s_l2_np 6, nofirst 31, obj1/2/3/0/
# 123/0123 6 (graph identical), f_deref/f_cast/f_ref 6, tp/tp_np 6, sb_end 74, sb_beg 83,
# sb_end_pp 74, sb_beg_pp 83, sb_amp/sb_pe/sb_self/sb_id/sb_id_pp/sb_amp_b/sb_id_b/sb_id_pp_b 6,
# sbt 6, sbt_pp 114, sbt2 6, sbt2_pp 114, cnt1/cnt123/cnt1_np 6 (the copy is gone between the first
# and second value numbering), arr_f 10, arr_f1 6 (first[0] becomes v66), arr_c 6, arr_fc 6,
# self2/self2_pp 6.
