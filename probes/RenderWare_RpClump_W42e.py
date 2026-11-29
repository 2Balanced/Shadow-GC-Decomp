"""Wave 42, RenderWare/RpClump: fn_80456560, the morph target indices read where they are used."""
SCORE = ["fn_80456560"]
HEAD_OLD = """    u32 *fields = (u32 *)object;
    s32 first;
    s32 second;
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
    first = ((s16 *)object)[40];
    second = ((s16 *)object)[41];
    if (first != second && first < (s32)current[6] && second < (s32)current[6]) {
        goto interpolate;
    }
    if (first < (s32)current[6] && second < (s32)current[6]) {
        goto copy_indexed;
    }
"""
HEAD1 = """    u32 *fields = (u32 *)object;
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
    if (START != END && START < (s32)current[6] && END < (s32)current[6]) {
        goto interpolate;
    }
    if (START < (s32)current[6] && END < (s32)current[6]) {
        goto copy_indexed;
    }
""".replace("START", "((s16 *)object)[40]").replace("END", "((s16 *)object)[41]")
REPL = {"d1": [(HEAD_OLD, HEAD1), ("(ClumpMorphTarget *)current[23] + first;", "(ClumpMorphTarget *)current[23] + ((s16 *)object)[40];"),
               ("        u32 *left = (u32 *)((u8 *)base + first * 28);\n        u32 *right = (u32 *)((u8 *)base + second * 28);",
                "        u32 *left = (u32 *)((u8 *)base + ((s16 *)object)[40] * 28);\n        u32 *right = (u32 *)((u8 *)base + ((s16 *)object)[41] * 28);")]}
BASE = REPL["d1"]
IDX_OLD = """    {
        ClumpMorphTarget *target = (ClumpMorphTarget *)current[23] + ((s16 *)object)[40];
        *(ClumpSphere *)(object + 0x1C) = target->boundingSphere;
    }
"""
FORMS = {
 "a": "    *(ClumpSphere *)(object + 0x1C) = ((ClumpMorphTarget *)current[23])[((s16 *)object)[40]].boundingSphere;\n",
 "b": "    {\n        ClumpSphere *sphere = &((ClumpMorphTarget *)current[23] + ((s16 *)object)[40])->boundingSphere;\n        *(ClumpSphere *)(object + 0x1C) = *sphere;\n    }\n",
 "c": "    {\n        u32 *target = (u32 *)((ClumpMorphTarget *)current[23] + ((s16 *)object)[40]);\n        *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)(target + 1);\n    }\n",
 "d": "    {\n        u8 *target = (u8 *)current[23] + ((s16 *)object)[40] * 28;\n        *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)(target + 4);\n    }\n",
 "e": "    {\n        ClumpMorphTarget *target = &((ClumpMorphTarget *)current[23])[((s16 *)object)[40]];\n        ((ClumpSphere *)(object + 0x1C))[0] = target->boundingSphere;\n    }\n",
}
REPL = {}
for k, v in FORMS.items():
    REPL["f" + k] = BASE + [(IDX_OLD, v)]
HELP = """static inline void AtomicSetSphere(u8 *atomic, const ClumpMorphTarget *target) {
    *(ClumpSphere *)(atomic + 0x1C) = target->boundingSphere;
}

static inline const ClumpSphere *MorphTargetSphere(const ClumpMorphTarget *target) {
    return &target->boundingSphere;
}

"""
FORMS2 = {
 "g": "    AtomicSetSphere(object, (ClumpMorphTarget *)current[23] + ((s16 *)object)[40]);\n",
 "h": "    *(ClumpSphere *)(object + 0x1C) = *MorphTargetSphere((ClumpMorphTarget *)current[23] + ((s16 *)object)[40]);\n",
}
REPL = {}
for k, v in FORMS2.items():
    REPL["f" + k] = BASE + [(IDX_OLD, v), ("void fn_80456560(u8 *object) {", HELP + "void fn_80456560(u8 *object) {")]
REPL = {"d1": BASE}
