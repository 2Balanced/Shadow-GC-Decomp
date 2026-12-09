"""Wave 60 (X1): fn_804165D8 on W60X1c's c_best1 (no flags local, doIt as the doIt loop's flag,
first loop's counters swapped, locals in the slot-model order). Variants: the doIt loop reading
layer->m_blend without the blend local (either read or both), and the type loop's type value in
a local of its own (`kind`) declared at several places.

Wave 60 X1 note (stopped when X2 matched the function; none of this is applied):
- A second, different 0-row shape exists, so instructions alone do not identify the source:
  f_next/f_prev/f_pos/f_found, g_*, h_block_kind, h_swap, i_and_else are all 0 rows, 0 wrong.
  Its changes: no flags local (blend->m_flags read in place, a CSE temporary); doIt itself as
  the doIt loop's flag; the first loop's counters swapped (outer j, inner i); locals declared
  `blend pos found layer prev reused free next index seen doIt n2 type j count i kind`; the
  type loop's flag a local of its own (seen) and its type value another (kind); that loop and
  the doIt loop reading layer->m_blend and work->m_layerCount without the blend/count locals;
  the type loop's order value in next (or prev, pos, found) instead of index.
- None has retail's @N count: every 0-row form is -1 from @3929 on (kind removes type's later
  lifetime). Costs measured here: a later lifetime 1, a CSE temporary 1, a declared or block
  local 0, an unused declaration 0. i_and_else (an else-if's nested if merged into &&) moves
  @2912 on by -1 and @3929 on by -3, so && is counted before the unit's first constants.
- Rows on the way: base 285, t_seen_for 268, nf_all 157, nfa_doit 132, c_orig_swap 103,
  c_best1 45, d_nb12_kind_* 14, e_nbt_nct 13, f_* 0. Tools: build/t/fastsim.py (allocator
  simulation, agrees with the compiler on every variant measured), want2.py, refine.py,
  numtry.py/varsplit2.py (slot model: a slot's web reassigned to another variable)."""
import importlib.util
import re
import os

_spec = importlib.util.spec_from_file_location("w60c", os.path.join("probes", "Game_MotionPlayWork_W60X1c.py"))
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
S0 = _c.S0
BEST1 = list(_c.BEST1)
# the swapped body of c_best1, with the indentation left by the flags removal repaired
BODY = _c.BODY.replace(_c.FIRST, _c.SWAP, 1).replace(
    "blend = layer->m_blend;\n                        if (", "blend = layer->m_blend;\n                if (").replace(
    "blend = layer->m_blend;\n                                if (", "blend = layer->m_blend;\n                    if (").replace(
    "blend = layer->m_blend;\n                        if (!(blend->m_flags & 2)) {\n                type",
    "blend = layer->m_blend;\n            if (!(blend->m_flags & 2)) {\n                type")


def section(body, start, end):
    a = body.index(start)
    b = body.index(end, a)
    return a, b


def nb_doit(body, which=(1, 2)):
    a, b = section(body, "for (j = 0, doIt = 0; j < work->m_layerCount; j++) {", "        if (!doIt) {")
    s = body[a:b]
    i1 = s.index("                    blend = layer->m_blend;\n")
    i2 = s.index("            blend = layer->m_blend;\n", i1 + 10)
    p1, mid, p2 = s[:i2], s[i2:i2 + len("            blend = layer->m_blend;\n")], s[i2 + len("            blend = layer->m_blend;\n"):]
    if 1 in which:
        p1 = p1.replace("                    blend = layer->m_blend;\n", "").replace("blend->", "layer->m_blend->")
    if 2 in which:
        mid = ""
        p2 = p2.replace("blend->", "layer->m_blend->")
    return body[:a] + p1 + mid + p2 + body[b:]


def kind(body):
    a, b = section(body, "for (j = 0, seen = 0; j < n2; j++) {", "for (j = 0, pos = -1; j < n2; j++) {")
    s = body[a:b].replace("type = ", "kind = ").replace("(type == 1)", "(kind == 1)")
    return body[:a] + s + body[b:]


def make(order, body):
    return [(S0, _c.header(order) + body)]


def ins(order, name, before):
    o = list(order)
    o.insert(o.index(before) if before else len(o), name)
    return o


REPL = {
    "d_base": make(BEST1, BODY),
    "d_nb12": make(BEST1, nb_doit(BODY)),
    "d_nb1": make(BEST1, nb_doit(BODY, (1,))),
    "d_nb2": make(BEST1, nb_doit(BODY, (2,))),
    "d_kind_end": make(ins(BEST1, "kind", None), kind(BODY)),
    "d_kind_type": make(ins(BEST1, "kind", "type"), kind(BODY)),
    "d_nb12_kind_end": make(ins(BEST1, "kind", None), kind(nb_doit(BODY))),
    "d_nb12_kind_type": make(ins(BEST1, "kind", "type"), kind(nb_doit(BODY))),
    "d_nb12_kind_first": make(["kind"] + BEST1, kind(nb_doit(BODY))),
}
SCORE = ["fn_804165D8"]


