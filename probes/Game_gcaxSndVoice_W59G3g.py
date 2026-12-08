"""Wave 59 (agent G3): fn_8043C89C: types on the list step (a conversion between the call's result,
the inline's result, next and node might keep one chain copy live across node's definition)."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
DNEXT = v("    GcaxListNode *next;\n")
STEP = v("                    next = NextNode(list, node);\n                    node = next;\n")
TEST = v("                    if (next != NULL && next->m_item != NULL) {\n"
         "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item,")
for s in (INL, DNEXT, STEP, TEST):
    assert SRC.count(s) == 1, s
REPL = {
    "inl_void": [(INL, v("static inline void *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
                         "    return fn_8043B3DC(list, node);\n}\n"))],
    "inl_u32": [(INL, v("static inline u32 NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
                        "    return (u32)fn_8043B3DC(list, node);\n}\n")),
                (STEP, v("                    next = (GcaxListNode *)NextNode(list, node);\n                    node = next;\n"))],
    "next_void": [(DNEXT, v("    void *next;\n")),
                  (TEST, v("                    if (next != NULL && ((GcaxListNode *)next)->m_item != NULL) {\n"
                           "                        fn_8043CA7C(bank, (GcaxVoice *)((GcaxListNode *)next)->m_item,"))],
    "next_u32": [(DNEXT, v("    u32 next;\n")),
                 (STEP, v("                    next = (u32)NextNode(list, node);\n                    node = (GcaxListNode *)next;\n")),
                 (TEST, v("                    if (next != 0 && ((GcaxListNode *)next)->m_item != NULL) {\n"
                          "                        fn_8043CA7C(bank, (GcaxVoice *)((GcaxListNode *)next)->m_item,"))],
    "inl_u32_next_u32": [(INL, v("static inline u32 NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
                                 "    return (u32)fn_8043B3DC(list, node);\n}\n")),
                         (DNEXT, v("    u32 next;\n")),
                         (STEP, v("                    next = NextNode(list, node);\n                    node = (GcaxListNode *)next;\n")),
                         (TEST, v("                    if (next != 0 && ((GcaxListNode *)next)->m_item != NULL) {\n"
                                  "                        fn_8043CA7C(bank, (GcaxVoice *)((GcaxListNode *)next)->m_item,"))],
}


def body(b):
    return [(INL, v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n" + b + "}\n"))]


REPL["inl_wnode_call"] = body("    node = fn_8043B3DC(list, node);\n    return node;\n")
REPL["inl_wnode_ret"] = body("    return node = fn_8043B3DC(list, node);\n")
REPL["inl_wlist_call"] = body("    list = (GcaxListNode **)fn_8043B3DC(list, node);\n    return (GcaxListNode *)list;\n")

# chained assignments through casts: does the outer assignment read the inner temp or the variable?
def stp(s):
    return [(STEP, v(s))]
REPL["c_node_cast_next"] = stp("                    node = (GcaxListNode *)(next = NextNode(list, node));\n")
REPL["c_node_void_next"] = stp("                    node = (void *)(next = NextNode(list, node));\n")
REPL["c_next_cast_node"] = stp("                    next = (GcaxListNode *)(node = NextNode(list, node));\n")
REPL["c_next_void_node"] = stp("                    next = (void *)(node = NextNode(list, node));\n")
REPL["c_nextvoid_chain"] = [(DNEXT, v("    void *next;\n")),
                            (STEP, v("                    node = next = NextNode(list, node);\n")),
                            (TEST, v("                    if (next != NULL && ((GcaxListNode *)next)->m_item != NULL) {\n"
                                     "                        fn_8043CA7C(bank, (GcaxVoice *)((GcaxListNode *)next)->m_item,"))]
REPL["c_nextu32_chain"] = [(DNEXT, v("    u32 next;\n")),
                           (STEP, v("                    node = (GcaxListNode *)(next = (u32)NextNode(list, node));\n")),
                           (TEST, v("                    if (next != 0 && ((GcaxListNode *)next)->m_item != NULL) {\n"
                                    "                        fn_8043CA7C(bank, (GcaxVoice *)((GcaxListNode *)next)->m_item,"))]
REPL["c_comma"] = stp("                    node = (next = NextNode(list, node), next);\n")
REPL["c_cond"] = stp("                    node = (next = NextNode(list, node)) != NULL ? next : NULL;\n")

# node from a temporary other than next (c_cond showed the fork: node := the ?: temp while next stays
# live across node's definition gives node its 30th neighbour and retail's colours, at 82 instructions)
def nd(expr, extra=None):
    r = [(STEP, v("                    next = NextNode(list, node);\n                    node = %s;\n" % expr))]
    if extra:
        r.append((INL, INL + v(extra)))
    return r
SAME = "static inline GcaxListNode *Same(GcaxListNode *n) {\n    return n;\n}\n"
REPL.update({
    "f_same": nd("Same(next)", SAME),
    "f_comma2": nd("(next, next)"),
    "f_u32": nd("(GcaxListNode *)(u32)next"),
    "f_plus0": nd("next + 0"),
    "f_index0": nd("&next[0]"),
    "f_derefaddr": nd("&*next"),
    "f_const_cond": nd("1 ? next : NULL"),
    "f_eq_arms": nd("next != NULL ? next : next"),
    "f_cond_null": nd("next ? next : NULL"),
    "f_cond_same": nd("next ? next : next"),
    "f_null_cond": nd("next == NULL ? NULL : next"),
    "f_nextnull": nd("next == NULL ? next : next"),
})

# the fork without NextNode's own copy: direct call, node through an identity inline
REPL["f_same_direct"] = [(STEP, v("                    next = fn_8043B3DC(list, node);\n                    node = Same(next);\n")),
                         (INL, INL + v(SAME))]
