"""Wave 60 (X2): fn_804165D8 matched (285 rows in the brief's count, 202 instruction rows in
build-side harnesses -> 0; @N count unchanged, the unit links, main.dol OK). Run with
tools/pprobe.py (-p Game_MotionPlayWork_W60X2a); every variant undoes one lever of the kept source
(scores: instruction rows / values in other registers / @N shift against the kept source).

How it was found (tools/alloctrace.py graphs + tools/colsim.py on relabelled graphs, one process):
- Retail's colouring is a proper colouring of our graph: the values are the same, numbered in
  another order. The order of the later lifetimes ("webs") of reused variables is: grouped by
  variable, the variable assigned first highest (in source order of the first assignment, which
  a declaration's initialiser counts as even when it is dead and dropped before allocation;
  initialised variables come out above all others, in reverse declaration order); inside a
  variable in source order. A model of that rule reproduced the traced graphs exactly and a search
  over declaration orders and initialised sets found the configuration (build/t/msearch3.py).
- Blend and flags read in place (layer->m_blend->m_flags) at the first pass's break test (A1),
  the do pass's break test (A2) and flag test (B2): their values become common subexpressions,
  numbered above the variables (202 -> 90 rows with pos, found, doIt, reused, count, free, n2,
  type, i, j, index, prev, next, layer, blend, flags declared in that order). The first pass's flag
  test keeps blend and flags (B1), so the second pass's blend and flags are later lifetimes.
- `int found = 0;` (dead) moved found's later lifetimes to the top: 90 -> 58 rows; the full
  initialised set {flags, count, found, blend, n2, j} with the kept declaration order: 22 rows,
  6 values (all six are needed: "U_noinit_*").
- Copied zeros: GC/2.7's pcode CSE turns a repeated `li 0` into `mr` when the REPEATED li's value
  is a compiler temporary (a later lifetime); a declared local's first lifetime keeps its own li.
  Retail's do pass has `li r8,0 (j); mr r7,r8 (found)`, its first and second passes three li, so
  the second pass flags the target with a local of its own (seen). With found there the li that
  the mr copies frees it and is scheduled before the counter's (2 rows even where every value
  has retail's register: do pass flag as doIt, found not initialised); in the kept source
  "U_found_flag" is 39 rows / 24 values, +1 @N from @3559. found's zero written after the
  counter's (`for (j = 0, found = 0; ...)`) gives the first pass and do pass retail's order
  ("U_found_first_pass1": 3 rows, "U_found_first_do": 2 rows).
- `seen` costs one @N number less than a later lifetime of found; the first reusable-layer
  search's bound read as the second search reads it (work->m_layerCount, not count) gives it back
  with the same code ("U_count_bound": 0 rows, -1 from @3559 on). if/else forms cost their number
  at parse time instead (+1 from @3130 on: not retail's).
- reused cleared by a statement after the declarations: doIt's li is scheduled first
  ("U_reused_init": 2 rows).
- Results of the table (rows / values in other registers): U_noinit_flags 6/2, _count 14/5,
  _found 56/24, _blend 28/18, _n2 93/55, _j 24/14 (@N unchanged); U_B1_inplace 25/18;
  U_A1_variable 11/4; U_A2_variable 3/1.
Shapes tried and not kept (all measured with the harness, @N against the kept source):
- inline accessors BlendOf(layer) / FlagsOf(blend) at all or single sites: 94-204 rows, +1..+2 @N;
- the second pass's flags as a common subexpression (blend->m_flags & 2 / & 1): 19 rows, +1 @N;
  its blend too: 32 rows; blend alone: 32 rows (+1, +2 @N);
- the do pass's flag as doIt (`for (j = 0, doIt = 0; ...)`, if (!doIt) return 0;) with found in
  the second pass: 2 rows (the found li scheduled first), @N unchanged;
- n2 bounds written count * 2 (first pass pos search or flag loop: 0 rows but +1 @N from @3559;
  second pass: 10 rows); the outer free-slot loop's bound as work->m_layerCount: 0 rows, @N
  unchanged (kept the reusable search instead: it makes the two searches the same text);
- the final block through a blend variable: 16 rows (one load instead of three).
"""
import re
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()


def fn(sig):
    a = SRC.index(sig)
    return SRC[a:SRC.index("\n}\n", a) + 3]


S = fn('extern "C" int fn_804165D8(MotionPlayWork *work, int mode, int from, int to) {')
V = {}
for v, decl in (("flags", "    u32 flags = 0;\n"), ("count", "    int count = 0;\n"), ("found", "    int found = 0;\n"),
                ("blend", "    MotionBlend *blend = 0;\n"), ("n2", "    int n2 = 0;\n"), ("j", "    int j = 0;\n")):
    V["U_noinit_" + v] = [(S, S.replace(decl, decl.replace(" = 0;", ";"), 1))]
V["U_reused_init"] = [(S, S.replace("    int reused;\n", "    int reused = 0;\n", 1).replace("    reused = 0;\n", "", 1))]
V["U_count_bound"] = [(S, S.replace("    if (free == -1) {\n        for (j = 0; j < work->m_layerCount; j++) {",
                                    "    if (free == -1) {\n        for (j = 0; j < count; j++) {", 1))]
V["U_found_flag"] = [(S, re.sub(r"\bseen\b", "found", S.replace("    int seen;\n", "", 1)))]
V["U_found_first_pass1"] = [(S, S.replace("            for (j = 0, found = 0; j < n2; j++) {",
                                          "            found = 0;\n            for (j = 0; j < n2; j++) {", 1))]
V["U_found_first_do"] = [(S, S.replace("        for (j = 0, found = 0; j < work->m_layerCount; j++) {",
                                       "        found = 0;\n        for (j = 0; j < work->m_layerCount; j++) {", 1))]
B1 = ("                blend = layer->m_blend;\n                flags = blend->m_flags;\n                if (!(flags & 2)) {\n"
      "                    if (layer->m_flags2 & 0x200) {\n                        break;\n                    }\n"
      "                    if (!(flags & 1)) {\n                        found = 1;\n"
      "                    } else if ((flags & 1) && blend->m_type == 0) {\n")
V["U_B1_inplace"] = [(S, S.replace(B1, B1.replace("                blend = layer->m_blend;\n                flags = blend->m_flags;\n", "")
                                   .replace("(flags & 2)", "(layer->m_blend->m_flags & 2)").replace("(flags & 1)", "(layer->m_blend->m_flags & 1)")
                                   .replace("blend->m_type", "layer->m_blend->m_type"), 1))]
A1 = ("                    if (!(layer->m_blend->m_flags & 1)) {\n                        break;\n                    }\n"
      "                    if ((layer->m_blend->m_flags & 1) && layer->m_blend->m_type == 0) {\n")
A1v = ("                    blend = layer->m_blend;\n                    if (!(blend->m_flags & 1)) {\n                        break;\n                    }\n"
       "                    if ((blend->m_flags & 1) && blend->m_type == 0) {\n")
V["U_A1_variable"] = [(S, S.replace(A1, A1v, 1))]
k = S.index(A1, S.index(A1) + 1)
V["U_A2_variable"] = [(S, S[:k] + A1v + S[k + len(A1):])]
REPL = V
FNS = ["fn_804165D8"]
SCORE = FNS
