# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_804A5F48: retail adds each array's size to the running size and then rounds,
# ((size + n * k) + 3) & ~3; the one-expression RWALIGN4(size + n * k) adds the 3 to the product.
SYMBOLS = {"fn_804A5F48": "GcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,\n                            u32 numE) {"}
_src = open(__file__.replace("probes", "src").replace("RenderWare_RpMultiTextureGameCubeEffect.py", "RenderWare/RpMultiTextureGameCubeEffect.c"), encoding="utf-8").read().replace("\r\n", "\n")
_a = _src.index(SYMBOLS["fn_804A5F48"])
_i = _src.index("{", _a + len(SYMBOLS["fn_804A5F48"]) - 1)
_d = 0
for _k in range(_i, len(_src)):
    if _src[_k] == "{": _d += 1
    elif _src[_k] == "}":
        _d -= 1
        if _d == 0: break
_B = _src[_i + 1:_k]
_old = """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(size + numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size + numIndStages * sizeof(GcnMatIndStage));
    size = RWALIGN4(size + numC * sizeof(GcnMatElementC));
    size = RWALIGN4(size + numE * sizeof(GcnMatElementE));
"""
if not (_old in _B):
    pass
BODIES = {"fn_804A5F48": {
    "sep": _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size += numTevStages * sizeof(GcnMatTevStage);
    size = RWALIGN4(size);
    size += numIndStages * sizeof(GcnMatIndStage);
    size = RWALIGN4(size);
    size += numC * sizeof(GcnMatElementC);
    size = RWALIGN4(size);
    size += numE * sizeof(GcnMatElementE);
    size = RWALIGN4(size);
"""),
    "sep2": _B.replace(_old, """    size = sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen);
    size = RWALIGN4(size);
    size += numTevStages * sizeof(GcnMatTevStage);
    size = RWALIGN4(size);
    size += numIndStages * sizeof(GcnMatIndStage);
    size = RWALIGN4(size);
    size += numC * sizeof(GcnMatElementC);
    size = RWALIGN4(size);
    size += numE * sizeof(GcnMatElementE);
    size = RWALIGN4(size);
"""),
}}

for _nm, _m in [("castU", "(((u32)(x) + 3) & ~3)"), ("castS", "(((s32)(x) + 3) & ~3)"), ("castI", "(((int)(x) + 3) & ~3)"),
                ("castUI", "(((unsigned int)(x) + 3) & ~3)"), ("castP", "((u32)((u8 *)(x) + 3) & ~3)")]:
    BODIES["fn_804A5F48"]["m_" + _nm] = "\n#undef RWALIGN4\n#define RWALIGN4(x) " + _m + "\n" + _B + "#undef RWALIGN4\n#define RWALIGN4(x) (((x) + 3) & ~3)\n"

BODIES["fn_804A5F48"]["named"] = _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + texGenSize);
    size = RWALIGN4(size + numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size + indSize);
    size = RWALIGN4(size + cSize);
    size = RWALIGN4(size + eSize);
""").replace("    u32 size;\n", "    u32 size;\n    u32 texGenSize = numTexGens * sizeof(GcnMatTexGen);\n    u32 indSize = numIndStages * sizeof(GcnMatIndStage);\n    u32 cSize = numC * sizeof(GcnMatElementC);\n    u32 eSize = numE * sizeof(GcnMatElementE);\n")
# the running size through an inline helper
BODIES["fn_804A5F48"]["helper"] = _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = GcnSizeAdd(size, numTevStages * sizeof(GcnMatTevStage));
    size = GcnSizeAdd(size, numIndStages * sizeof(GcnMatIndStage));
    size = GcnSizeAdd(size, numC * sizeof(GcnMatElementC));
    size = GcnSizeAdd(size, numE * sizeof(GcnMatElementE));
""")
XTRA = {"fn_804A5F48": "static u32 GcnSizeAdd(u32 size, u32 add) {\n    return RWALIGN4(size + add);\n}\n\n"}

XTRA = {}
for _nm, _m in [("am1", "(((x) + (4) - 1) & ~((4) - 1))"), ("am1b", "(((x) + 4 - 1) & ~(4 - 1))"),
                ("am1c", "((((x) + 4) - 1) & ~3)"), ("div", "(((x) + 3) / 4 * 4)"), ("shift", "((((x) + 3) >> 2) << 2)")]:
    BODIES["fn_804A5F48"]["m_" + _nm] = "\n#undef RWALIGN4\n#define RWALIGN4(x) " + _m + "\n" + _B + "#undef RWALIGN4\n#define RWALIGN4(x) (((x) + 3) & ~3)\n"

BODIES["fn_804A5F48"]["t_sizeUint"] = _B.replace("    u32 size;\n", "    unsigned int size;\n")
BODIES["fn_804A5F48"]["t_castUintN"] = _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + (unsigned int)numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(size + (unsigned int)numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size + (unsigned int)numIndStages * sizeof(GcnMatIndStage));
    size = RWALIGN4(size + (unsigned int)numC * sizeof(GcnMatElementC));
    size = RWALIGN4(size + (unsigned int)numE * sizeof(GcnMatElementE));
""")
BODIES["fn_804A5F48"]["t_sizeUint2"] = _B.replace("    u32 size;\n", "    unsigned int size;\n").replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * (unsigned int)sizeof(GcnMatTexGen));
    size = RWALIGN4(size + numTevStages * (unsigned int)sizeof(GcnMatTevStage));
    size = RWALIGN4(size + numIndStages * (unsigned int)sizeof(GcnMatIndStage));
    size = RWALIGN4(size + numC * (unsigned int)sizeof(GcnMatElementC));
    size = RWALIGN4(size + numE * (unsigned int)sizeof(GcnMatElementE));
""")

_sig = "GcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,\n                            u32 numE)"
_sigU = "GcnMatInstance *fn_804A5F48(unsigned int numTevStages, unsigned int numTexGens, unsigned int numC, unsigned int numIndStages,\n                            unsigned int numE)"
REPL = {
    "sigUint": [(_sig + ";", _sigU + ";"), (_sig + " {", _sigU + " {")],
    "sigUintSize": [(_sig + ";", _sigU + ";"), (_sig + " {", _sigU + " {"), ("    u32 size;\n    GcnMatInstance *instance;", "    unsigned int size;\n    GcnMatInstance *instance;")],
}
SCORE = ["fn_804A5F48", "fn_804A5A94"]

# round 3: the running size updated inside the rounding
BODIES["fn_804A5F48"]["r3_assignIn"] = _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(size += numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size += numIndStages * sizeof(GcnMatIndStage));
    size = RWALIGN4(size += numC * sizeof(GcnMatElementC));
    size = RWALIGN4(size += numE * sizeof(GcnMatElementE));
""")
BODIES["fn_804A5F48"]["r3_commaIn"] = _B.replace(_old, """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4((size += numTevStages * sizeof(GcnMatTevStage), size));
    size = RWALIGN4((size += numIndStages * sizeof(GcnMatIndStage), size));
    size = RWALIGN4((size += numC * sizeof(GcnMatElementC), size));
    size = RWALIGN4((size += numE * sizeof(GcnMatElementE), size));
""")
REPL = {}
