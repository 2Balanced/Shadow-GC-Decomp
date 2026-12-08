"""Wave 59 (agent G3): fn_8043C89C: inline parameters whose type differs from the argument's are
a node of their own (wave 44, fn_800C5938); a void wrapper for the voice start with one such
parameter would be a copy made after node's definition (a neighbour of all 17 but its source) on
wave 57's two-copy chain (direct call), which colsim says gives retail's colours."""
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
P = [["int ", "bank"], ["GcaxVoice *", "voice"], ["GcaxLayer *", "layer"], ["GcaxProgramBank *", "table"],
     ["GcaxRegion *", "region"], ["int ", "key"], ["u8 *", "first"], ["int ", "data"]]
ALT = {"bank": ["u32 ", "s32 ", "long "], "key": ["u32 ", "s32 ", "long "], "data": ["u32 ", "s32 ", "long "],
       "voice": ["void *"], "layer": ["void *"], "table": ["void *"], "region": ["void *"], "first": ["void *", "s8 *"]}


def wrap(alt=None):
    ps = [list(p) for p in P]
    if alt:
        for p in ps:
            if p[1] == alt[0]:
                p[0] = alt[1]
    sig = ", ".join(t + n for t, n in ps)
    args = []
    for t, n in ps:
        cast = {"voice": "(GcaxVoice *)", "layer": "(GcaxLayer *)", "table": "(GcaxProgramBank *)",
                "region": "(GcaxRegion *)", "first": "(u8 *)"}.get(n, "") if t == "void *" or t == "s8 *" else ""
        args.append(cast + n)
    inl = ("static inline void StartVoice(%s) {\n    fn_8043CA7C(%s);\n}\n" % (sig, ", ".join(args)))
    call = ("                        StartVoice(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key, first, data);\n")
    return [(INL, INL + v(inl)), (CALL, v(call))]


REPL = {"kept": [], "direct": DIRECT, "d_wrap": DIRECT + wrap(), "n_wrap": wrap()}
for n, alts in ALT.items():
    for t in alts:
        tag = t.strip().replace(" *", "p").replace("*", "p")
        REPL["d_%s_%s" % (n, tag)] = DIRECT + wrap((n, t))
        REPL["n_%s_%s" % (n, tag)] = wrap((n, t))

# pointer arguments bound to integer parameters (u32 / int), cast back at the call
CASTB = {"voice": "(GcaxVoice *)", "layer": "(GcaxLayer *)", "table": "(GcaxProgramBank *)",
         "region": "(GcaxRegion *)", "first": "(u8 *)"}


def wrapi(name, t):
    ps = [list(p) for p in P]
    for p in ps:
        if p[1] == name:
            p[0] = t
    sig = ", ".join(tt + n for tt, n in ps)
    args = [(CASTB[n] if n == name else "") + n for tt, n in ps]
    inl = ("static inline void StartVoice(%s) {\n    fn_8043CA7C(%s);\n}\n" % (sig, ", ".join(args)))
    a = {"voice": "(%s)next->m_item" % t.strip(), "layer": "(%s)&layers[i]" % t.strip()}.get(name, "(%s)%s" % (t.strip(), name))
    argl = ["bank", "(GcaxVoice *)next->m_item", "&layers[i]", "table", "region", "key", "first", "data"]
    idx = [n for tt, n in P].index(name)
    argl[idx] = a
    call = "                        StartVoice(%s);\n" % ", ".join(argl)
    return [(INL, INL + v(inl)), (CALL, v(call))]


for n in ("voice", "layer", "table", "region", "first"):
    for t in ("u32 ", "int "):
        REPL["d_%s_i%s" % (n, t.strip())] = DIRECT + wrapi(n, t)
        REPL["n_%s_i%s" % (n, t.strip())] = wrapi(n, t)

# the key range test through an inline with integer parameters (the region's bytes are loop-variant,
# so a conversion copy of one would be made inside the region loop, where node is live)
COND = v("                if (region->m_keyLow <= key && key <= region->m_keyHigh) {\n")
assert SRC.count(COND) == 1
for tl in ("int ", "u32 ", "long ", "s32 ", "u8 "):
    for tk in ("int ", "long ", "u32 "):
        for order in ("lhk", "klh"):
            sig = {"lhk": "%slow, %shigh, %skey" % (tl, tl, tk), "klh": "%skey, %slow, %shigh" % (tk, tl, tl)}[order]
            args = {"lhk": "region->m_keyLow, region->m_keyHigh, key", "klh": "key, region->m_keyLow, region->m_keyHigh"}[order]
            inl = "static inline int InRange(%s) {\n    return low <= key && key <= high;\n}\n" % sig
            nm = "%s_%s_%s" % (tl.strip(), tk.strip(), order)
            REPL["d_rng_" + nm] = DIRECT + [(INL, INL + v(inl)), (COND, v("                if (InRange(%s)) {\n" % args))]
            REPL["n_rng_" + nm] = [(INL, INL + v(inl)), (COND, v("                if (InRange(%s)) {\n" % args))]
