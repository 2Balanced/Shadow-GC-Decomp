"""Wave 61 (agent G2): Tick, group 1's table address moved out of the back-end band. A pointer local
with more than one definition is not propagated by the back end, so `types` set again for group 2
(where retail forms the address anew) keeps group 1's address in the declared band."""
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
D = '''        int first;
        int first2;
        int first3;
        int count;
        int left;
        int row;
'''
F0 = '        first = lbl_8050D710[0];\n'
L1 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));
        }
        first2 = first + lbl_8050D710[1];
'''
C2 = '        count = lbl_8055C970[m_owner->m_healthLevel][2];\n'
L2 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));
        }
        first3 = first2 + lbl_8050D710[2];
'''
C3 = '        count = lbl_8055C970[m_owner->m_healthLevel][3];\n'
L3 = '''        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first3 + (int)(lbl_8050D710[3] * fn_8040EE90())));
        }
'''
TS = '        types = lbl_8050D710;\n'


def decl(k, text='        const s32 *types;\n'):
    lines = D.splitlines(True)
    lines.insert(k, text)
    return (D, ''.join(lines))


def tw(k, groups=(1, 2)):
    r = [decl(k)]
    if 1 in groups:
        r += [(F0, TS + '        first = types[0];\n'), (L1, L1.replace('lbl_8050D710', 'types'))]
    if 2 in groups:
        r += [(C2, TS + C2), (L2, L2.replace('lbl_8050D710', 'types'))]
    if 3 in groups:
        r += [(C3, TS + C3), (L3, L3.replace('lbl_8050D710', 'types'))]
    return r


REPL = {'base': []}
for k in (0, 1, 2):
    REPL['tw12_d%d' % k] = tw(k)
    REPL['tw123_d%d' % k] = tw(k, (1, 2, 3))
REPL['tw13_d1'] = tw(1, (1, 3))
# Results (rows): base 6; tw12_d1 14, tw123_d1 23, tw13_d1 15 (types gets a node of its own, v47, but
# every use is still reached by one copy and reads the addi: the back end's copy propagation goes by
# reaching definition, so a second definition elsewhere does not keep the first).

# A second definition that reaches group 1's uses: `types = lbl_8050D710;` inside loop 1 (wave 60's
# sb_end, 74 rows) traced, to see why the copy is not coalesced.
L1T = L1.replace('lbl_8050D710', 'types')
B1 = '''            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(types[1] * fn_8040EE90())));
'''
REPL['sb_end'] = [decl(1), (F0, TS + '        first = types[0];\n'), (L1, L1T.replace(B1, B1 + '    ' + TS))]
REPL['sb_beg'] = [decl(1), (F0, TS + '        first = types[0];\n'), (L1, L1T.replace(B1, '    ' + TS + B1))]
# sb_end 74 (traced: types v47 keeps a node, but loop 1's own address is hoisted as a copy of the
# addi v90 placed at the end of block 17, after types' first definition, so the hoisted copy
# interferes with types and the two stay apart: two mr remain).

# References bound to temporaries (s32 is long: binding a const int & to an element makes a
# temporary; binding a const s32 *const & to the array makes one holding the address).
DF = '        int first;\n'
REPL['ref_first'] = [(DF, ''), (F0, '        const int &first = lbl_8050D710[0];\n')]
REPL['ref_types'] = [(DF, DF), (F0, '        const s32 *const &types = lbl_8050D710;\n        first = types[0];\n'),
                     (L1, L1.replace('lbl_8050D710', 'types'))]
# ref_first 176, ref_types 173: the bound temporaries stay on the stack.

# first loaded through a volatile access: does codegen load it into a temporary and copy it (so the
# back end's copy propagation leaves first's value in a back-end temporary made after the addi)?
REPL['vol_first'] = [(F0, '        first = *(const volatile s32 *)&lbl_8050D710[0];\n')]
# vol_first 6: the volatile load still goes straight into first (identical IR).

A = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
E = '    return false;\n}\n\n// fn_80324070: update angles'


