"""Wave 44 (w5): fn_804A9914: where the search's result is copied into the effect.
Retail keeps name r31, the effect r30 (with the two effect cursors), the first search's result r29,
the second's r28, and the effect read from the stream in r31 (a variable of its own)."""
import os
SCORE = ["fn_804A9914"]
_p = os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpMultiTexture.c")
_src = open(_p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("/* The effect of a dictionary with a name, or NULL. */")
_b = _src.index("/* Names an effect. */")
OLD = _src[_a:_b]

FIND = {
"f0": """static inline MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {
    MTEffect *effect;
    MTLink *cur = dict->effects.next;
    while (cur != &dict->effects) {
        effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;
        cur = cur->next;
    }
    return NULL;
}
""",
"f1": """static inline MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {
    MTLink *cur;
    for (cur = dict->effects.next; cur != &dict->effects; cur = cur->next) {
        MTEffect *effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;
    }
    return NULL;
}
""",
"f2": """static inline MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {
    MTEffect *effect;
    MTLink *cur = dict->effects.next;
    MTLink *end = &dict->effects;
    while (cur != end) {
        effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) return effect;
        cur = cur->next;
    }
    return NULL;
}
""",
"f3": """static inline MTEffect *MTEffectDictFindNamed(MTEffectDict *dict, const char *name) {
    MTEffect *effect;
    MTLink *cur = dict->effects.next;
    while (cur != &dict->effects) {
        effect = MTEFFECTFROMLINK(cur);
        if (RwEngineInstance->strcmp(effect->name, name) == 0) goto found;
        cur = cur->next;
    }
    effect = NULL;
found:
    return effect;
}
""",
}
TAIL = """    if (stream == NULL) return NULL;
    if (!fn_8047CF50(stream, 0x20, NULL, NULL)) {
        fn_8048124C(stream, NULL);
        return NULL;
    }
    if (!fn_8047CF50(stream, 1, NULL, NULL) || !fn_80480D4C(stream, &type, sizeof(type))) {
        EFF = NULL;
    } else {
        fn_8047D254(&type, sizeof(type));
        entry = &MTEffectTypes[type];
        if (entry->read == NULL) {
            EFF = NULL;
        } else if (!fn_80483060(&header, stream)) {
            EFF = NULL;
        } else if (!fn_8047CF50(stream, 3, &length, &version)) {
            EFF = NULL;
        } else {
            EFF = entry->read(stream, type, version, length);
            if (EFF == NULL) {
                EFF = NULL;
            } else {
                fn_804A9BA4(EFF, (const char *)&header);
            }
        }
    }
    fn_8048124C(stream, NULL);
    return EFF;
"""
PATH = """    {
        char *path = *(char **)(MTGLOBALSBASE() + 0x14);
        RwEngineInstance->strcpy(path, *(char **)(MTGLOBALSBASE() + 0x10));
        RwEngineInstance->strncat(path, name, 31);
        stream = fn_80481368(2, 1, path);
    }
"""
HEAD = """    if (current != NULL) {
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
DOC = """
/* Finds an effect by name in the current dictionary (or in every one when there is none),
 * otherwise reads it from the file of that name in the effect path. */
"""
BODY = {}
# b0: as the source stands
BODY["b0"] = DOC + """MTEffect *fn_804A9914(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
    u8 *globals = MTGLOBALSBASE();
    MTEffectDict *current = *(MTEffectDict **)(globals + 8);
    MTEffect *effect = NULL;
    RwStream *stream;
    MTEffectType *entry;

""" + HEAD + """    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
""" + PATH + TAIL.replace("EFF", "effect") + "}\n\n"
# b1: the effect read from the stream is a variable of its own
for nm, decl in (("b1", "    MTEffect *effect = NULL;\n    RwStream *stream;\n    MTEffectType *entry;\n    MTEffect *read;\n"),
                 ("b1r", "    MTEffect *read;\n    MTEffect *effect = NULL;\n    RwStream *stream;\n    MTEffectType *entry;\n"),
                 ("b1s", "    MTEffect *effect = NULL;\n    RwStream *stream;\n    MTEffect *read;\n    MTEffectType *entry;\n")):
    BODY[nm] = BODY["b0"].replace("    MTEffect *effect = NULL;\n    RwStream *stream;\n    MTEffectType *entry;\n", decl).replace(TAIL.replace("EFF", "effect"), TAIL.replace("EFF", "read"))
# b2: the read as an inline function
RD = """static inline MTEffect *MTEffectReadNamed(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
    RwStream *stream;
    MTEffectType *entry;
    MTEffect *effect;
""" + PATH + TAIL.replace("EFF", "effect") + "}\n"
BODY["b2"] = RD + DOC + """MTEffect *fn_804A9914(const char *name) {
    u8 *globals = MTGLOBALSBASE();
    MTEffectDict *current = *(MTEffectDict **)(globals + 8);
    MTEffect *effect = NULL;

""" + HEAD + """    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
    return MTEffectReadNamed(name);
}

"""
# b3: the search as an inline function
SR = """static inline MTEffect *MTEffectFindNamed(const char *name) {
    u8 *globals = MTGLOBALSBASE();
    MTEffectDict *current = *(MTEffectDict **)(globals + 8);
    MTEffect *effect = NULL;

""" + HEAD + """    return effect;
}
"""
BODY["b3"] = SR + DOC + """MTEffect *fn_804A9914(const char *name) {
    u32 length;
    u32 version;
    u32 type;
    MTChunkHeader header;
    MTEffect *effect;
    RwStream *stream;
    MTEffectType *entry;

    effect = MTEffectFindNamed(name);
    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
""" + PATH + TAIL.replace("EFF", "effect") + "}\n\n"
BODY["b4"] = SR + RD + DOC + """MTEffect *fn_804A9914(const char *name) {
    MTEffect *effect = MTEffectFindNamed(name);
    if (effect != NULL) {
        fn_804A9BE8(effect);
        return effect;
    }
    return MTEffectReadNamed(name);
}

"""
# b5: the search returns from inside
SR2 = SR.replace("""    if (current != NULL) {
        effect = MTEffectDictFindNamed(current, name);
    } else {""", """    if (current != NULL) {
        return MTEffectDictFindNamed(current, name);
    } else {""")
BODY["b5"] = BODY["b3"].replace(SR, SR2)
BODY["b6"] = BODY["b4"].replace(SR, SR2)
REPL = {}
for fk, fv in FIND.items():
    for bk, bv in BODY.items():
        if fk == "f0" and bk == "b0":
            continue
        REPL[fk + "_" + bk] = [(OLD, "/* The effect of a dictionary with a name, or NULL. */\n" + fv + bv)]
