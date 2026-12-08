"""Wave 58 (agent G2): Tick. colsim scenario: group 1's address pushed one pass earlier (one
neighbour fewer) and group 2's hoisted address (v114) one pass later (5 more). Variants reorder the
set-up statements of groups 2 and 3 (first2/first3 after the count, after the total)."""
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
NL = chr(10)
F2 = "        first2 = first + lbl_8050D710[1];" + NL
C2 = "        count = lbl_8055C970[m_owner->m_healthLevel][2];" + NL
T2 = "        total += count;" + NL
F3 = "        first3 = first2 + lbl_8050D710[2];" + NL
C3 = "        count = lbl_8055C970[m_owner->m_healthLevel][3];" + NL
T3 = T2
F0 = "        first = lbl_8050D710[0];" + NL
C1 = "        count = lbl_8055C970[m_owner->m_healthLevel][1];" + NL
REPL = {
    'base': [],
    'g2_cf': [(F2 + C2, C2 + F2)],
    'g2_ctf': [(F2 + C2 + T2, C2 + T2 + F2)],
    'g3_cf': [(F3 + C3, C3 + F3)],
    'g3_ctf': [(F3 + C3 + T3, C3 + T3 + F3)],
    'g23_cf': [(F2 + C2, C2 + F2), (F3 + C3, C3 + F3)],
    'g23_ctf': [(F2 + C2 + T2, C2 + T2 + F2), (F3 + C3 + T3, C3 + T3 + F3)],
    'g123_cf': [(F0 + C1, C1 + F0), (F2 + C2, C2 + F2), (F3 + C3, C3 + F3)],
}
