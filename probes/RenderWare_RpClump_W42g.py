"""Wave 42, RenderWare/RpClump: fn_80457090 (RpClumpClone) with RpAtomicClone and the clone
callback inlined, RpAtomicSetGeometry and RpAtomicDestroy declared inline."""
SCORE = ["fn_80457090", "fn_80456F0C", "fn_80456FD8"]
SRC = open("src/RenderWare/RpClump.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 fn_80457090(u32 *object) {")
b = SRC.index("u32 *fn_804573A8(u32 *object) {", a)
OLD = SRC[a:b]
NEW = """/* RpClumpClone's state, handed to the per-atomic callback below. */
typedef struct ClumpCloneData {
    u32 *srcClump;
    u32 *dstClump;
    s32 success;
} ClumpCloneData;

/* The atomic's interpolator (0x14 bytes at 0x4C), copied as one structure. */
typedef struct ClumpInterpolator {
    u32 words[5];
} ClumpInterpolator;

/* RpAtomicClone. */
static inline u8 *ClumpAtomicClone(u8 *atomic) {
    u32 *fields = (u32 *)atomic;
    u8 *newAtomic = fn_80456DD8();
    u32 *newFields = (u32 *)newAtomic;

    if (newAtomic == NULL) {
        return NULL;
    }
    newAtomic[0] = atomic[0];
    newAtomic[1] = atomic[1];
    newAtomic[2] = atomic[2];
    newAtomic[3] = atomic[3];
    newFields[1] = 0;
    newAtomic[2] = atomic[2];
    fn_80458CBC(newAtomic, NULL);
    fn_80456F0C(newAtomic, (u32 *)fields[6], 0);
    *(ClumpSphere *)&newFields[7] = *(ClumpSphere *)&fields[7];
    newFields[0x12] = fields[0x12];
    newFields[0x1B] = fields[0x1B];
    *(ClumpInterpolator *)&newFields[0x13] = *(ClumpInterpolator *)&fields[0x13];
    fn_804821B0(lbl_8056D7E0, newAtomic, atomic);
    return newAtomic;
}

/* Clones one atomic of the source clump into the new one. */
static inline u8 *ClumpCloneAtomic(u8 *atomic, void *pData) {
    ClumpCloneData *data = (ClumpCloneData *)pData;
    u8 *newAtomic = ClumpAtomicClone(atomic);

    if (newAtomic == NULL) {
        data->success = 0;
        return NULL;
    }
    if (((u32 *)atomic)[1] != 0) {
        fn_80458CBC(newAtomic, *(void **)(((u32 *)atomic)[1] + 0xA0));
        fn_80457608(data->dstClump, newAtomic);
    } else {
        u32 error[2];

        fn_80456FD8(newAtomic);
        error[0] = 2;
        error[1] = fn_8047DC28(5);
        fn_8047DB84(error);
        return NULL;
    }
    return atomic;
}

/* RpClumpClone. */
u32 fn_80457090(u32 *object) {
    ClumpCloneData data;

    data.srcClump = object;
    data.dstClump = fn_804573A8(object);
    if (data.dstClump == NULL) {
        return 0;
    }
    data.dstClump[1] = (u32)fn_80486C5C(data.srcClump[1]);
    if (data.dstClump[1] == 0) {
        fn_80457468(data.dstClump);
        return 0;
    }
    data.success = 1;
    {
        u32 *end = data.srcClump + 2;
        u32 *link = (u32 *)data.srcClump[2];

        while (link != end) {
            u32 *next = (u32 *)*link;

            if (ClumpCloneAtomic((u8 *)(link - 0x10), &data) == NULL) {
                break;
            }
            link = next;
        }
    }
    fn_80486CA4(data.srcClump[1]);
    if (data.success == 0) {
        fn_80457468(data.dstClump);
        return 0;
    }
    data.dstClump[0xA] = data.srcClump[0xA];
    fn_804821B0(lbl_8056D7F8, data.dstClump, data.srcClump);
    return (u32)data.dstClump;
}

"""
REPL = {"v1": [(OLD, NEW), ("\nu8 *fn_80456F0C(u8 *object, u32 *nested, u32 flags) {", "\ninline u8 *fn_80456F0C(u8 *object, u32 *nested, u32 flags) {"),
               ("\nu32 fn_80456FD8(u8 *object) {", "\ninline u32 fn_80456FD8(u8 *object) {")]}
LOOP_OLD = """    {
        u32 *end = data.srcClump + 2;
        u32 *link = (u32 *)data.srcClump[2];

        while (link != end) {
            u32 *next = (u32 *)*link;

            if (ClumpCloneAtomic((u8 *)(link - 0x10), &data) == NULL) {
                break;
            }
            link = next;
        }
    }
"""
import itertools
LOOPS = {}
D = {"end": "        u32 *end = data.srcClump + 2;\n", "link": "        u32 *link = (u32 *)data.srcClump[2];\n",
     "next": "        u32 *next;\n", "atomic": "        u8 *atomic;\n"}
