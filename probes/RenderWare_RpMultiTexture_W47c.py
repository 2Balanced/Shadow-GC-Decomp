"""Wave 47 (r3): fn_804A9914: the all-dictionaries search as an inline helper writing the caller's
effect through a pointer (no result node of its own), crossed with a separate variable for the
effect read from the stream."""
import os, itertools
SCORE = ["fn_804A9914"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpMultiTexture.c"), encoding="utf-8").read()
SIG = "MTEffect *fn_804A9914(const char *name) {\n"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
ANCH = "/* Finds an effect by name in the current dictionary"
ELSE = """    } else {
        MTLink *cur = ((MTLink *)globals)->next;
        while (cur != (MTLink *)globals) {
            effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
            if (effect != NULL) break;
            cur = cur->next;
        }
    }
"""
H = {
 "p": """static inline void MTEffectFindInAll(MTLink *head, const char *name, MTEffect **effect) {
    MTLink *cur = head->next;
    while (cur != head) {
        *effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
        if (*effect != NULL) break;
        cur = cur->next;
    }
}

""",
 "q": """static inline void MTEffectFindInAll(MTLink *head, const char *name, MTEffect **effect) {
    MTLink *cur;
    for (cur = head->next; cur != head; cur = cur->next) {
        *effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
        if (*effect != NULL) break;
    }
}

""",
 "r": """static inline void MTEffectFindInAll(MTLink *head, const char *name, MTEffect **effect) {
    MTLink *cur = head->next;
    while (cur != head) {
        MTEffectDict *dict = MTDICTFROMLINK(cur);
        *effect = MTEffectDictFindNamed(dict, name);
        if (*effect != NULL) break;
        cur = cur->next;
    }
}

""",
}
TAILK = "    if (!fn_8047CF50(stream, 1, NULL, NULL)"
REPL = {}
for k, h in H.items():
    f = FN.replace(ELSE, "    } else {\n        MTEffectFindInAll((MTLink *)globals, name, &effect);\n    }\n")
    REPL[k] = [(ANCH, h + ANCH), (FN, f)]
    t = f.index(TAILK)
    f2 = f[:t] + f[t:].replace("effect", "loaded")
    for pos, anchor in enumerate(["    u32 length;\n", "    MTEffect *effect = NULL;\n", "    RwStream *stream;\n", "    MTEffectType *entry;\n"]):
        REPL["%s_l%d" % (k, pos)] = [(ANCH, h + ANCH), (FN, f2.replace(anchor, "    MTEffect *loaded;\n" + anchor, 1))]
    REPL["%s_l9" % k] = [(ANCH, h + ANCH), (FN, f2.replace("    MTEffectType *entry;\n", "    MTEffectType *entry;\n    MTEffect *loaded;\n", 1))]
