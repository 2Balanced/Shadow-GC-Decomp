"""Wave 43, round 7 of fn_80461658: the size (retail r31), the camera (r30 with the sector), the
world (r24) and the list offset (r23, started at count = 0)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
SZ0 = "                    u32 size = (ext->space + 50) * sizeof(RpWorldSector *);\n"
SZ1 = "                    size = (ext->space + 50) * sizeof(RpWorldSector *);\n"
SECT = "                    RpWorldSector **sectors;\n                    s32 ok;\n"
ST0 = "                ext->frustumSectors[count] = (RpWorldSector *)sector;\n                count++;\n"
OFF = ("                *(RpWorldSector **)((u8 *)ext->frustumSectors + offset) = (RpWorldSector *)sector;\n"
       "                offset += sizeof(RpWorldSector *);\n                count++;\n")
TOP = "    RpSector *stack[64];\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


def size_at(anchor, before=False):
    d = "    u32 size;\n"
    return [(SZ0 + SECT, SECT + "\n" + SZ1.replace("                    size", "                    size")),
            (anchor, (d + anchor) if before else (anchor + d))]


REPL = {"cur": []}
POS = [("top", TOP, True), ("aStack", TOP, False), ("aSec", "    RpSector *sector;\n", False),
       ("aCount", "    s32 count;\n", False), ("aLtm", "    RwMatrix *ltm;\n", False)]
for n, anc, bef in POS:
    REPL["size_" + n] = v(*size_at(anc, bef))
for n, anc, bef in POS:
    for on, oanc, obef in POS:
        if on == n:
            continue
        pairs = size_at(anc, bef) + [(ST0, OFF)]
        d = "    s32 offset;\n"
        pairs.append(((oanc), (d + oanc) if obef else (oanc + d)) if oanc != anc else (oanc, oanc))
        pairs.append(("    count = 0;\n", "    count = 0;\n    offset = 0;\n"))
        REPL["size_%s_off_%s" % (n, on)] = v(*pairs) if oanc != anc else None
REPL = {k: x for k, x in REPL.items() if x is not None}
