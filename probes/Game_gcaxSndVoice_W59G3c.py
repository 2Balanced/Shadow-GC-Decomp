"""Wave 59 (agent G3): fn_8043C89C on wave 57's two-copy chain (direct fn_8043B3DC call, no
NextNode): the voice start through an inline wrapper whose written parameter keeps its argument
in a variable (wave 44 w4 lever), i.e. one copy made after node's definition, live with all 17."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"


def v(s):
    return s.replace("\n", NL)


STEP = v("                    next = NextNode(list, node);\n")
CALL = v("                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n"
         "                                    first, data);\n")
INL = v("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
        "    return fn_8043B3DC(list, node);\n}\n")
for s in (STEP, CALL, INL):
    assert SRC.count(s) == 1, s
DIRECT = [(STEP, v("                    next = fn_8043B3DC(list, node);\n"))]
PARAMS = [("int ", "bank"), ("GcaxListNode *", "node"), ("GcaxLayer *", "layer"), ("GcaxProgramBank *", "table"),
          ("GcaxRegion *", "region"), ("int ", "key"), ("u8 *", "first"), ("int ", "data")]
VPARAMS = [("int ", "bank"), ("GcaxVoice *", "voice"), ("GcaxLayer *", "layer"), ("GcaxProgramBank *", "table"),
           ("GcaxRegion *", "region"), ("int ", "key"), ("u8 *", "first"), ("int ", "data")]


def wrap(params, body_first, item_expr, arg2, write=None):
    sig = ", ".join("%s%s" % (t, n) for t, n in params)
    w = ""
    if write:
        t = dict((n, t) for t, n in params)[write]
        w = "    %s = (%s)%s;\n" % (write, t.strip(), write)
    inl = ("static inline void StartVoice(%s) {\n%s    fn_8043CA7C(bank, %s, layer, table, region, key, first, data);\n}\n"
           % (sig, w, item_expr))
    call = ("                        StartVoice(bank, %s, &layers[i], table, region, key, first, data);\n" % arg2)
    return [(INL, INL + v(inl)), (CALL, v(call))]


REPL = {"kept": [], "direct": DIRECT}
for base, pre in (("d", DIRECT), ("n", [])):
    REPL[base + "_wn"] = pre + wrap(PARAMS, "", "(GcaxVoice *)node->m_item", "next")
    REPL[base + "_wv"] = pre + wrap(VPARAMS, "", "voice", "(GcaxVoice *)next->m_item")
    for t, n in PARAMS:
        REPL[base + "_wn_w" + n] = pre + wrap(PARAMS, "", "(GcaxVoice *)node->m_item", "next", n)
    for t, n in VPARAMS:
        if n == "voice":
            REPL[base + "_wv_w" + n] = pre + wrap(VPARAMS, "", "voice", "(GcaxVoice *)next->m_item", n)
