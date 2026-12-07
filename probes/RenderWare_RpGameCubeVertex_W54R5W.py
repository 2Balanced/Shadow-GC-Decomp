"""Wave 54 (R5): fn_80466194 - shapes that spend one more @N temporary (ours @348 against retail's
@349 for its first jump table, with fn_80465ED4's @165-167 now equal to retail's)."""
import re
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
SZ = "        RW_ELEMENT_SIZE(size, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4))\n"
assert SZ in F
REPL = {
 "size_inl": [(F, F.replace(SZ, "        size = rwElementSize(*(u32 *)(((u8 *)descriptors + i * 0x18) + 4));\n"))],
 "same_one": [(F, F.replace("                    s32 same2;\n", "").replace("same2", "same").replace(
     "                    s32 same;\n", "").replace("        u32 size;\n", "        u32 size;\n        s32 same;\n"))],
 "same_fn": [(F, F.replace("                    s32 same2;\n", "").replace("same2", "same").replace(
     "                    s32 same;\n", "").replace("    u32 offset;\n    u32 i;\n", "    u32 offset;\n    u32 i;\n    s32 same;\n"))],
 "link_inl_first": [(F, F.replace("                    s8 link = ((u8 *)descriptors + i * 0x18)[8];\n", "                    s8 link = d[8];\n"))],
 "v_web": [(F, F)],
}
# round 2: the shared `same` (retail's @N count) with the link size copies kept
(_o, SAME), = REPL["same_one"]
LS = "                    u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n"
assert LS in SAME
for pr in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_loop_invariants"):
    REPL["same_" + pr] = [(F, "#pragma %s off\n" % pr + SAME + "#pragma %s reset\n" % pr)]
REPL["same_lsfn"] = [(F, SAME.replace(LS, "                    linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n").replace(
    "        s32 same;\n", "        s32 same;\n        u32 linkSize;\n"))]
REPL["same_lsfn2"] = [(F, SAME.replace(LS, "                    linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n").replace(
    "    u32 offset;\n    u32 i;\n", "    u32 offset;\n    u32 i;\n    u32 linkSize;\n"))]
REPL["same_lsblk"] = [(F, SAME.replace(LS, "                    u32 linkSize;\n                    linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n"))]
# round 3: opt_lifetimes off with and without opt_dead_assignments off
_DA = "#pragma opt_dead_assignments off\n"
REPL["same_lt_noDA"] = [(_DA + "u32 *fn_80466194(", "u32 *fn_80466194("), (F, "#pragma opt_lifetimes off\n" + SAME + "#pragma opt_lifetimes reset\n")]
REPL["two_lt"] = [(F, "#pragma opt_lifetimes off\n" + F + "#pragma opt_lifetimes reset\n")]
REPL["two_lt_noDA"] = [(_DA + "u32 *fn_80466194(", "u32 *fn_80466194("), (F, "#pragma opt_lifetimes off\n" + F + "#pragma opt_lifetimes reset\n")]
REPL["same_lt_prop"] = [(F, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + SAME + "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")]
