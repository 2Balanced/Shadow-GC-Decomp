"""Wave 56 (R2): fn_8046CB94 after the descriptor copy (vdesc): the last two rows are the order of
fn_8046E594's index-array address and strip flag (retail: clrlwi r7 before addi r5)."""
SCORE = ["fn_8046CB94"]
OLD = """            u32 vertexSize = fn_8046ACBC(desc);
            fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices,
                        world->flags & 1, vertexSize, 1, primitive, &sector->unk6C);
"""
def call(pre, split="world->flags & 1", vs="vertexSize", num="((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices"):
    return pre + """            fn_8046E594(desc, *lists, indices, %s,
                        %s, %s, 1, primitive, &sector->unk6C);
""" % (num, split, vs)
VS = "            u32 vertexSize = fn_8046ACBC(desc);\n"
REPL = {
    "split_u32": [(OLD, call(VS + "            u32 split = world->flags & 1;\n", "split"))],
    "split_s32": [(OLD, call(VS + "            s32 split = world->flags & 1;\n", "split"))],
    "direct": [(OLD, call("", vs="fn_8046ACBC(desc)"))],
    "num": [(OLD, call(VS + "            u32 num = ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices;\n", num="num"))],
    "split_first": [(OLD, call("            u32 vertexSize;\n            s32 split;\n            vertexSize = fn_8046ACBC(desc);\n            split = world->flags & 1;\n", "split"))],
    "flags": [(OLD, call(VS + "            u32 flags = world->flags;\n", "flags & 1"))],
}
PROTO = "                 s32 split, u32 vertexSize, s32 swap, u32 command, const RwV3d *offset);"
HDR = {}
for t in ("u8", "s8", "u16", "s16", "u32", "int", "unsigned int", "RwBool", "u8 *"):
    n = "proto_" + t.replace(" ", "_").replace("*", "p")
    HDR[n] = {"Game/rw/r4.h": [(PROTO, PROTO.replace("s32 split", t + " split"))]}
    REPL[n] = []
REPL["fn_vs"] = [("""    s32 numVertices;
    s32 numLists;
    for (*offset = 0""", """    s32 numVertices;
    s32 numLists;
    u32 vertexSize;
    for (*offset = 0"""), (OLD, call("            vertexSize = fn_8046ACBC(desc);\n"))]
REPL["ne0"] = [(OLD, call(VS, "(world->flags & 1) != 0"))]
REPL["cast"] = [(OLD, call(VS, "(s32)(world->flags & 1)"))]
