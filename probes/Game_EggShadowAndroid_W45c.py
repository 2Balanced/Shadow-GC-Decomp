"""Wave 45 (t1): vfDisp_0x64 with its calls behind inline wrappers (each wrapper's return value is
one more interference neighbour of this), in every subset."""
import itertools
SYM = "vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"
SCORE = [SYM]
SYMBOLS = {SYM: "void EggShadowAndroid::vfDisp_0x64() {"}
XTRA = {SYM: """inline void *EsaLoader_() { return fn_800122D4(); }
inline CharacterFileManager *EsaFiles_() { return fn_80078C88(); }
inline void *EsaModel_(void *l, int s, int k) { return fn_80012684(l, s, k); }
inline void *EsaMotion_(void *l, int h, const char *n) { return fn_8001258C(l, h, n); }
inline const EnemyMotionEntry *EsaEntries_() { return lbl_805F8670; }
"""}
alts = [
    ("fn_800122D4()", "EsaLoader_()"),
    ("fn_80078C88()", "EsaFiles_()"),
    ("fn_80012684(", "EsaModel_("),
    ("fn_8001258C(", "EsaMotion_("),
    ("MotionTable(lbl_805F8670", "MotionTable(EsaEntries_()"),
]
BASE = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
"""
B = {}
for combo in itertools.product([0, 1], repeat=len(alts)):
    b = BASE
    for c, (o, n) in zip(combo, alts):
        if c:
            b = b.replace(o, n)
    B["w" + "".join(map(str, combo))] = b
BODIES = {SYM: B}
