"""Wave 49 (g3): FindScenes. The letter's sign extension as arithmetic (no promotion copy), so
this has 28 neighbours."""
SCORE = ["FindScenes__22TPjsEventActionManagerFv"]
L = "lbl_805EF2A0, (char)('A' + i));"
def v(x):
    return [(L, "lbl_805EF2A0, " + x + ");")]
REPL = {
    "base": [],
    "shift": v("(('A' + i) << 24) >> 24"),
    "shift_i": v("((i + 'A') << 24) >> 24"),
    "int_char": v("(int)(char)('A' + i)"),
    "int_schar": v("(int)(signed char)('A' + i)"),
    "s8": v("(s8)('A' + i)"),
}
NL = chr(10)
BS2 = chr(92) * 2
A = "void TPjsEventActionManager::FindScenes() {"
S = '        sprintf(fileName, "event' + BS2 + 'event%04d_scene%c.one", lbl_805EF2A0, (char)(\'A\' + i));'
def w(params, call):
    return [(A, "inline void SceneName(char *name, " + params + ") {" + NL + "    sprintf(name, \"event" + BS2 + "event%04d_scene%c.one\", " + ("lbl_805EF2A0, letter" if "event" not in params else "event, letter") + ");" + NL + "}" + NL + A), (S, "        SceneName(fileName, " + call + ");")]
REPL.update({
    "w_char": w("char letter", "'A' + i"),
    "w_int": w("int letter", "(char)('A' + i)"),
    "w_ev_char": w("int event, char letter", "lbl_805EF2A0, 'A' + i"),
    "w_ev_int": w("int event, int letter", "lbl_805EF2A0, (char)('A' + i)"),
})
