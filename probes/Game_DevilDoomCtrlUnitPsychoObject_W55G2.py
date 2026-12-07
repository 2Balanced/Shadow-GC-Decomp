"""Wave 55 (G2): Tick, group 1. colsim --only lists the back-end temporaries of group 1's set-up
(count table address v92/v93, level v95-v97) and of its loop (v101-v104) numbered below the type
table's address v91 as fixes: the statement order of the set-up."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
F0 = "        first = lbl_8050D710[0];" + NL
C1 = "        count = lbl_8055C970[m_owner->m_healthLevel][1];" + NL
T1 = "        total += count;" + NL
REPL = {
  "base": [],
  "cf": [(F0 + C1, C1 + F0)],
  "ctf": [(F0 + C1 + T1, C1 + T1 + F0)],
  "c_then_f_last": [(F0 + C1 + T1, C1 + T1 + F0)],
}
