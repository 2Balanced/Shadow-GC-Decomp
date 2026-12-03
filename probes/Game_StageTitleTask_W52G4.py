"""Wave 52 (G4): Load; colsim's 'the pool base with two more neighbours' (string arguments through
an inline identity, each a coalesced copy)."""
SCORE = ["Load__18UnkObject_801E67ECFi"]
NL = chr(10)
ID = "static inline const char *Str(const char *s) {" + NL + "    return s;" + NL + "}" + NL + NL
A = "bool UnkObject_801E67EC::Load(int stage) {"
S1 = ('sprintf(path, "csdFiles/stageTitle/StageTitle%04d%s.txd", stage,', 'sprintf(path, Str("csdFiles/stageTitle/StageTitle%04d%s.txd"), stage,')
S2 = ('fn_8003F938(m_csd, "csdFiles/stageTitle/StageTitle", path)', 'fn_8003F938(m_csd, Str("csdFiles/stageTitle/StageTitle"), path)')
S3 = ('strcpy(m_csd.m_sceneName, "StageTitle");', 'strcpy(m_csd.m_sceneName, Str("StageTitle"));')
import itertools
REPL = {}
for n in (1, 2, 3):
    for combo in itertools.combinations((("1", S1), ("2", S2), ("3", S3)), n):
        REPL["id" + "".join(c[0] for c in combo)] = [(A, ID + A)] + [c[1] for c in combo]
ID2 = "static inline const char *Str(const char *s) {" + NL + "    s = s;" + NL + "    return s;" + NL + "}" + NL + NL
for k in list(REPL):
    REPL[k + "w"] = [(A, ID2 + A)] + REPL[k][1:]