def nb_type(body, blend=True, count=True):
    a, b = section(body, "        count = work->m_layerCount;\n        n2 = count * 2;\n        for (j = 0, seen = 0;",
                   "for (j = 0, pos = -1; j < n2; j++) {")
    s = body[a:b]
    if blend:
        s = s.replace("            blend = layer->m_blend;\n                if (", "            if (")
        s = s.replace("blend->", "layer->m_blend->")
    if count:
        s = s.replace("        count = work->m_layerCount;\n        n2 = count * 2;\n", "        n2 = work->m_layerCount * 2;\n")
        s = s.replace("index + count]", "index + work->m_layerCount]")
    return body[:a] + s + body[b:]


KB = kind(nb_doit(BODY))
KO = ins(BEST1, "kind", None)
REPL["e_nbt"] = make(KO, nb_type(KB, True, False))
REPL["e_nct"] = make(KO, nb_type(KB, False, True))
REPL["e_nbt_nct"] = make(KO, nb_type(KB, True, True))


def type_index(body, var):
    a, b = section(body, "        n2 = work->m_layerCount * 2;\n        for (j = 0, seen = 0;", "for (j = 0, pos = -1; j < n2; j++) {")
    s = body[a:b]
    for o in ("index = work->m_order[j];", "if (index == -1)", "m_layers[index]", "[index + work->m_layerCount]",
              "m_parents[index]", "if (index == to)"):
        assert o in s, o
        s = s.replace(o, o.replace("index", var))
    assert "index" not in s, s
    return body[:a] + s + body[b:]


EB = nb_type(KB, True, True)
for _v in ("next", "prev", "pos", "found"):
    REPL["f_" + _v] = make(KO, type_index(EB, _v))

FB = type_index(EB, "next")
TYPES = _c.TYPES
REPL["g_k_end"] = make(KO + ["k"], FB)
REPL["g_k_first"] = make(["k"] + KO, FB)
REPL["g_flags_end"] = make(KO + ["flags"], FB)
REPL["g_k_flags"] = make(KO + ["k", "flags"], FB)


def loop_flag_found(body):
    a, b = section(body, "        n2 = work->m_layerCount * 2;\n        for (j = 0, seen = 0;", "for (j = 0, pos = -1; j < n2; j++) {")
    s = body[a:b].replace("seen", "found")
    return body[:a] + s + body[b:]


def swap_kind_type(body):
    a = body.index("        layer = &work->m_layers[from];\n        if (layer->m_flags2 & 0x200) {\n            type =")
    b = body.index("for (j = 0, pos = -1; j < n2; j++) {", a)
    s = re.sub(r"\btype\b", "@", body[a:b])
    s = re.sub(r"\bkind\b", "type", s).replace("@", "kind")
    return body[:a] + s + body[b:]


def block_kind(body):
    a, b = section(body, "        n2 = work->m_layerCount * 2;\n        for (j = 0, seen = 0;", "for (j = 0, pos = -1; j < n2; j++) {")
    s = body[a:b].replace("                kind = 3;\n", "                int kind = 3;\n\n", 1)
    return body[:a] + s + body[b:]


KO_NS = [v for v in KO if v != "seen"]
REPL["h_found"] = make(KO_NS, loop_flag_found(FB))
# kind holds the value read before the loop (initialised to 3 at the top), type the loop's
REPL["h_swap"] = [(S0, _c.header(KO).replace("    type = 3;\n", "    kind = 3;\n") + swap_kind_type(FB))]
REPL["h_block_kind"] = make([v for v in KO if v != "kind"], block_kind(FB))

# @N: the loop's type value in a local of its own (kind) gives back the number of type's second
# lifetime; forms that cost one more with the same code
AND_ELSE = ("                } else if (layer->m_blend->m_flags & 1) {\n"
            "                    if (from == work->m_parents[next]) {\n"
            "                        kind = layer->m_blend->m_type;\n"
            "                    }\n"
            "                }\n",
            "                } else if ((layer->m_blend->m_flags & 1) && from == work->m_parents[next]) {\n"
            "                    kind = layer->m_blend->m_type;\n"
            "                }\n")
AND_IF = ("                if (layer->m_flags2 & 0x200) {\n"
          "                    if (from == work->m_parents[next + work->m_layerCount]) {\n"
          "                        kind = layer->m_blend->m_mode;\n"
          "                    }\n"
          "                } else",
          "                if (layer->m_flags2 & 0x200) {\n"
          "                    if (from == work->m_parents[next + work->m_layerCount]) {\n"
          "                        kind = layer->m_blend->m_mode;\n"
          "                    }\n"
          "                } else")
assert AND_ELSE[0] in FB, "and_else"
REPL["i_and_else"] = make(KO, FB.replace(*AND_ELSE))
