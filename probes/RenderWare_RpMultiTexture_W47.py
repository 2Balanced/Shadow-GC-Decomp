"""Wave 47 (r3): fn_804A9914: the all-dictionaries search as an inline function of its own (its cursor
coloured between the two expansions' locals), and the else-branch cursor declared at the top."""
SCORE = ["fn_804A9914"]
ELSE = """    } else {
        MTLink *cur = ((MTLink *)globals)->next;
        while (cur != (MTLink *)globals) {
            effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
            if (effect != NULL) break;
            cur = cur->next;
        }
    }
"""
ANCH = "/* Finds an effect by name in the current dictionary"
ALL = {
 "a": """static inline MTEffect *MTEffectFindInAll(MTLink *head, const char *name) {
    MTEffect *effect = NULL;
    MTLink *cur = head->next;
    while (cur != head) {
        effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
        if (effect != NULL) break;
        cur = cur->next;
    }
    return effect;
}

""",
 "b": """static inline MTEffect *MTEffectFindInAll(MTLink *head, const char *name) {
    MTEffect *effect;
    MTLink *cur = head->next;
    while (cur != head) {
        effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
        if (effect != NULL) return effect;
        cur = cur->next;
    }
    return NULL;
}

""",
 "c": """static inline MTEffect *MTEffectFindInAll(MTLink *head, const char *name) {
    MTLink *cur;
    MTEffect *effect = NULL;
    for (cur = head->next; cur != head; cur = cur->next) {
        effect = MTEffectDictFindNamed(MTDICTFROMLINK(cur), name);
        if (effect != NULL) break;
    }
    return effect;
}

""",
}
REPL = {}
for k, h in ALL.items():
    REPL[k] = [(ANCH, h + ANCH), (ELSE, "    } else {\n        effect = MTEffectFindInAll((MTLink *)globals, name);\n    }\n")]
    REPL[k + "_noinit"] = REPL[k] + [("    MTEffect *effect = NULL;\n    RwStream *stream;", "    MTEffect *effect;\n    RwStream *stream;")]
REPL["topcur"] = [(ELSE, ELSE.replace("        MTLink *cur = ((MTLink *)globals)->next;\n", "        cur = ((MTLink *)globals)->next;\n")),
                  ("    MTEffect *effect = NULL;\n    RwStream *stream;", "    MTLink *cur;\n    MTEffect *effect = NULL;\n    RwStream *stream;")]
REPL["topcur2"] = [(ELSE, ELSE.replace("        MTLink *cur = ((MTLink *)globals)->next;\n", "        cur = ((MTLink *)globals)->next;\n")),
                  ("    u32 length;\n", "    MTLink *cur;\n    u32 length;\n")]
