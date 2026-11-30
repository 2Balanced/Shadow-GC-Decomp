"""Wave 43: MotionHandImpl::Load with copy propagation off and named copies (the ArkCannon lever)
of the loader and of the first loop's slots."""
import itertools
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
OLD = open("src/Game/PlayerShadowMotionHand.cpp", encoding="utf-8").read()
s = OLD.index("void MotionHandImpl::Load() {")
e = OLD.index("void MotionHandImpl::Unload() {")
FN = OLD[s:e]
def sub(text, pairs):
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b, 1)
    return text
C = {
  "ldloop": [("            m_clumps[i] = fn_8001277C(loader, m_files.m_set1[i].m_file, m_files.m_set1[i].m_index);",
              "            void *ld = loader;\n            m_clumps[i] = fn_8001277C(ld, m_files.m_set1[i].m_file, m_files.m_set1[i].m_index);")],
  "ldbase": [("    m_motionBase = fn_80012608(loader, m_files.m_common1.m_file, m_files.m_common1.m_index);",
              "    void *ld0 = loader;\n    m_motionBase = fn_80012608(ld0, m_files.m_common1.m_file, m_files.m_common1.m_index);")],
  "clumpc": [("        if (m_clumps[i] != 0) {\n            m_clumps[i] = fn_80457090(m_clumps[i]);",
              "        RpClump *c = m_clumps[i];\n        if (c != 0) {\n            m_clumps[i] = fn_80457090(c);")],
  "slotp": [("        m_anims[i] = 0;\n", "        _stMtnPlayWork **anim = &m_anims[i];\n        *anim = 0;\n")],
}
REPL = {}
keys = list(C)
for n in (1, 2, 3):
    for combo in itertools.combinations(keys, n):
        pairs = sum((C[k] for k in combo), [])
        try:
            body = sub(FN, pairs)
        except AssertionError:
            continue
        nm = "_".join(combo)
        REPL["p_" + nm] = [(FN, "#pragma opt_propagation off\n" + body + "#pragma opt_propagation reset\n")]
        REPL["n_" + nm] = [(FN, body)]
