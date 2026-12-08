"""Wave 59 (agent G3): fn_8043C89C: item getters as inlines (a kept inline result is a copy live
across what is live at it; after node's definition that is a neighbour of all 17), on wave 57's
two-copy chain (d_) and on the kept NextNode shape (n_)."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


STEP = v("                    next = NextNode(list, node);\n")
TEST = v("                    if (next != NULL && next->m_item != NULL) {\n")
CALL = v("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i]")
INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
DECL = v("    GcaxRegion *region;\n    GcaxProgramBank *table;\n    GcaxListNode *node;\n    GcaxLayer *layers;\n"
         "    GcaxRegion *regions;\n    u8 *first;\n")
for s in (STEP, TEST, CALL, INL, DECL):
    assert SRC.count(s) == 1, s
DIRECT = [(STEP, v("                    next = fn_8043B3DC(list, node);\n"))]
ORD1 = [(DECL, v("    GcaxListNode *node;\n    GcaxLayer *layers;\n    GcaxRegion *regions;\n    GcaxRegion *region;\n"
                 "    GcaxProgramBank *table;\n    u8 *first;\n"))]
G_ITEM = "static inline void *ItemOf(GcaxListNode *n) {\n    return n->m_item;\n}\n"
G_VOICE = "static inline GcaxVoice *VoiceOf(GcaxListNode *n) {\n    return (GcaxVoice *)n->m_item;\n}\n"
SH = {
    "item_both": [(INL, INL + v(G_ITEM)), (TEST, v("                    if (next != NULL && ItemOf(next) != NULL) {\n")),
                  (CALL, v("fn_8043CA7C(bank, (GcaxVoice *)ItemOf(next), &layers[i]"))],
    "item_call": [(INL, INL + v(G_ITEM)), (CALL, v("fn_8043CA7C(bank, (GcaxVoice *)ItemOf(next), &layers[i]"))],
    "item_test": [(INL, INL + v(G_ITEM)), (TEST, v("                    if (next != NULL && ItemOf(next) != NULL) {\n"))],
    "voice_both": [(INL, INL + v(G_VOICE)), (TEST, v("                    if (next != NULL && VoiceOf(next) != NULL) {\n")),
                   (CALL, v("fn_8043CA7C(bank, VoiceOf(next), &layers[i]"))],
    "voice_call": [(INL, INL + v(G_VOICE)), (CALL, v("fn_8043CA7C(bank, VoiceOf(next), &layers[i]"))],
}
REPL = {}
for bn, b in (("d", DIRECT), ("n", [])):
    for on, o in (("o0", []), ("o1", ORD1)):
        for sn, s in SH.items():
            REPL["%s_%s_%s" % (bn, on, sn)] = b + o + s
