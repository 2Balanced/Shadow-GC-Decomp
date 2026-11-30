"""Wave 45 (w2): fn_804A9914: the dictionary search as an ordinary function the automatic inliner
expands (static or extern, dead-stripped in retail, as RwCamera's depth range helper) instead of a
static inline one, with its result in a local, the end in a variable, and as RenderWare's API
(RpMTEffectDictFindNamedEffect, defined ahead of the search)."""
SCORE = ["fn_804A9914"]
H = "static inline MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {\n"
BODY0 = """    MTEffect *effect;
    MTLink *cur = dict->effects.next;
    while (cur != &dict->effects) {
        effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;
        cur = cur->next;
    }
    return NULL;
}
"""
B = {"b0": BODY0,
     "b1": """    MTLink *cur = dict->effects.next;
    MTLink *end = &dict->effects;
    while (cur != end) {
        MTEffect *effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;
        cur = cur->next;
    }
    return NULL;
}
""",
     "b2": """    MTLink *cur;
    for (cur = dict->effects.next; cur != &dict->effects; cur = cur->next) {
        MTEffect *effect = MTEFFECTFROMLINK(cur);
        if (!RwEngineInstance->strcmp(effect->name, name)) {
            return effect;
        }
    }
    return NULL;
}
""",
     "b3": """    MTEffect *result = NULL;
    MTLink *cur = dict->effects.next;
    while (cur != &dict->effects) {
        MTEffect *effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) {
            result = effect;
            break;
        }
        cur = cur->next;
    }
    return result;
}
"""}
HEADS = {"st": "static MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {\n",
         "ext": "MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {\n",
         "stc": "static MTEffect *MTEffectDictFindNamed(const MTEffectDict *dict, const char *name) {\n",
         "inl": H}
REPL = {"base": []}
for hk, hv in HEADS.items():
    for bk, bv in B.items():
        REPL["%s_%s" % (hk, bk)] = [(H + BODY0, hv + bv)]
