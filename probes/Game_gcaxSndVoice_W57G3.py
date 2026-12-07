"""Wave 57 (agent G3): fn_8043C89C: copy propagation on with and without the `next` local (a
copy-propagated test reads the call result in r3 the way retail does)."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
def v(s): return s.replace("\n", NL)
PRAG = v("#pragma opt_propagation off\nvoid fn_8043C89C(")
PRAGR = v("    }\n}\n#pragma opt_propagation reset\n\n/* Wave 51 (agent M8")
assert PRAG in SRC and PRAGR in SRC
NOPROP = [(PRAG, v("void fn_8043C89C(")), (PRAGR, v("    }\n}\n\n/* Wave 51 (agent M8"))]
STEP = v("                    next = fn_8043B3DC(list, node);\n                    node = next;\n"
         "                    if (next != NULL && next->m_item != NULL) {\n"
         "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,\n")
assert STEP in SRC
NONEXT = [(STEP, v("                    node = fn_8043B3DC(list, node);\n"
                   "                    if (node != NULL && node->m_item != NULL) {\n"
                   "                        fn_8043CA7C(bank, (GcaxVoice *)node->m_item, layer, table, region, key,\n"))]
REPL = {"base": [], "noprop": NOPROP, "nonext": NONEXT, "nonext_noprop": NONEXT + NOPROP}
# optimization levels for this function alone (wave 56 lever), with and without propagation off
for lv in ("1", "2", "3"):
    REPL["lv" + lv] = [(PRAG, v("#pragma optimization_level " + lv + "\nvoid fn_8043C89C(")),
                       (PRAGR, v("    }\n}\n#pragma optimization_level reset\n\n/* Wave 51 (agent M8"))]
    REPL["lv" + lv + "_np"] = [(PRAG, v("#pragma optimization_level " + lv + "\n#pragma opt_propagation off\nvoid fn_8043C89C(")),
                       (PRAGR, v("    }\n}\n#pragma opt_propagation reset\n#pragma optimization_level reset\n\n/* Wave 51 (agent M8"))]
    REPL["lv" + lv + "_nn"] = REPL["lv" + lv] + NONEXT
