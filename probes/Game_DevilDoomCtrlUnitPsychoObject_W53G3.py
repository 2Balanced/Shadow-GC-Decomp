"""Wave 53 (G3): Tick's group-1 first as a value numbered after the table address (colsim: v47 ->
91.5..96.5): inline locals, a by-value written parameter, group 1 in an inline."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
F0 = "        first = s_groupTypes[0];" + NL
TICK = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {"
INL = ("inline int TypeAt(int i) {" + NL + "    int t = s_groupTypes[i];" + NL + "    return t;" + NL + "}" + NL +
       "inline int TypeOf(const s32 *p) {" + NL + "    int t = *p;" + NL + "    return t;" + NL + "}" + NL +
       "inline int KeepInt(int v) {" + NL + "    v = v;" + NL + "    return v;" + NL + "}" + NL +
       "inline void LoadFirst(int *f) {" + NL + "    int t = s_groupTypes[0];" + NL + "    *f = t;" + NL + "}" + NL + NL)
REPL = {
  "f1": [(TICK, INL + TICK), (F0, "        first = TypeAt(0);" + NL)],
  "f2": [(TICK, INL + TICK), (F0, "        first = TypeOf(s_groupTypes);" + NL)],
  "f3": [(TICK, INL + TICK), (F0, "        first = KeepInt(s_groupTypes[0]);" + NL)],
  "f4": [(TICK, INL + TICK), (F0, "        LoadFirst(&first);" + NL)],
}
D3 = "        int first3;" + NL
REPL.update({
  "g1": [(F0, "        first2 = first = s_groupTypes[0];" + NL)],
  "g2": [(F0, "        first3 = first = s_groupTypes[0];" + NL)],
  "g3": [(F0, "        first = first2 = s_groupTypes[0];" + NL)],
  "g4": [(F0, "        count = first = s_groupTypes[0];" + NL)],
  "g5": [(F0, "        first = s_groupTypes[0];" + NL + "        first2 = first;" + NL)],
  "g6": [(F0, "        first = (first2 = s_groupTypes[0]);" + NL)],
})
INL2 = ("inline int FirstOfW(const s32 *p) {" + NL + "    p = (const s32 *)p;" + NL + "    int t = *p;" + NL + "    return t;" + NL + "}" + NL +
        "inline int FirstOfL() {" + NL + "    const s32 *p = s_groupTypes;" + NL + "    p = (const s32 *)p;" + NL + "    int t = *p;" + NL + "    return t;" + NL + "}" + NL +
        "inline int FirstOfP(const s32 *p) {" + NL + "    p += 0;" + NL + "    int t = p[0];" + NL + "    return t;" + NL + "}" + NL + NL)
L1 = "first + (int)(s_groupTypes[1] * fn_8040EE90())"
S1 = "first2 = first + s_groupTypes[1];"
REPL.update({
  "k1": [(TICK, INL2 + TICK), (F0, "        first = FirstOfW(s_groupTypes);" + NL)],
  "k2": [(TICK, INL2 + TICK), (F0, "        first = FirstOfL();" + NL)],
  "k3": [(TICK, INL2 + TICK), (F0, "        first = FirstOfP(s_groupTypes);" + NL)],
})
