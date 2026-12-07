"""Wave 54 (R5): @N budget - retail's names run 8 ahead of ours from fn_804A6F8C's local tables on
(@95-97 against @87-89, @576/@578 against @568/@570): a helper of the triangle lookups (the seven
pointer stores) as an inline shared by them."""
SCORE = ["fn_804A6CDC", "fn_804A6E34", "fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
TAILN = """    tri->pos[0] = pos + v0 * (tri->posSize * 3);
    tri->pos[1] = pos + n1 * (tri->posSize * 3);
    tri->pos[2] = pos + n2 * (tri->posSize * 3);
    tri->nbt = nbt + v0 * (tri->nbtSize * 9);
    tri->uv[0] = uv + v0 * (tri->uvSize * 2);
    tri->uv[1] = uv + n1 * (tri->uvSize * 2);
    tri->uv[2] = uv + n2 * (tri->uvSize * 2);
"""
assert src.count(TAILN) == 2
TAILV = TAILN.replace("n1", "v1").replace("n2", "v2")
assert src.count(TAILV) == 2, src.count(TAILV)
HELP = """static inline void GcnSetTriangle(GcnStripTriangle *tri, u8 *pos, u8 *nbt, u8 *uv, u32 v0, u32 v1,
                                  u32 v2) {
""" + TAILV + "}\n\n"
ANCH = "/* Strip triangle `i` of 8-bit indices"
assert ANCH in src
CALLN = "    GcnSetTriangle(tri, pos, nbt, uv, v0, n1, n2);\n"
CALLV = "    GcnSetTriangle(tri, pos, nbt, uv, v0, v1, v2);\n"
REPL = {
 "help_strip": [(ANCH, HELP + ANCH), (TAILN, CALLN), (TAILN, CALLN)],
 "help_all": [(ANCH, HELP + ANCH), (TAILN, CALLN), (TAILN, CALLN), (TAILV, CALLV), (TAILV, CALLV)],
 "help_unused": [(ANCH, HELP + ANCH)],
}
_ALL = REPL["help_all"]
REPL = {
 "help_all": _ALL,
 "all_depth": [("/* Strip triangle `i` of 8-bit indices", "#pragma inline_depth(8)\n/* Strip triangle `i` of 8-bit indices")] + _ALL,
 "all_plain_inline": [(ANCH, HELP.replace("static inline", "inline") + ANCH)] + _ALL[1:],
 "all_noprop_on": [(ANCH, HELP.replace("static inline void", "#pragma opt_propagation on\nstatic inline void") + ANCH)] + _ALL[1:],
}
