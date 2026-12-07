"""Wave 56 (agent G3): fn_8043C89C: spellings of the list step (which copies of the call result
exist, and whether node is live across the call)."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
OLD = ("                    next = fn_8043B3DC(list, node);" + NL + "                    node = next;" + NL +
       "                    if (next != NULL && next->m_item != NULL) {" + NL)
assert OLD in SRC
REPL = {"base": []}
def v(s): return s.replace("\n", NL)
REPL["chain1"] = [(OLD, v("                    next = node = fn_8043B3DC(list, node);\n                    if (next != NULL && next->m_item != NULL) {\n"))]
REPL["chain2"] = [(OLD, v("                    node = next = fn_8043B3DC(list, node);\n                    if (next != NULL && next->m_item != NULL) {\n"))]
REPL["nodefirst"] = [(OLD, v("                    node = fn_8043B3DC(list, node);\n                    next = node;\n                    if (next != NULL && next->m_item != NULL) {\n"))]
REPL["inif"] = [(OLD, v("                    if ((next = fn_8043B3DC(list, node)) != NULL && (node = next)->m_item != NULL) {\n"))]
REPL["inif2"] = [(OLD, v("                    node = next = fn_8043B3DC(list, node);\n                    if (next != NULL) if (next->m_item != NULL) {\n"))]
REPL["late"] = [(OLD, v("                    next = fn_8043B3DC(list, node);\n                    if (next != NULL && next->m_item != NULL) {\n                        node = next;\n"))]
REPL["inif3"] = [(OLD, v("                    if ((node = next = fn_8043B3DC(list, node)) != NULL && next->m_item != NULL) {\n"))]
REPL["inif4"] = [(OLD, v("                    if ((next = node = fn_8043B3DC(list, node)) != NULL && next->m_item != NULL) {\n"))]
