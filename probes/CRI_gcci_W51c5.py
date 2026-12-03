"""Wave 51 (C5): gcci_exec_hn overflow block, drop the deleted copy of `over` so the block is not rescheduled."""
SCORE = ["fn_803CD8D4", "gcCiReqRd"]
NL = chr(10)
O = "                over = hn->pos * hn->sct_len - hn->fsize;" + NL + "                p = (char *)hn->buf + hn->tr_size - over;" + NL
REPL = {
 "base": [],
 "constover": [(O, "                const long over2 = hn->pos * hn->sct_len - hn->fsize;" + NL + "                p = (char *)hn->buf + hn->tr_size - over2;" + NL), ("memset(p, 0, over);" + NL + "                DCStoreRange(p, over);", "memset(p, 0, over2);" + NL + "                DCStoreRange(p, over2);")],
 "constboth": [(O, "                const long over2 = hn->pos * hn->sct_len - hn->fsize;" + NL + "                char *const p2 = (char *)hn->buf + hn->tr_size - over2;" + NL), ("memset(p, 0, over);" + NL + "                DCStoreRange(p, over);", "memset(p2, 0, over2);" + NL + "                DCStoreRange(p2, over2);")],
}
P = "                p = (char *)hn->buf + hn->tr_size - over;" + NL
REPL.update({
 "nest": [(O, "                p = (char *)hn->buf + hn->tr_size - (over = hn->pos * hn->sct_len - hn->fsize);" + NL)],
 "two": [(O, "                over = hn->pos * hn->sct_len;" + NL + "                over -= hn->fsize;" + NL + P)],
 "lenvar": [("            if (hn->pos * hn->sct_len > hn->fsize) {" + NL + O, "            len = hn->pos * hn->sct_len;" + NL + "            if (len > hn->fsize) {" + NL + "                over = len - hn->fsize;" + NL + P)],
 "paren": [(P, "                p = (char *)hn->buf + (hn->tr_size - over);" + NL)],
 "pidx": [(P, "                p = &((char *)hn->buf)[hn->tr_size - over];" + NL)],
 "nocse": [("static inline void gcci_exec_hn(GcciHn *hn) {", "#pragma opt_common_subs off" + NL + "static inline void gcci_exec_hn(GcciHn *hn) {")],
})
REPL.update({
 "uover": [("    long over;" + NL + "    char *p;" + NL + "    if (hn->used == 1", "    size_t over;" + NL + "    char *p;" + NL + "    if (hn->used == 1")],
 "pfirst": [("    long len;" + NL + "    long over;" + NL + "    char *p;" + NL, "    char *p;" + NL + "    long over;" + NL + "    long len;" + NL)],
 "overlast": [("    long len;" + NL + "    long over;" + NL + "    char *p;" + NL, "    long len;" + NL + "    char *p;" + NL + "    long over;" + NL)],
 "intover": [("    long over;" + NL + "    char *p;" + NL + "    if (hn->used == 1", "    int over;" + NL + "    char *p;" + NL + "    if (hn->used == 1")],
})
H = "/* One step of the server for one handle: polls its command block. */"
for prag in ["opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_pointer_analysis on", "opt_strength_reduction off", "opt_dead_code off", "scheduling once", "peephole off"]:
    REPL["P_" + prag.split()[0]] = [(H, "#pragma " + prag + NL + H)]
SYMBOLS = {"fn_803CD8D4": "void fn_803CD8D4(void) {"}
_B = open("build/t/gcci_body.txt").read().split(NL)
_inner = NL.join(_B[4:-1]).rstrip().rstrip("}")  # the if block
BODIES = {"fn_803CD8D4": {
 "direct": NL + "    int i;" + NL + "    GcciHn *hn;" + NL + "    long len;" + NL + "    long over;" + NL + "    char *p;" + NL + "    for (i = 0; i < 40; i++) {" + NL + "    hn = &gcci_hn[i];" + NL + _inner + NL + "    }" + NL,
 "direct2": NL + "    int i;" + NL + "    for (i = 0; i < 40; i++) {" + NL + "    GcciHn *hn = &gcci_hn[i];" + NL + "    long len;" + NL + "    long over;" + NL + "    char *p;" + NL + _inner + NL + "    }" + NL,
}}
import itertools
_decl = {"hn": "    GcciHn *hn;", "len": "    long len;", "over": "    long over;", "p": "    char *p;"}
for perm in itertools.permutations(["hn", "len", "over", "p"]):
    BODIES["fn_803CD8D4"]["d_" + "_".join(perm)] = NL + "    int i;" + NL + NL.join(_decl[k] for k in perm) + NL + "    for (i = 0; i < 40; i++) {" + NL + "    hn = &gcci_hn[i];" + NL + _inner + NL + "    }" + NL
REPL.update({
 "overlen": [(O, "                len = hn->pos * hn->sct_len - hn->fsize;" + NL + "                p = (char *)hn->buf + hn->tr_size - len;" + NL), ("memset(p, 0, over);" + NL + "                DCStoreRange(p, over);", "memset(p, 0, len);" + NL + "                DCStoreRange(p, len);")],
})
_D0 = "    long len;" + NL + "    long over;" + NL + "    char *p;" + NL + "    if (hn->used == 1"
_dd = {"len": "    long len;", "over": "    size_t over;", "p": "    char *p;"}
for perm in itertools.permutations(["len", "over", "p"]):
    REPL["u_" + "_".join(perm)] = [(_D0, NL.join(_dd[k] for k in perm) + NL + "    if (hn->used == 1")]