def prag(*names):
    on = ''.join('#pragma %s off\n' % n for n in names)
    off = ''.join('#pragma %s reset\n' % n for n in names)
    return [(A, on + A), (E, E.replace('}\n', '}\n' + off, 1))]


# Traced: a single-definition group-1 `types` under opt_propagation off (wave 60's tp, 6 rows).
REPL['tp_pp'] = prag('opt_propagation') + tw(1, (1,))
# tp_pp 43: under opt_propagation off the single-definition types still has no copy in the IR (the
# front end substitutes the address); the 43 rows are elsewhere.

# Traced: wave 55's count-before-first (24 rows) to see which numbers moved.
C1 = '        count = lbl_8055C970[m_owner->m_healthLevel][1];\n'
REPL['cf'] = [(F0 + C1, C1 + F0)]
# cf 24: group 1 gets retail's r29/r28 (the type addi, now v97 above the count temporaries, is
# pushed in the first pass), but group 2 and 3 swap (first2 r29, address r28), the volatile
# registers of block 17 move (retail's creation order is type lis < count lis < owner load, i.e.
# first's statement first) and left/row change: 10 values off retail, no single renumbering fixes it.

# The address made a common subexpression: a pointer copied from the address after first's read
# (its second occurrence).
G1T = (TS + '        first = types[0];\n', '        first = lbl_8050D710[0];\n' + TS)
REPL['cse_types'] = [decl(1), (F0, F0 + TS), (L1, L1.replace('lbl_8050D710', 'types'))]
# A single-definition types whose address is taken in a dead expression (does the front end then
# leave it unpropagated, and is it promoted to a register afterwards?).
REPL['addr_types'] = [decl(1), (F0, TS + '        (void)&types;\n        first = types[0];\n'),
                      (L1, L1.replace('lbl_8050D710', 'types'))]
# cse_types 6, addr_types 6: types propagated away in both (no front-end temporary for the address;
# the dead `(void)&types` goes before the address-taken test).

# Which optimizer pass removes a single-definition types (wave 56: it survives with propagation,
# dead assignments, lifetimes and common subexpressions all off)?
for p in ('opt_common_subs', 'opt_lifetimes', 'opt_dead_assignments'):
    REPL['tp_' + p.split('_')[1][:4]] = prag(p) + tw(1, (1,))
# tp_comm 22, tp_life 126, tp_dead 43: types has no copy in the IR under each pragma alone (the
# front end substitutes the constant address; v47 is left as an empty slot and first moves to v48).
#
# Colsim over every index pair of the two nodes (build/t/search2.py on the traced base graph):
# retail's whole map comes for any address index in [46.5, 91.5] with first numbered above it and
# below 96.25 (below the count's element address v97); nothing else. No single or paired removal of
# the 40 virtual-register edges of v47 and v91, and no removal of any of the 15 coalesced nodes,
# gives it.

# Wave 56 kept a single-definition types with opt_propagation, opt_dead_assignments, opt_lifetimes
# and opt_common_subs all off (152-155 rows) and none alone keeps it: which pair or triple without
# opt_lifetimes (126 rows alone) keeps it?
REPL['tp_pc'] = prag('opt_propagation', 'opt_common_subs') + tw(1, (1,))
REPL['tp_pd'] = prag('opt_propagation', 'opt_dead_assignments') + tw(1, (1,))
REPL['tp_cd'] = prag('opt_common_subs', 'opt_dead_assignments') + tw(1, (1,))
REPL['tp_pcd'] = prag('opt_propagation', 'opt_common_subs', 'opt_dead_assignments') + tw(1, (1,))
# tp_pc 57, tp_pd 43, tp_cd 57, tp_pcd 57: no copy of types in any (first v48 loads straight from
# the addi), so keeping it needs opt_lifetimes off, which alone costs 126 rows.
#
# Conclusion (wave 61): the docstring's premise is refuted - a second definition elsewhere does not
# keep group 1's types (each use has one reaching definition); one that does reach it (inside the
# loop) interferes with the hoisted copy of the loop's own address. Tick stays at 6 rows.
