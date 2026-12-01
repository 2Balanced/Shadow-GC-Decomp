"""Wave 47 (r2, round 2): fn_8046B79C - retail copies the size before the allocation (mr r23,r24) and
flushes that copy."""
SCORE = ["fn_8046B79C"]
DECL = """    u32 listsSize;
    RwGameCubeArrays arrays;
    void *vertexData;
    u32 i;
    void **meshData;
    s32 numLists;
    u32 listSize;
    RwGameCubeVtxDesc *desc;
    RwGameCubeInstHeader *header;
    RwResEntry *entry;
    u16 *indices[26];
    u8 *instData;
    u8 *data;
    u32 headerSize;
    u32 primitive;
    RwGameCubeDisplayList *lists;
    u32 size;
    s32 numVertices;
"""
MAL = "    entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);\n"
FL = "    DCFlushRange(header, size);\n"
lines = DECL.splitlines(True)
REPL = {}
for t in ("u32", "s32"):
    for pos in range(len(lines) + 1):
        d = "".join(lines[:pos]) + "    %s instSize;\n" % t + "".join(lines[pos:])
        REPL["%s%02d" % (t, pos)] = [(DECL, d), (MAL, "    instSize = size;\n" + MAL), (FL, "    DCFlushRange(header, instSize);\n")]
FN = "RwResEntry *fn_8046B79C(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
BLK = """    entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
    entry->link.next = NULL;
    entry->link.prev = NULL;
    entry->owner = owner;
    entry->size = size;
    entry->ownerRef = ownerRef;
    entry->destroyNotify = fn_8046288C;
    *ownerRef = entry;

    instData = (u8 *)(entry + 1);
    memset(instData, 0, size);
"""
H1 = """static inline RwResEntry *InstanceAlloc(u32 size, void *owner, RwResEntry **ownerRef) {
    RwResEntry *entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
    entry->link.next = NULL;
    entry->link.prev = NULL;
    entry->owner = owner;
    entry->size = size;
    entry->ownerRef = ownerRef;
    entry->destroyNotify = fn_8046288C;
    *ownerRef = entry;
    memset(entry + 1, 0, size);
    return entry;
}

"""
H2 = H1.replace("    memset(entry + 1, 0, size);\n", "")
REPL = {
 "inl1": [(FN, H1 + FN), (BLK, "    entry = InstanceAlloc(size, owner, ownerRef);\n    instData = (u8 *)(entry + 1);\n")],
 "inl2": [(FN, H2 + FN), (BLK, "    entry = InstanceAlloc(size, owner, ownerRef);\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n")],
}
REPL = {}
INS = "    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n"
for t in ("u32", "s32"):
    for pos in range(0, len(lines) + 1, 2):
        d = "".join(lines[:pos]) + "    %s instSize;\n" % t + "".join(lines[pos:])
        REPL["a%s%02d" % (t, pos)] = [(DECL, d), (INS, "    instSize = size;\n" + INS), (FL, "    DCFlushRange(header, instSize);\n")]
        REPL["b%s%02d" % (t, pos)] = [(DECL, d), ("    size += fn_8046EEA0(desc, &arrays);\n", "    size += fn_8046EEA0(desc, &arrays);\n    instSize = size;\n"), (FL, "    DCFlushRange(header, instSize);\n")]
