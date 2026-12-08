"""Wave 59 (X1): fn_8041DBD4 and fn_8041ED8C matched; fn_804165D8 still open (registers only).
Run with build-side harnesses or tools/pprobe.py (-p Game_MotionPlayWork_W59X1); every variant is
relative to the kept source and undoes one lever (scores are rows / differing register pairs and
the @N shift against the kept source).

fn_8041DBD4 (35 rows -> 0):
- base = &result / &s_matrices[parent]; dst = base; blended from base (as fn_8041D89C and
  fn_8041E124 write it): 35 -> 22 rows, @N unchanged (undone in the kept source, "D_dst_only": 43).
- x, y, z through the inline RadToAngle(const float *): its three results are coalesced copies
  that give x, y and the parent matrix retail's registers: 0 rows ("D_plain_angles": 22, -3 @N).
  A float parameter (RadToAngle(float)) also gives 0 rows but costs 9 @N numbers, the pointer 3.
- opt_propagation off around the function (-1 @N) and the two identity blocks written out instead
  of TopMatrix() (-1 each, same code; written out without the block local: 155-173 rows):
  @N back to retail's ("D_inline_units": 0 rows, +2 from @6034 on; "D_po_on": 167 rows, +1).
fn_8041ED8C (61 rows -> 0):
- RadToAngle for x, y, z alone: 74 rows ("E_plain_angles" from the kept source: 79); with the two stack-top copies back into lbl_805E12E0
  (sites 2 and 4 of the four fn_80411700 calls) through StackTop(): 35 rows (5 nodes); other
  subsets of the four sites 60-74 rows ("E_direct_tops": 89).
- entries declared first (as fn_8041D89C): 8 rows (again/m swapped); m declared before again:
  0 rows ("E_entries_late": 27, "E_again_first": 8).
- the five @N numbers those cost (three RadToAngle, two StackTop) come back from the stack top
  written out in the first layer's block (-1) and in fn_8041F290 and fn_8041F6F0 (-2 each, all
  code identical), so @6724 (first used by fn_8041FF0C) keeps its number; only the unnamed extab
  numbers of fn_8041ED8C and fn_8041F290 move ("E_tm_inline": +1 from @6724 on).
  Written out single TopMatrix() calls in fn_8041F290, F6F0, FA20, FAD8, FD0C and FED0 are each
  -1 with no row change; fn_8041FCC0's is not (9 rows).
fn_804165D8 (285 rows, 102 of 178 nodes, not kept): colsim finds no renumbering of one or two
nodes (best 77 wrong: type and doIt moved together). OrderAt/LayerAt/LayerCount at each single site
("S_ord*", "S_lay*", "S_cnt*": best 89 nodes, cnt00) or all sites; the duplicated search for a
reusable layer as an inline taking free and reused by reference or pointer ("S_reusable_*": 101-103
nodes, @N -5..-20); the loop's type as a variable of its own at every declaration position
("S_other_at*": 288-299 rows); type set to 3 where first needed ("S_type_late": 301 rows).
"""
import re
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()


def fn(sig):
    a = SRC.index(sig)
    return SRC[a:SRC.index("\n}\n", a) + 3]


D = fn('extern "C" void fn_8041DBD4(void *data) {')
E = fn('extern "C" void fn_8041ED8C(void *data) {')
S = fn('extern "C" int fn_804165D8(MotionPlayWork *work, int mode, int from, int to) {')
TM = "&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]"
V = {}
V["D_plain_angles"] = [(D, D.replace("x = RadToAngle(&angles->x);", "x = 65536.0f * angles->x / 6.2831855f;")
                        .replace("y = RadToAngle(&angles->y);", "y = 65536.0f * angles->y / 6.2831855f;")
                        .replace("z = RadToAngle(&angles->z);", "z = 65536.0f * angles->z / 6.2831855f;"))]
