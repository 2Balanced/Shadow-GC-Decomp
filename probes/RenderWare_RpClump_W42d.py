"""Wave 42, RenderWare/RpClump: fn_80456560 (the atomic's interpolated bounding sphere)."""
SYMBOLS = {"fn_80456560": "void fn_80456560(u8 *object) {"}
SPH = """typedef struct ClumpSphere {
    f32 x;
    f32 y;
    f32 z;
    f32 radius;
} ClumpSphere;

"""
V1 = """    u32 *geometry = *(u32 **)(object + 0x18);

    if (geometry != NULL) {
        s32 start = ((s16 *)object)[40];
        s32 end = ((s16 *)object)[41];

        if (start != end && start < (s32)geometry[6] && end < (s32)geometry[6]) {
            u32 *base = (u32 *)geometry[23];
            u32 *left = (u32 *)((u8 *)base + start * 28);
            u32 *right = (u32 *)((u8 *)base + end * 28);
            f32 factor = ((f32 *)object)[22] * ((f32 *)object)[23];
            ((f32 *)object)[10] = factor * (((f32 *)right)[4] - ((f32 *)left)[4]) + ((f32 *)left)[4];
            ((f32 *)object)[7] = ((f32 *)right)[1] - ((f32 *)left)[1];
            ((f32 *)object)[8] = ((f32 *)right)[2] - ((f32 *)left)[2];
            ((f32 *)object)[9] = ((f32 *)right)[3] - ((f32 *)left)[3];
            ((f32 *)object)[7] *= factor;
            ((f32 *)object)[8] *= factor;
            ((f32 *)object)[9] *= factor;
            ((f32 *)object)[7] += ((f32 *)left)[1];
            ((f32 *)object)[8] += ((f32 *)left)[2];
            ((f32 *)object)[9] += ((f32 *)left)[3];
        } else if (start < (s32)geometry[6] && end < (s32)geometry[6]) {
            *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)((u8 *)geometry[23] + start * 28 + 4);
        } else {
            *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)((u8 *)geometry[23] + 4);
        }
        ((u32 *)object)[19] &= ~2;
        object[3] |= 1;
    }
"""
BODIES = {"fn_80456560": {"v1": V1}}
XTRA = {}
OLDH = """    u32 *fields = (u32 *)object;
    s32 first = ((s16 *)object)[40];
    s32 second = ((s16 *)object)[41];
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
"""
NEWH = """    u32 *fields = (u32 *)object;
    s32 first;
    s32 second;
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
    first = ((s16 *)object)[40];
    second = ((s16 *)object)[41];
"""
NEWH2 = """    u32 *fields = (u32 *)object;
    u32 *current = (u32 *)fields[6];
    s32 first;
    s32 second;
    if (current == NULL) {
        return;
    }
    first = ((s16 *)object)[40];
    second = ((s16 *)object)[41];
"""
BODIES = {}
REPL = {"h1": [(OLDH, NEWH)], "h2": [(OLDH, NEWH2)]}
SCORE = ["fn_80456560"]
C0 = """    {
        u32 *source = (u32 *)current[23];
        fields[7] = source[1];
        fields[8] = source[2];
        fields[9] = source[3];
        fields[10] = source[4];
    }
"""
C1 = """    {
        u32 *source = (u32 *)((u8 *)current[23] + first * 28);
        fields[7] = source[1];
        fields[8] = source[2];
        fields[9] = source[3];
        fields[10] = source[4];
    }
"""
S0 = """    *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)((u8 *)current[23] + 4);
"""
S1 = """    *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)((u8 *)current[23] + first * 28 + 4);
"""
S1b = """    *(ClumpSphere *)(object + 0x1C) = *(ClumpSphere *)((u8 *)current[23] + 4 + first * 28);
"""
S1c = """    *(ClumpSphere *)(object + 0x1C) = ((ClumpSphere *)((u8 *)current[23] + 4))[0];
"""
REPL = {"s1": [(OLDH, NEWH), (C0, S0), (C1, S1)], "s2": [(OLDH, NEWH), (C0, S0), (C1, S1b)]}
MT = """typedef struct ClumpMorphTarget {
    u32 parent;
    ClumpSphere boundingSphere;
    u32 verts;
    u32 normals;
} ClumpMorphTarget;

"""
S0m = """    *(ClumpSphere *)(object + 0x1C) = ((ClumpMorphTarget *)current[23])[0].boundingSphere;
"""
S1m = """    *(ClumpSphere *)(object + 0x1C) = ((ClumpMorphTarget *)current[23])[first].boundingSphere;
"""
NEWH3 = NEWH.replace("    s32 first;\n    s32 second;\n", "    s16 first;\n    s16 second;\n")
NEWH4 = """    u32 *fields = (u32 *)object;
    u32 *current = (u32 *)fields[6];
    if (current == NULL) {
        return;
    }
    {
    s32 first = ((s16 *)object)[40];
    s32 second = ((s16 *)object)[41];
"""
REPL = {"m1": [(OLDH, NEWH), (C0, S0m), (C1, S1m), ("void fn_80456560(u8 *object) {", MT + "void fn_80456560(u8 *object) {")],
        "m2": [(OLDH, NEWH3), (C0, S0m), (C1, S1m), ("void fn_80456560(u8 *object) {", MT + "void fn_80456560(u8 *object) {")]}
S1p = """    {
        ClumpMorphTarget *target = (ClumpMorphTarget *)current[23] + first;
        *(ClumpSphere *)(object + 0x1C) = target->boundingSphere;
    }
"""
COND_OLD = """    if (first != second && first < (s32)current[6] && second < (s32)current[6]) {
        goto interpolate;
    }
    if (first < (s32)current[6] && second < (s32)current[6]) {
        goto copy_indexed;
    }
"""
COND2 = """    if (first != second && (s32)current[6] > first && (s32)current[6] > second) {
        goto interpolate;
    }
    if ((s32)current[6] > first && (s32)current[6] > second) {
        goto copy_indexed;
    }
"""
MTI = ("void fn_80456560(u8 *object) {", MT + "void fn_80456560(u8 *object) {")
REPL = {"p1": [(OLDH, NEWH), (C0, S0m), (C1, S1p), MTI],
        "p2": [(OLDH, NEWH), (C0, S0m), (C1, S1p), MTI, (COND_OLD, COND2)],
        "p3": [(OLDH, NEWH.replace("    s32 first;\n    s32 second;\n", "    s32 second;\n    s32 first;\n")), (C0, S0m), (C1, S1p), MTI]}
