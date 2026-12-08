"""Wave 59 (agent G3): fn_8043C89C, node needs one more neighbour (wave 58).  The dead-assignment
lever: `next = NULL;` where node is live and next is not; next (v39) is a coalesced copy of the
call result already next to all 16 other saved values, so a def of it where node lives adds
exactly the edge next-node.  Rows are pprobe's (python tools/pprobe.py -u Game/gcaxSndVoice
-p Game_gcaxSndVoice_W59G3).
"""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


PRAG = v("#pragma opt_propagation off\nvoid fn_8043C89C(")
PEND = v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n")
TOP = v("    node = NULL;\n    table = (GcaxProgramBank *)")
JINC = v("                j++;\n")
IINC = v("            i++;\n")
STEP = v("                    next = NextNode(list, node);\n                    node = next;\n")
IFEND = v("                                    first, data);\n                    }\n                }\n")
for s in (PRAG, PEND, TOP, JINC, IINC, STEP, IFEND):
    assert SRC.count(s) == 1, s

DA = [(PRAG, v("#pragma opt_propagation off\n#pragma opt_dead_assignments off\nvoid fn_8043C89C(")),
      (PEND, v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n"
               "#pragma opt_dead_assignments reset\n"))]

REPL = {
    "kept": [],
    "top_after": DA + [(TOP, v("    node = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))],
    "top_before": DA + [(TOP, v("    next = NULL;\n    node = NULL;\n    table = (GcaxProgramBank *)"))],
    "top_nopragma": [(TOP, v("    node = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))],
    "j_inc": DA + [(JINC, v("                next = NULL;\n                j++;\n"))],
    "j_inc_after": DA + [(JINC, v("                j++;\n                next = NULL;\n"))],
    "i_inc": DA + [(IINC, v("            next = NULL;\n            i++;\n"))],
    "if_end": DA + [(IFEND, v("                                    first, data);\n                    }\n"
                              "                    next = NULL;\n                }\n"))],
    "chain": DA + [(TOP, v("    node = next = NULL;\n    table = (GcaxProgramBank *)"))],
    "end": [(PEND, v("            i++;\n        }\n    }\n    next = NULL;\n}\n#pragma opt_propagation reset\n"
                     "#pragma opt_dead_assignments reset\n")),
            (PRAG, v("#pragma opt_propagation off\n#pragma opt_dead_assignments off\nvoid fn_8043C89C("))],
}

# list-step spellings with the NextNode inline present (wave 56 tried eight without it)
BODY = v("                    next = NextNode(list, node);\n"
         "                    node = next;\n"
         "                    if (next != NULL && next->m_item != NULL) {\n"
         "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n"
         "                                    first, data);\n"
         "                    }\n")
assert SRC.count(BODY) == 1


def step(s):
    return [(BODY, v(s))]


CALL = ("fn_8043CA7C(bank, (GcaxVoice *)%s->m_item, &layers[i], table, region, key,\n"
        "                                    first, data);\n")
REPL.update({
    "s_node": step("                    node = NextNode(list, node);\n"
                   "                    if (node != NULL && node->m_item != NULL) {\n"
                   "                        " + CALL % "node" + "                    }\n"),
    "s_assign_in_if": step("                    if ((node = NextNode(list, node)) != NULL && node->m_item != NULL) {\n"
                           "                        " + CALL % "node" + "                    }\n"),
    "s_next_in_if": step("                    if ((next = NextNode(list, node)) != NULL) {\n"
                         "                        node = next;\n"
                         "                        if (next->m_item != NULL) {\n"
                         "                        " + CALL % "next" + "                        }\n"
                         "                    }\n"),
    "s_chain_nn": step("                    node = next = NextNode(list, node);\n"
                       "                    if (next != NULL && next->m_item != NULL) {\n"
                       "                        " + CALL % "next" + "                    }\n"),
    "s_chain_nn_node": step("                    next = node = NextNode(list, node);\n"
                            "                    if (next != NULL && next->m_item != NULL) {\n"
                            "                        " + CALL % "next" + "                    }\n"),
    "s_nested": step("                    next = NextNode(list, node);\n"
                     "                    node = next;\n"
                     "                    if (next != NULL) {\n"
                     "                        if (next->m_item != NULL) {\n"
                     "                        " + CALL % "next" + "                        }\n"
                     "                    }\n"),
    "s_test_node_read_next": step("                    next = NextNode(list, node);\n"
                                  "                    node = next;\n"
                                  "                    if (node != NULL && next->m_item != NULL) {\n"
                                  "                        " + CALL % "next" + "                    }\n"),
    "s_test_next_read_node": step("                    next = NextNode(list, node);\n"
                                  "                    node = next;\n"
                                  "                    if (next != NULL && node->m_item != NULL) {\n"
                                  "                        " + CALL % "node" + "                    }\n"),
})

# a dead def of node in its own dead window (after the list call, before node = next): node gets
# next's copy as a neighbour if the def stays on node's web
NX = v("                    next = NextNode(list, node);\n                    node = next;\n")
REPL.update({
    "node_dead_mid": DA + [(NX, v("                    next = NextNode(list, node);\n                    node = NULL;\n"
                                 "                    node = next;\n"))],
    "node_dead_mid_np": [(NX, v("                    next = NextNode(list, node);\n                    node = NULL;\n"
                               "                    node = next;\n"))],
})

# research-notes (wave 58 C5): opt_lifetimes off = one web per variable, so the dead def stays on
# next's node (v39, a coalesced copy next to the 16 others): it then neighbours node where it lands
LT = [(PRAG, v("#pragma opt_propagation off\n#pragma opt_lifetimes off\n#pragma opt_dead_assignments off\n"
               "void fn_8043C89C(")),
      (PEND, v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n"
               "#pragma opt_lifetimes reset\n#pragma opt_dead_assignments reset\n"))]
LTONLY = [(PRAG, v("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_8043C89C(")),
          (PEND, v("            i++;\n        }\n    }\n}\n#pragma opt_propagation reset\n"
                   "#pragma opt_lifetimes reset\n"))]
REPL.update({
    "lt_only": LTONLY,
    "lt_da": LT,
    "lt_top_after": LT + [(TOP, v("    node = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))],
    "lt_top_before": LT + [(TOP, v("    next = NULL;\n    node = NULL;\n    table = (GcaxProgramBank *)"))],
    "lt_j_inc": LT + [(JINC, v("                next = NULL;\n                j++;\n"))],
    "lt_j_inc_after": LT + [(JINC, v("                j++;\n                next = NULL;\n"))],
    "lt_i_inc": LT + [(IINC, v("            next = NULL;\n            i++;\n"))],
    "lt_if_end": LT + [(IFEND, v("                                    first, data);\n                    }\n"
                                 "                    next = NULL;\n                }\n"))],
    "lt_ltonly_top": LTONLY + [(TOP, v("    node = NULL;\n    next = NULL;\n    table = (GcaxProgramBank *)"))],
})

# node = next written on both paths of the test (tail-merged into one copy?)
CALLS = ("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n"
         "                                    first, data);\n")
def both(s):
    return [(BODY, v(s))]
REPL.update({
    "both_a": both("                    next = NextNode(list, node);\n"
                   "                    if (next != NULL && next->m_item != NULL) {\n"
                   "                        node = next;\n"
                   "                        " + CALLS +
                   "                    } else {\n"
                   "                        node = next;\n"
                   "                    }\n"),
    "both_b": both("                    next = NextNode(list, node);\n"
                   "                    if (next == NULL || next->m_item == NULL) {\n"
                   "                        node = next;\n"
                   "                    } else {\n"
                   "                        node = next;\n"
                   "                        " + CALLS +
                   "                    }\n"),
    "both_c": both("                    next = NextNode(list, node);\n"
                   "                    if (next != NULL) {\n"
                   "                        node = next;\n"
                   "                        if (next->m_item != NULL) {\n"
                   "                            " + CALLS +
                   "                        }\n"
                   "                    } else {\n"
                   "                        node = next;\n"
                   "                    }\n"),
    "both_d": both("                    next = NextNode(list, node);\n"
                   "                    if (next != NULL) {\n"
                   "                        node = next;\n"
                   "                        if (next->m_item != NULL) {\n"
                   "                            " + CALLS +
                   "                        }\n"
                   "                    } else {\n"
                   "                        node = NULL;\n"
                   "                    }\n"),
})
# calibration: a dead def of `programs` (short-lived at the top) inside the region loop
REPL["lt_programs_j"] = LT + [(JINC, v("                programs = NULL;\n                j++;\n"))]
REPL["lt_programs_if"] = LT + [(IFEND, v("                                    first, data);\n                    }\n"
                                         "                    programs = NULL;\n                }\n"))]
