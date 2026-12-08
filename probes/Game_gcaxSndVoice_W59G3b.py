"""Wave 59 (agent G3): fn_8043C89C list-step chains.  Clique reading of the stuck graph (all 17 saved
values interfere): retail's push order needs node's stuck degree exactly 30 with the others as now
(layer <= 31, roff <= 32, table/region >= 32, the cost-2 values not above layers/regions), i.e. one
more coalesced neighbour for node alone, or (no NextNode, wave 57's 2-copy chain) one copy live with
all 17.  These variants put the call result through one more named copy so that the second
assignment from it happens while node is already live."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


DECL = v("    GcaxListNode *next;\n")
STEP = v("                    next = NextNode(list, node);\n                    node = next;\n")
for s in (DECL, STEP):
    assert SRC.count(s) == 1, s
ADECL = [(DECL, v("    GcaxListNode *next;\n    GcaxListNode *got;\n"))]


def st(s, decl=False):
    return (ADECL if decl else []) + [(STEP, v(s))]


REPL = {
    "kept": [],
    "direct": st("                    next = fn_8043B3DC(list, node);\n                    node = next;\n"),
    "a_inl_node_next": st("                    got = NextNode(list, node);\n                    node = got;\n"
                          "                    next = got;\n", True),
    "a_inl_next_node": st("                    got = NextNode(list, node);\n                    next = got;\n"
                          "                    node = got;\n", True),
    "a_dir_node_next": st("                    got = fn_8043B3DC(list, node);\n                    node = got;\n"
                          "                    next = got;\n", True),
    "a_dir_next_node": st("                    got = fn_8043B3DC(list, node);\n                    next = got;\n"
                          "                    node = got;\n", True),
    "inl_node_then_next": st("                    node = NextNode(list, node);\n                    next = node;\n"),
    "dir_node_then_next": st("                    node = fn_8043B3DC(list, node);\n                    next = node;\n"),
    "dir_chain_next_node": st("                    next = node = fn_8043B3DC(list, node);\n"),
    "dir_chain_node_next": st("                    node = next = fn_8043B3DC(list, node);\n"),
}

# got kept as a variable by a second (dead) definition, so `node = got; next = got;` stay copies
TOP = v("    node = NULL;\n    table = (GcaxProgramBank *)")
PRAG = v("#pragma opt_propagation off\nvoid fn_8043C89C(")
PEND = v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n")
for s in (TOP, PRAG, PEND):
    assert SRC.count(s) == 1, s
DA = [(PRAG, v("#pragma opt_propagation off\n#pragma opt_dead_assignments off\nvoid fn_8043C89C(")),
      (PEND, v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n"
               "#pragma opt_dead_assignments reset\n"))]
GTOP = [(TOP, v("    node = NULL;\n    got = NULL;\n    table = (GcaxProgramBank *)"))]
for nm, call in (("dir", "fn_8043B3DC"), ("inl", "NextNode")):
    for order in ("node_next", "next_node"):
        a, b = order.split("_")
        body = ("                    got = %s(list, node);\n                    %s = got;\n"
                "                    %s = got;\n") % (call, a, b)
        REPL["g2_%s_%s" % (nm, order)] = st(body, True) + GTOP
        REPL["g2_%s_%s_da" % (nm, order)] = st(body, True) + GTOP + DA

# got and next both kept by dead top definitions
G3TOP = [(TOP, v("    node = NULL;\n    got = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))]
for nm, call in (("dir", "fn_8043B3DC"), ("inl", "NextNode")):
    for order in ("node_next", "next_node"):
        a, b = order.split("_")
        body = ("                    got = %s(list, node);\n                    %s = got;\n"
                "                    %s = got;\n") % (call, a, b)
        REPL["g3_%s_%s" % (nm, order)] = st(body, True) + G3TOP
        REPL["g3_%s_%s_da" % (nm, order)] = st(body, True) + G3TOP + DA
# next alone kept by a dead top definition (direct call / inline), node = next as now
for nm, call in (("dir", "fn_8043B3DC"), ("inl", "NextNode")):
    body = "                    next = %s(list, node);\n                    node = next;\n" % call
    REPL["n1_%s" % nm] = st(body) + [(TOP, v("    node = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))]
    REPL["n1_%s_da" % nm] = REPL["n1_%s" % nm] + DA

# the inline stores the new node itself through a pointer to node
INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
assert SRC.count(INL) == 1
def pinl(body):
    return [(INL, INL + v("static inline GcaxListNode *StepNode(GcaxListNode **list, GcaxListNode **node) {\n"
                         + body + "}\n"))]
REPL["p_ret_assign"] = pinl("    return *node = fn_8043B3DC(list, *node);\n") + st(
    "                    next = StepNode(list, &node);\n")
REPL["p_assign_ret"] = pinl("    *node = fn_8043B3DC(list, *node);\n    return *node;\n") + st(
    "                    next = StepNode(list, &node);\n")
REPL["p_ret_assign_inl"] = pinl("    return *node = NextNode(list, *node);\n") + st(
    "                    next = StepNode(list, &node);\n")
REPL["p_local"] = pinl("    GcaxListNode *n = fn_8043B3DC(list, *node);\n    *node = n;\n    return n;\n") + st(
    "                    next = StepNode(list, &node);\n")

BODYS = v("                    next = NextNode(list, node);\n                    node = next;\n"
          "                    if (next != NULL && next->m_item != NULL) {\n"
          "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n")
assert SRC.count(BODYS) == 1
# propagation on for the function (the test and the item read then go through the call result)
NOP = [(PRAG, v("void fn_8043C89C(")), (PEND, v("            i++;\n        }\n    }\n}\n"))]
for nm, call in (("dir", "fn_8043B3DC"), ("inl", "NextNode")):
    REPL["np_%s_next" % nm] = NOP + st("                    next = %s(list, node);\n                    node = next;\n" % call)
    REPL["np_%s_node" % nm] = NOP + [(BODYS, v("                    node = %s(list, node);\n"
                                              "                    if (node != NULL && node->m_item != NULL) {\n"
                                              "                        fn_8043CA7C(bank, (GcaxVoice *)node->m_item, &layers[i], table, region, key,\n") % call)]

# next as a block-scope local with an initializer
DECLN = v("    GcaxListNode *next;\n")
KEYIF = v("                if (region->m_keyLow <= key && key <= region->m_keyHigh) {\n")
assert SRC.count(KEYIF) == 1
def blk(body):
    return [(DECLN, ""), (KEYIF, KEYIF + v("                    GcaxListNode *next;\n")), (STEP, v(body))]
def blki(body):
    return [(DECLN, ""), (KEYIF, KEYIF + v(body)), (STEP, "")]
REPL["blk_same"] = blk("                    next = NextNode(list, node);\n                    node = next;\n")
REPL["blk_init"] = blki("                    GcaxListNode *next = NextNode(list, node);\n                    node = next;\n")
REPL["blk_init_dir"] = blki("                    GcaxListNode *next = fn_8043B3DC(list, node);\n                    node = next;\n")
REPL["blk_chain"] = blk("                    node = next = NextNode(list, node);\n")
REPL["blk_init_chain"] = blki("                    GcaxListNode *next = node = NextNode(list, node);\n")