V["D_dst_only"] = [(D, D.replace("fn_8042062C(dst, src, base,", "fn_8042062C(dst, src, dst,"))]
V["D_inline_units"] = [(D, D.replace("Mtx34f *unit = " + TM + ";", "Mtx34f *unit = TopMatrix();"))]
V["D_po_on"] = [("#pragma opt_propagation off\n" + D + "#pragma opt_propagation reset\n", D)]
V["E_plain_angles"] = [(E, E.replace("x = RadToAngle(&angles->x);", "x = 65536.0f * angles->x / 6.2831855f;")
                        .replace("y = RadToAngle(&angles->y);", "y = 65536.0f * angles->y / 6.2831855f;")
                        .replace("z = RadToAngle(&angles->z);", "z = 65536.0f * angles->z / 6.2831855f;"))]
V["E_direct_tops"] = [(E, E.replace("StackTop()", "fn_80411700(lbl_805F13A8)"))]
V["E_entries_late"] = [(E, E.replace("    void **entries = (void **)args->m_entries;\n", "", 1)
                        .replace("    MotionLayerList *list = args->m_list;\n",
                                 "    MotionLayerList *list = args->m_list;\n    void **entries = (void **)args->m_entries;\n", 1))]
V["E_again_first"] = [(E, E.replace("    int m;\n    int n;\n    int again;\n", "    int n;\n    int again;\n    int m;\n", 1))]
V["E_tm_inline"] = [(E, E.replace("fn_8040BAC4(" + TM + ", &matrix);", "fn_8040BAC4(TopMatrix(), &matrix);"))]
# fn_804165D8: inline accessors at single sites
PAT = {
    "ord": (re.compile(r"work->m_order\[(\w+)\](?! =)"), lambda m: "OrderAt(work, %s)" % m.group(1)),
    "lay": (re.compile(r"&work->m_layers\[(\w+)\]"), lambda m: "LayerAt(work, %s)" % m.group(1)),
    "cnt": (re.compile(r"work->m_layerCount"), lambda m: "LayerCount(work)"),
}
for k, (rx, rep) in PAT.items():
    for i, m in enumerate(rx.finditer(S)):
        V["S_%s%02d" % (k, i)] = [(S, S[:m.start()] + rep(m) + S[m.end():])]
    V["S_%s_all" % k] = [(S, rx.sub(rep, S))]
SEARCH = """        for (j = 0; j < %s; j++) {
            index = work->m_order[j];
            if (index == -1) {
                break;
            }
            layer = &work->m_layers[index];
            if ((layer->m_blend->m_flags & 2) && !(layer->m_flags2 & 0x200)) {
                free = index;
                reused = 1;
                break;
            }
        }
"""
R1 = SEARCH % "count"
R2 = SEARCH.replace("\n        ", "\n    ").replace("        for", "    for", 1) % "work->m_layerCount"
R1 = "    if (free == -1) {\n" + R1 + "    }\n"
INL = ("inline void FindReusable(MotionPlayWork *work, int count, int &free, int &reused) {\n"
       "    int j;\n    int index;\n    MotionLayer *layer;\n\n"
       + (SEARCH % "count").replace("\n        ", "\n    ").replace("        for", "    for", 1) + "}\n\n")
CMT = SRC[SRC.rfind("\n/*", 0, SRC.index(S)) + 1:SRC.index(S)]
if R1 in S:
    V["S_reusable_ref_1"] = [(CMT + S, INL + CMT + S.replace(R1, "    if (free == -1) {\n        FindReusable(work, count, free, reused);\n    }\n"))]
LOOP = "                type = 3;\n"
d0 = S.index("{\n") + 2
d1 = S.index("\n\n", d0) + 1
decl = S[d0:d1].splitlines(True)
LB = S[S.index(LOOP):S.index("                if (index == to) {")]
for pos in range(len(decl) + 1):
    T = S[:d0] + "".join(decl[:pos] + ["    int other;\n"] + decl[pos:]) + S[d1:]
    V["S_other_at%02d" % pos] = [(S, T.replace(LB, LB.replace("type = ", "other = ").replace("(type == 1)", "(other == 1)")))]
V["S_type_late"] = [(S, S.replace("    int type = 3;\n", "    int type;\n").replace(
    "        layer = &work->m_layers[from];\n        if (layer->m_flags2 & 0x200) {",
    "        layer = &work->m_layers[from];\n        type = 3;\n        if (layer->m_flags2 & 0x200) {"))]
REPL = V
FNS = ["fn_8041DBD4", "fn_8041ED8C", "fn_804165D8"]
SCORE = FNS