for order in itertools.permutations(["end", "link", "next", "atomic"]):
    LOOPS["-".join(order)] = ("    {\n" + "".join(D[o] for o in order) + """
        while (link != end) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
""")
BASE = REPL["v1"]
REPL = {}
for k, v in LOOPS.items():
    REPL["l_" + k] = [(BASE[0][0], BASE[0][1].replace(LOOP_OLD, v))] + BASE[1:]
L0 = LOOPS["end-link-next-atomic"]
B0 = BASE[0][1].replace(LOOP_OLD, L0)
FA = """static inline u32 *ClumpForAllAtomicsN(u32 *clump, u8 *(*unused)(u8 *, void *), void *data) {
DECL
    while (link != end) {
        next = (u32 *)*link;
        atomic = (u8 *)(link - 0x10);
        if (ClumpCloneAtomic(atomic, data) == NULL) {
            break;
        }
        link = next;
    }
    return clump;
}

"""
D2 = {"end": "    u32 *end = clump + 2;\n", "link": "    u32 *link = (u32 *)clump[2];\n",
      "next": "    u32 *next;\n", "atomic": "    u8 *atomic;\n"}
REPL = {}
n = 0
for order in itertools.permutations(["end", "link", "next", "atomic"]):
    fa = FA.replace("DECL", "".join(D2[o] for o in order)).replace("ClumpForAllAtomicsN", "ClumpForAllAtomics%d" % n)
    body = B0.replace(L0, "    ClumpForAllAtomics%d(data.srcClump, NULL, &data);\n" % n).replace("/* RpClumpClone. */\n", fa + "/* RpClumpClone. */\n")
    REPL["fa_" + "-".join(order)] = [(BASE[0][0], body)] + BASE[1:]
    n += 1
CB_OLD = """    ClumpCloneData *data = (ClumpCloneData *)pData;
    u8 *newAtomic = ClumpAtomicClone(atomic);
"""
CBS = {
 "c0": CB_OLD,
 "c1": """    u8 *newAtomic = ClumpAtomicClone(atomic);
    ClumpCloneData *data = (ClumpCloneData *)pData;
""",
 "c2": """    ClumpCloneData *data = (ClumpCloneData *)pData;
    u8 *newAtomic;

    newAtomic = ClumpAtomicClone(atomic);
""",
}
AC_OLD = """    u32 *fields = (u32 *)atomic;
    u8 *newAtomic = fn_80456DD8();
    u32 *newFields = (u32 *)newAtomic;
"""
ACS = {
 "a0": AC_OLD,
 "a1": """    u8 *newAtomic = fn_80456DD8();
    u32 *newFields = (u32 *)newAtomic;
    u32 *fields = (u32 *)atomic;
""",
 "a2": """    u8 *newAtomic;
    u32 *fields = (u32 *)atomic;
    u32 *newFields;

    newAtomic = fn_80456DD8();
    newFields = (u32 *)newAtomic;
""",
}
LP2 = L0.replace("""            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);""", """            atomic = (u8 *)(link - 0x10);
            next = (u32 *)*link;""")
REPL = {}
for cn, cv in CBS.items():
    for an, av in ACS.items():
        for ln, lv in (("l0", L0), ("l2", LP2)):
            body = B0.replace(CB_OLD, cv).replace(AC_OLD, av).replace(L0, lv)
            REPL["%s%s%s" % (cn, an, ln)] = [(BASE[0][0], body)] + BASE[1:]
REPL = {"base": [], "best": [(BASE[0][0], B0)] + BASE[1:]}
REPL = {}
n = 0
for order in itertools.permutations(["end", "link", "next", "atomic"]):
    fa = FA.replace("DECL", "".join(D2[o] for o in order)).replace("ClumpForAllAtomicsN", "ClumpForAllAtomics%d" % n)
    body = B0.replace(L0, "    ClumpForAllAtomics%d(data.srcClump, NULL, &data);\n" % n).replace("/* RpClumpClone. */\n", fa + "/* RpClumpClone. */\n")
    body = body.replace("/* RpClumpClone's state", "#pragma push\n#pragma inline_depth(8)\n/* RpClumpClone's state").replace("    return (u32)data.dstClump;\n}\n", "    return (u32)data.dstClump;\n}\n#pragma pop\n")
    REPL["fd_" + "-".join(order)] = [(BASE[0][0], body)] + BASE[1:]
    n += 1
REPL = {"best": [(BASE[0][0], B0)] + BASE[1:]}
