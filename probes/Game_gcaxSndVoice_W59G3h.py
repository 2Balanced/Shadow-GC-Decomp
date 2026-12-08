"""Wave 59 (agent G3): fn_8043C89C as kept (SameNode) against wave 58's list step (NextNode), for
the @N count."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


STEP = v("                    next = fn_8043B3DC(list, node);\n                    node = SameNode(next);\n")
INL = v("static inline GcaxListNode *SameNode(GcaxListNode *n) {\n    return n;\n}\n")
for s in (STEP, INL):
    assert SRC.count(s) == 1, s
REPL = {
    "w59_kept": [],
    "w58_nextnode": [(STEP, v("                    next = NextNode(list, node);\n                    node = next;\n")),
                     (INL, v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
                             "    return fn_8043B3DC(list, node);\n}\n"))],
}
