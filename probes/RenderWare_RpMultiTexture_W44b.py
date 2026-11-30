"""Wave 44 (w5): fn_804A9914 round 2: the dictionary cursor (and the dictionary) as locals of the
function, every declaration order; the effect read from the stream in the same or its own variable."""
import os, itertools
SCORE = ["fn_804A9914"]
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpMultiTexture_W44.py")).read().split("BODY = {}")[0])
D = {"g": "    u8 *globals;\n", "c": "    MTEffectDict *current;\n", "l": "    MTLink *cur;\n", "e": "    MTEffect *effect;\n",
     "d": "    MTEffectDict *dict;\n", "r": "    MTEffect *read;\n", "s": "    RwStream *stream;\n", "t": "    MTEffectType *entry;\n"}
def body(order, own, usedict):
    head = """    globals = MTGLOBALSBASE();
    current = *(MTEffectDict **)(globals + 8);
    effect = NULL;
    if (current != NULL) {
        effect = MTEffectDictFindNamed(current, name);
    } else {
        cur = ((MTLink *)globals)->next;
        while (cur != (MTLink *)globals) {
""" + ("""            dict = MTDICTFROMLINK(cur);
            effect = MTEffectDictFindNamed(dict, name);
""" if usedict else """            effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
""") + """            if (effect != NULL) break;
            cur = cur->next;
        }
    }
"""
    return DOC + """MTEffect *fn_804A9914(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
""" + "".join(D[x] for x in order) + "\n" + head + """    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
""" + PATH + TAIL.replace("EFF", "read" if own else "effect") + "}\n\n"
REPL = {}
for p in itertools.permutations("gcle"):
    REPL["p_" + "".join(p)] = [(OLD, "/* The effect of a dictionary with a name, or NULL. */\n" + FIND["f0"] + body(list(p) + ["s", "t"], False, False))]
    REPL["pr_" + "".join(p)] = [(OLD, "/* The effect of a dictionary with a name, or NULL. */\n" + FIND["f0"] + body(list(p) + ["s", "t", "r"], True, False))]
for p in itertools.permutations("gcled"):
    REPL["q_" + "".join(p)] = [(OLD, "/* The effect of a dictionary with a name, or NULL. */\n" + FIND["f0"] + body(list(p) + ["s", "t"], False, True))]
