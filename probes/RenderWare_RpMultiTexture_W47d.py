"""Wave 47 (r3): fn_804A9914: the whole search as an inline helper writing the caller's effect through a
pointer, crossed with the helper's declaration orders and a separate variable for the read effect."""
import os, itertools
SCORE = ["fn_804A9914"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpMultiTexture.c"), encoding="utf-8").read()
SIG = "MTEffect *fn_804A9914(const char *name) {\n"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
ANCH = "/* Finds an effect by name in the current dictionary"
SRCH = """    if (current != NULL) {
        effect = MTEffectDictFindNamed(current, name);
    } else {
        MTLink *cur = ((MTLink *)globals)->next;
        while (cur != (MTLink *)globals) {
            effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
            if (effect != NULL) break;
            cur = cur->next;
        }
    }
"""
assert SRCH in FN
D1 = "    u8 *globals = MTGLOBALSBASE();\n"
D2 = "    MTEffectDict *current = *(MTEffectDict **)(globals + 8);\n"
BODYS = {
 "in": SRCH.replace("effect =", "*effect =").replace("effect != NULL", "*effect != NULL"),
 "in2": SRCH.replace("effect =", "*effect =").replace("effect != NULL", "*effect != NULL").replace("        MTLink *cur = ((MTLink *)globals)->next;\n", "        cur = ((MTLink *)globals)->next;\n"),
}
REPL = {}
TAILK = "    if (!fn_8047CF50(stream, 1, NULL, NULL)"
for bk, body in BODYS.items():
  for order in ("gc", "cg", "gcx", "xgc"):
    if bk == "in2":
        decl = {"gc": D1 + "    MTEffectDict *current;\n    MTLink *cur;\n", "cg": D1 + "    MTLink *cur;\n    MTEffectDict *current;\n",
                "gcx": "    MTLink *cur;\n" + D1 + "    MTEffectDict *current;\n", "xgc": D1 + "    MTEffectDict *current;\n    MTLink *cur;\n"}[order]
        pre = "    current = *(MTEffectDict **)(globals + 8);\n"
    else:
        if order in ("gcx", "xgc"): continue
        decl = D1 + D2 if order == "gc" else D1 + "    MTEffectDict *current;\n"
        pre = "" if order == "gc" else "    current = *(MTEffectDict **)(globals + 8);\n"
    for sig in ("a", "b"):
        if sig == "a":
            h = "static inline void MTEffectFindNamed(const char *name, MTEffect **effect) {\n" + decl + "\n" + pre + body + "}\n\n"
            call = "MTEffectFindNamed(name, &effect);\n"
        else:
            h = "static inline void MTEffectFindNamed(MTEffect **effect, const char *name) {\n" + decl + "\n" + pre + body + "}\n\n"
            call = "MTEffectFindNamed(&effect, name);\n"
        f = FN.replace(D1 + D2, "").replace(SRCH, "    " + call)
        for init in ("i", "n"):
            g = f if init == "i" else f.replace("    MTEffect *effect = NULL;\n", "    MTEffect *effect;\n").replace("    " + call, "    effect = NULL;\n    " + call)
            REPL["%s_%s_%s_%s" % (bk, order, sig, init)] = [(ANCH, h + ANCH), (FN, g)]
            t = g.index(TAILK)
            g2 = g[:t] + g[t:].replace("effect", "loaded")
            for pos, anchor in enumerate(["    u32 length;\n", "    MTEffect *effect", "    RwStream *stream;\n", "    MTEffectType *entry;\n"]):
                REPL["%s_%s_%s_%s_l%d" % (bk, order, sig, init, pos)] = [(ANCH, h + ANCH), (FN, g2.replace(anchor, "    MTEffect *loaded;\n" + anchor, 1))]
