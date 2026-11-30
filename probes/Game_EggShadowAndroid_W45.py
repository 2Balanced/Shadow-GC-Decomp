"""Wave 45 (t1): vfDisp_0x64 (retail this r31, loader r30, model r29; ours this r29): values that
cost no code but add interference neighbours to this (19-neighbour rule, wave 44): conversions,
inline results used as arguments, cast copies of call results."""
import itertools
SYM = "vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"
SCORE = [SYM]
SYMBOLS = {SYM: "void EggShadowAndroid::vfDisp_0x64() {"}
XTRA = {SYM: """inline void *EsaLoader_() { return fn_800122D4(); }
inline s32 EsaHandle_() { return fn_80078C88()->GetHandle(0xC); }
inline int EsaSlot_(Enemy *e) { return e->m_motionBase; }
inline void *EsaModel_(void *l, int s) { return fn_80012684(l, s, 5); }
"""}
L = "    void *loader = fn_800122D4();\n"
M = "    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);\n"
O = '    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");\n'
R = "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n"
alts = {
    "L": [L, "    void *loader = EsaLoader_();\n", "    void *loader = (void *)fn_800122D4();\n"],
    "M": [M, "    void *model = fn_80012684(loader, (long)m_enemy->m_motionBase, 5);\n",
          "    void *model = fn_80012684(loader, EsaSlot_(m_enemy), 5);\n",
          "    void *model = EsaModel_(loader, m_enemy->m_motionBase);\n"],
    "O": [O, '    void *motion = fn_8001258C(loader, (u32)fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");\n',
          '    void *motion = fn_8001258C(loader, EsaHandle_(), "SHADOW.MTP");\n',
          '    void *motion = fn_8001258C(loader, (long)fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");\n'],
    "R": [R, "    m_render = fn_802CDB08((long)m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n",
          "    m_render = fn_802CDB08(EsaSlot_(m_enemy), MotionTable(lbl_805F8670, 1), model, motion);\n"],
}
B = {}
keys = list(alts)
for combo in itertools.product(*[range(len(alts[k])) for k in keys]):
    name = "v" + "".join(str(c) for c in combo)
    B[name] = "".join(alts[k][c] for k, c in zip(keys, combo))
BODIES = {SYM: B}
