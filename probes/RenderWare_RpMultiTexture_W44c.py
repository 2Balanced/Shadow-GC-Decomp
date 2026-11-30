"""Wave 44 (w5): fn_804A9914 round 3: the search's parameter order and locals, the outer locals'
order (with initializers), the outer effect declared in a block of its own."""
import os, itertools
SCORE = ["fn_804A9914"]
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpMultiTexture_W44.py")).read().split("BODY = {}")[0])
def find(swap, loc):
    sig = "const char *name, MTEffectDict *dict" if swap else "MTEffectDict *dict, const char *name"
    L = {"ec": "    MTEffect *effect;\n    MTLink *cur = dict->effects.next;\n",
         "ce": "    MTLink *cur = dict->effects.next;\n    MTEffect *effect;\n",
         "c": "    MTLink *cur = dict->effects.next;\n",
         "ecr": "    MTEffect *effect;\n    MTLink *cur = dict->effects.next;\n    MTEffect *result = NULL;\n",
         "rec": "    MTEffect *result = NULL;\n    MTEffect *effect;\n    MTLink *cur = dict->effects.next;\n"}[loc]
    if loc == "c":
        lp = "        MTEffect *effect = MTEFFECTFROMLINK(cur);\n        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;\n"
        end = "    return NULL;\n"
    elif "r" in loc:
        lp = "        effect = MTEFFECTFROMLINK(cur);\n        if (RwEngineInstance->strcmp(effect->name, name) == 0) {\n            result = effect;\n            break;\n        }\n"
        end = "    return result;\n"
    else:
        lp = "        effect = MTEFFECTFROMLINK(cur);\n        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;\n"
        end = "    return NULL;\n"
    return "static inline MTEffect *MTEffectDictFindNamed(" + sig + ") {\n" + L + "    while (cur != &dict->effects) {\n" + lp + "        cur = cur->next;\n    }\n" + end + "}\n"
DG = "    u8 *globals = MTGLOBALSBASE();\n"
DC = "    MTEffectDict *current = *(MTEffectDict **)(globals + 8);\n"
DE = "    MTEffect *effect = NULL;\n"
def body(order, swap, blk):
    h = HEAD
    if swap:
        h = h.replace("MTEffectDictFindNamed(current, name)", "MTEffectDictFindNamed(name, current)").replace("MTEffectDictFindNamed(MTDICTFROMLINK(cur), name)", "MTEffectDictFindNamed(name, MTDICTFROMLINK(cur))")
    decl = {"gce": DG + DC + DE, "egc": DE + DG + DC, "gec": DG + DE + DC}[order]
    t = TAIL.replace("EFF", "effect")
    if blk:
        return DOC + """MTEffect *fn_804A9914(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
    RwStream *stream;
    MTEffectType *entry;
    MTEffect *read;
    {
""" + decl + h + """        if (effect != NULL) {
            fn_804A9BE8(effect);
            return effect;
        }
    }
""" + PATH + TAIL.replace("EFF", "read") + "}\n\n"
    return DOC + """MTEffect *fn_804A9914(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
""" + decl + "    RwStream *stream;\n    MTEffectType *entry;\n\n" + h + """    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
""" + PATH + t + "}\n\n"
REPL = {}
for swap in (0, 1):
    for loc in ("ec", "ce", "c", "ecr", "rec"):
        for order in ("gce", "egc", "gec"):
            for blk in (0, 1):
                if (swap, loc, order, blk) == (0, "ec", "gce", 0):
                    continue
                REPL["s%d_%s_%s_%d" % (swap, loc, order, blk)] = [(OLD, "/* The effect of a dictionary with a name, or NULL. */\n" + find(swap, loc) + body(order, swap, blk))]
