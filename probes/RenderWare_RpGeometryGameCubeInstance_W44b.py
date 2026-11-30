"""Wave 44 (w3): fn_8046C0D4's saved registers against the declaration order of its locals.
Retail: desc r31, primitive r30, geom r29, headerSize r28, the second loop's offset r27, instSize
r26, i and the instance data r25, listsSize and data r24, size and lists r23, entry r22, owner and
header r21, ownerRef and listSize r20."""
SCORE = ["fn_8046C0D4"]
NAMES = ["RwGameCubeArrays arrays", "u16 *indices[26]", "s32 instSize", "RwGameCubeInstHeader *header", "u32 headerSize",
         "u32 listsSize", "u32 primitive", "u32 listSize", "u32 size", "RwResEntry *entry", "RwGameCubeVtxDesc *desc",
         "RwGameCubeDisplayList *lists", "u8 *instData", "u8 *data", "u32 i", "s32 j", "RpMorphTarget *morph"]
OLD = "".join("    %s;\n" % n for n in NAMES) + "\n    desc = fn_8046BEC4(geom);\n"
KEY = {n.split()[-1].lstrip("*").split("[")[0]: n for n in NAMES}
def order(names):
    rest = [k for k in KEY if k not in names]
    return [(OLD, "".join("    %s;\n" % KEY[k] for k in list(names) + rest) + "\n    desc = fn_8046BEC4(geom);\n")]
REPL = {
    "cur": [],
    "prim_first": order(["primitive"]),
    "reverse": order(list(KEY)[::-1]),
    "retail_regs": order(["arrays", "indices", "desc", "primitive", "headerSize", "instSize", "i", "listsSize", "data", "size", "lists", "entry", "header", "listSize"]),
    "retail_regs_r": order(["arrays", "indices"] + ["desc", "primitive", "headerSize", "instSize", "i", "listsSize", "data", "size", "lists", "entry", "header", "listSize"][::-1]),
}
