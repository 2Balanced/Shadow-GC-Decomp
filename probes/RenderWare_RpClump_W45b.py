"""Wave 45 (w1), RpClump: RpClumpClone's atomic walk as an inline function of its own."""
import itertools
SCORE = ["fn_80457090"]
OLD = """    {
        u32 *end = data.srcClump + 2;
        u32 *link = (u32 *)data.srcClump[2];
        u32 *next;
        u8 *atomic;

        while (link != end) {
            next = (u32 *)*link;
            atomic = (u8 *)(link - 0x10);
            if (ClumpCloneAtomic(atomic, &data) == NULL) {
                break;
            }
            link = next;
        }
    }
"""
ANCH = "u32 fn_80457090(u32 *object) {"
TY = {"end": "u32 *", "link": "u32 *", "next": "u32 *", "atomic": "u8 *"}
REPL = {}
for order in itertools.permutations(["end", "link", "next", "atomic"]):
    for form in ("init", "assign"):
        d = "".join("    %s%s;\n" % (TY[v], v) for v in order)
        if form == "init":
            ini = "    end = clump + 2;\n    link = (u32 *)clump[2];\n"
        else:
            ini = "    link = (u32 *)clump[2];\n    end = clump + 2;\n"
        h = """static inline void ClumpCloneAtomics(u32 *clump, ClumpCloneData *data) {
%s%s    while (link != end) {
        next = (u32 *)*link;
        atomic = (u8 *)(link - 0x10);
        if (ClumpCloneAtomic(atomic, data) == NULL) {
            break;
        }
        link = next;
    }
}

""" % (d, ini)
        REPL["".join(o[0] for o in order) + "_" + form] = [(ANCH, h + ANCH), (OLD, "    ClumpCloneAtomics(data.srcClump, &data);\n")]
_base = dict(REPL)
REPL = {}
for k in ("nlae_init", "nael_init", "lnae_init", "enla_init", "enal_init", "elna_init"):
    for pk, p in (("d8", "#pragma inline_depth(8)\n"), ("d16", "#pragma inline_depth(16)\n"), ("ai", "#pragma always_inline on\n")):
        r = _base[k]
        REPL[k + "_" + pk] = [(r[0][0], p + r[0][1])] + r[1:]
REPL = {}
SCORE = ["fn_80457090", "fn_80457468", "fn_80457698", "fn_804573A8", "fn_80457608"]
END = "    return (u32)data.dstClump;\n}\n"
for k, r in _base.items():
    REPL[k + "_air"] = [(r[0][0], "#pragma always_inline on\n" + r[0][1])] + r[1:] + [(END, END + "#pragma always_inline reset\n")]
REPL["ai_only"] = [(ANCH, "#pragma always_inline on\n" + ANCH), (END, END + "#pragma always_inline reset\n")]
