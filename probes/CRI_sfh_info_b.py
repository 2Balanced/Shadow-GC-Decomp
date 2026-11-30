"""SfhFind shapes (sfh_info.c, wave 46 c7)."""
OLD = """static inline SfhEnt *SfhFind(SfhInfo *sh, u8 id) {
    SfhData *data = sh->data;
    SfhEnt *e;
    s32 i;

    if (!SfhReady(sh)) {
        return NULL;
    }
    e = NULL;
    for (i = 0; i < 26; i++) {
        SfhEnt *p = &data->ent[i];
        if (p->id == id) {
            e = p;
            break;
        }
    }
    return e;
}"""
def F(ty, ord1):
    return """static inline SfhEnt *SfhFind0(SfhData *data, %s id) {
%s

    e = NULL;
    for (i = 0; i < 26; i++) {
        SfhEnt *p = &data->ent[i];
        if (p->id == id) {
            e = p;
            break;
        }
    }
    return e;
}

static inline SfhEnt *SfhFind(SfhInfo *sh, u8 id) {
    SfhData *data = sh->data;

    if (!SfhReady(sh)) {
        return NULL;
    }
    return SfhFind0(data, id);
}""" % (ty, ord1)
A = "    SfhEnt *e;\n    s32 i;"
B = "    s32 i;\n    SfhEnt *e;"
ALTS = {"f": (OLD, [F("u8", A), F("u8", B), F("u32", A), F("u32", B), F("s32", A)])}
