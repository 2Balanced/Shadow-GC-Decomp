"""Wave 62 (agent G2): Tick, group 1's table address kept in a value the front end cannot
substitute: a pointer held in a local array or struct (split into a register after the front end's
constant propagation?), so it is numbered in the front end's band below first."""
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


def decl(k, text):
    lines = D.splitlines(True)
    lines.insert(k, text)
    return (D, ''.join(lines))


def arr_t(k, tdecl='        const s32 *types[1];\n', tset='        types[0] = lbl_8050D710;\n',
          tuse='types[0]'):
    return [decl(k, tdecl), (F0, tset + '        first = %s[0];\n' % tuse),
            (L1, L1.replace('lbl_8050D710', tuse))]


REPL = {'base': []}
for k in (0, 1, 2, 6):
    REPL['arrt_d%d' % k] = arr_t(k)
REPL['sct_d1'] = arr_t(1, '        struct { const s32 *p; } types;\n', '        types.p = lbl_8050D710;\n', 'types.p')
# Results: base 6; arrt_d0/d1/d2/d6 6 and sct_d1 6 (the one-element array and the struct are split
# and substituted like a plain pointer: the IR loses one node, the address is still v90/v91).

A = 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {'
E = '    return false;\n}\n\n// fn_80324070: update angles'
PX = [('            fn_80425E4C(element.get(), &position);', '            fn_80425E4C(element.px, &position);')]


def prag(*names):
    on = ''.join('#pragma %s off\n' % n for n in names)
    off = ''.join('#pragma %s reset\n' % n for n in names)
    return [(A, on + A), (E, E.replace('}\n', '}\n' + off, 1))]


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


def tw(k, groups=(1, 2)):
    r = [decl(k, '        const s32 *types;\n')]
    if 1 in groups:
        r += [(F0, TS + '        first = types[0];\n'), (L1, L1.replace('lbl_8050D710', 'types'))]
    if 2 in groups:
        r += [(C2, TS + C2), (L2, L2.replace('lbl_8050D710', 'types'))]
    if 3 in groups:
        r += [(C3, TS + C3), (L3, L3.replace('lbl_8050D710', 'types'))]
    return r


PP = prag('opt_propagation') + PX
REPL['pp'] = PP
REPL['pp_tw12'] = PP + tw(1)
REPL['pp_tw123'] = PP + tw(1, (1, 2, 3))
REPL['pp_tw1'] = PP + tw(1, (1,))
# Results: pp 6, pp_tw1 6, pp_tw12 14, pp_tw123 23 (as without the pragma: the back end's copy
# propagation is not switched by opt_propagation).
#
# Read in mwcceppc.exe: the back end's copy propagation (0x56B9B0 with the copy config; collect
# 0x56B970, check 0x56B7B0) is all or nothing per copy: a move into a virtual register is kept,
# with every use still reading its destination, when ONE use refuses: the use is itself a move,
# the use reads and writes the destination in one operand, or the copy is not available there
# (the destination or the SOURCE redefined on some path in between). A copy from a variable whose
# dead redefinition (kept by opt_dead_assignments off, deleted at allocation) lies between the copy
# and a later use is therefore kept, and the copies coalesce at no cost.
PR = prag('opt_dead_assignments') + PX
DP = '        const s32 *types;\n        const s32 *p;\n'


def kill(where='inc', pk=1, prags=PR):
    r = list(prags) + [decl(pk, DP), (F0, '        p = lbl_8050D710;\n        types = p;\n        first = types[0];\n')]
    l1 = L1.replace('lbl_8050D710', 'types')
    if where == 'inc':
        l1 = l1.replace('count != 0; count--)', 'count != 0; count--, p = 0)')
    elif where == 'after':
        l1 = l1 + '        p = 0;\n'
    r.append((L1, l1))
    return r


REPL['k_inc'] = kill('inc')
REPL['k_inc_pp'] = kill('inc', prags=prag('opt_dead_assignments', 'opt_propagation') + PX)
# k_inc 6, k_inc_pp 6: the dead `p = 0` is a web of its own (v52), so the copy's source register is
# not redefined and the copy is still propagated (opt_lifetimes splits it off).
#
# A live redefinition instead: p set again from types in loop 1's increment and read after the loop
# (first2), so p's two definitions are one web, the copy types = p is unavailable in the loop and
# the copy p = types unavailable after it; p, types and the address do not interfere and coalesce.


def cyc(pk=1, prags=(), p_after=True):
    r = list(prags) + [decl(pk, DP), (F0, '        p = lbl_8050D710;\n        types = p;\n        first = types[0];\n')]
    l1 = L1.replace('lbl_8050D710[1] * fn', 'types[1] * fn').replace(
        'count != 0; count--)', 'count != 0; count--, p = types)')
    l1 = l1.replace('first2 = first + lbl_8050D710[1];', 'first2 = first + %s[1];' % ('p' if p_after else 'types'))
    r.append((L1, l1))
    return r


REPL['cyc'] = cyc()
REPL['cyc_pp'] = cyc(prags=prag('opt_propagation') + PX)
# cyc 116, cyc_pp 116 (423 instructions): the front end substitutes `types = p` into
# `types = lbl_8050D710` (local constant propagation in the block), so types and p are two copies of
# the one address (v91) and p, live after the loop, interferes with types' definition: both copies
# stay (mr) and the address keeps v91.
#
# The cycle with types set at the head of the loop body (no constant to substitute there):
# p = table (block 17), types = p (body head), p = types (increment), first2 reads p after the loop.


def cyc2(pk=1, prags=(), cdecl=DP):
    r = list(prags) + [decl(pk, cdecl), (F0, '        p = lbl_8050D710;\n        first = p[0];\n')]
    l1 = L1.replace('lbl_8050D710[1] * fn', 'types[1] * fn').replace(
        'count != 0; count--)', 'count != 0; count--, p = types)').replace(
        '{\n            fn_803358D0', '{\n            types = p;\n            fn_803358D0', 1)
    l1 = l1.replace('first2 = first + lbl_8050D710[1];', 'first2 = first + p[1];')
    r.append((L1, l1))
    return r


REPL['cyc2'] = cyc2()
REPL['cyc2_pp'] = cyc2(prags=prag('opt_propagation') + PX)
# cyc2 6 (the front end's copy propagation folds types into p and p back into the constant),
# cyc2_pp 114: p (v47) and types (v48) survive and share r26, but the address v91 stays apart (mr).
#
# Read in mwcceppc.exe (coalescer 0x57C4B0): a move between two virtual registers is coalesced
# only when both lie in the compiler-temporary range [*(s16 *)0x5EF218, *(int *)0x5EA650] (48..195
# in Tick: later lifetimes, inline locals, common subexpressions, back-end temporaries; declared
# locals' first lifetimes 33..47 are outside), never when they interfere; the higher index is
# merged into the lower. So a declared local's FIRST lifetime can never absorb the address: types
# declared right after first (colsim's v46.5) is unreachable. The address can only take the number
# of a later lifetime or inline local it is copied into, and first must then sit above that.
# Dead initialisers kept by opt_dead_assignments off make p's, types' and first's real webs later
# lifetimes; initialised groups are numbered on top in reverse declaration order (p lowest).
PDA = prag('opt_propagation', 'opt_dead_assignments') + PX
REPL['pda'] = PDA


def cyc3(decls, prags=PDA):
    r = list(prags) + [(D, decls), (F0, '        p = lbl_8050D710;\n        first = p[0];\n')]
    l1 = L1.replace('lbl_8050D710[1] * fn', 'types[1] * fn').replace(
        'count != 0; count--)', 'count != 0; count--, p = types)').replace(
        '{\n            fn_803358D0', '{\n            types = p;\n            fn_803358D0', 1)
    l1 = l1.replace('first2 = first + lbl_8050D710[1];', 'first2 = first + p[1];')
    r.append((L1, l1))
    return r


REST = '''        int first2;
        int first3;
        int count;
        int left;
        int row;
'''
REPL['cyc3_a'] = cyc3('        int first = 0;\n        const s32 *types = 0;\n        const s32 *p = 0;\n' + REST)
REPL['cyc3_b'] = cyc3('        int first;\n        const s32 *types = 0;\n        const s32 *p = 0;\n' + REST)
REPL['cyc3_c'] = cyc3('        int first = 0;\n        const s32 *p = 0;\n        const s32 *types = 0;\n' + REST)
# pda 6; cyc3_a 39, cyc3_b 44, cyc3_c 39 at 421 instructions: the cycle holds (no mr left): the addi
# (v94) and types (v53) are coalesced into p's later web v52, which is the group-1 address in r28,
# and first's later web v54 gets r29 - retail's pair. Left: this (v32) is stuck at degree 29 in its
# pass (two coalesced neighbours more: v94 and v53), so this and the total swap (colsim: two
# coalesced neighbours fewer on this gives retail's whole map), and block 17 is scheduled again after
# allocation (the coalescer deleted p's copy there), which moves the type lis/addi up.
#
# PushBack's walk with tail loaded straight from *head (no copy of the head value: one coalesced
# neighbour of this fewer?).
PBO = '''    if (*head == 0) {
        *head = node;
        node->m_prev = 0;
        node->m_next = 0;
    } else {
        UnkPsychoObjectNode_80323BDC *tail;
        for (tail = *head; tail->m_next != 0; tail = tail->m_next) {
        }
'''
PBN = '''    UnkPsychoObjectNode_80323BDC *tail = *head;
    if (tail == 0) {
        *head = node;
        node->m_prev = 0;
        node->m_next = 0;
    } else {
        for (; tail->m_next != 0; tail = tail->m_next) {
        }
'''
PB = [(PBO, PBN)]
REPL['pb'] = PB
REPL['cyc3_a_pb'] = REPL['cyc3_a'] + PB
# pb 6; cyc3_a_pb 39 (this now one coalesced neighbour over: colsim fixes it with one fewer).
#
# schedsim on cyc3_a_pb: block 17 is scheduled again after allocation (pass 1, no opcode-class
# tiebreak) because the coalescer deleted p's copy there, and with retail's registers pass 1 puts
# the type lis/addi first: lis r5 frees addi r28 alone, while addi r3,r4 also waits for
# lwz r0,432(r3) (r3 reused: an anti-dependence that only exists after allocation) - "frees 1 vs 0".
# So retail's block 17 was never changed by the allocator: no coalesced copy and no dead definition
# deleted there (also rules out wave 59's a_l1, whose deleted dead load reorders it unless the count
# addi moves to r4). The group-1 address is then the addi's own temporary, numbered in codegen order
# (v91), and first must be a back-end temporary made after it (v92..v96): first's value has to reach
# the allocator as an intermediate the back end alone reduces to a copy (front end leaves it, back
# end folds it, copy propagation then drops first). Identities the front end may not fold:
FI = '        first = lbl_8050D710[0] %s;\n'
for nm, op in (('id_sra0', '>> 0'), ('id_div1', '/ 1'), ('id_andm1', '& -1'), ('id_or0', '| 0')):
    REPL[nm] = [(F0, FI % op)]
# id_sra0, id_div1, id_andm1, id_or0: 6 each, folded by the front end (codegen IR identical: LWZ
# straight into first, v47).
#
# A zero the front end cannot see (a local it does not substitute under opt_propagation off), so
# the back end's constant propagation folds `first = table[0] + zero` into a copy of the load's
# temporary (made after the addi):
ZD = '        int zero = 0;\n'
REPL['z_pp'] = prag('opt_propagation') + PX + [decl(0, ZD), (F0, FI % '+ zero')]
REPL['z_pda'] = PDA + [decl(0, ZD), (F0, FI % '+ zero')]
# z_pp 0, z_pda 0: MATCH (Tick). The back end folds the zero and copy propagation leaves first's
# value in the load's temporary, made right after the addi. But element.px (needed under
# opt_propagation off, wave 59) takes one @N from the unit: @1514 -> @1513 and every later number
# -1 (8 symbols: @1514 @1539 @1541 @1542 @1543 @1545 @1546 @1547).
# Keeping element.get(): its kept result copy is one coalesced neighbour more on this; PushBack's
# walk without the head copy (pb) is one fewer.
GX = '            fn_80425E4C(element.get(), &position);'
REPL['z_pp_pb'] = prag('opt_propagation') + PB + [decl(0, ZD), (F0, FI % '+ zero')]
# or element.px with a discarded get() for the inline's temporary number
REPL['z_pp_vg'] = prag('opt_propagation') + [(GX, '            (void)element.get();\n' + PX[0][1]),
                                              decl(0, ZD), (F0, FI % '+ zero')]
# z_pp_pb 3 (and PushBack's walk without the head copy takes one @N too: pb alone shifts @1514 on);
# z_pp_vg 0 with every @N as before: APPLIED to src (wave 62), the unit flipped to Matching and
# main.dol OK. Kept over z_pp/z_pda (both 0 but one @N short) and z_pda (two pragmas).
