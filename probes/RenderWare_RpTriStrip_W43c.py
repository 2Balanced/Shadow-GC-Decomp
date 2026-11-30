r'''RenderWare/RpTriStrip.c (wave 43): fn_8045E51C (the strip joiner): which saved registers the
first strip, the strips left and the joined strip take.'''
D0 = '''    TriStripList *joined;
    TriStripList *strip;
    TriStripList *rest;
    u32 i;
'''
D1 = '''    TriStripList *joined;
    TriStripList *rest;
    TriStripList *strip;
    u32 i;
'''
N0 = '''    rest = strip->next;
    RwFreeListFree(TRISTRIPFREELIST, strip);
'''
N1 = '''    {
        TriStripList *next = strip->next;
        RwFreeListFree(TRISTRIPFREELIST, strip);
        rest = next;
    }
'''
N2 = '''    strip = strip->next;
    RwFreeListFree(TRISTRIPFREELIST, joined);
'''
REPL = {
    "rest_first": [(D0, D1)],
    "next_tmp": [(N0, N1)],
    "both": [(D0, D1), (N0, N1)],
}
SCORE = ["fn_8045E51C"]
S0 = '''    for (strip = *strips; strip != NULL; strip = strip->next) {
        joined->size += strip->numIndices + 6;
    }
'''
S1 = '''    for (rest = *strips; rest != NULL; rest = rest->next) {
        joined->size += rest->numIndices + 6;
    }
'''
A0 = '''        for (i = 0; i < strip->numIndices; i++) {
            joined->indices[joined->numIndices] = strip->indices[i];
            joined->numIndices++;
        }
        RwFree(strip->indices);
        strip->indices = NULL;
        if (rest == strip) {'''
REPL["size_rest"] = [(S0, S1)]
REPL["size_rest_next"] = [(S0, S1), (N0, N1)]
A1 = '''        {
            u32 j;
            for (j = 0; j < strip->numIndices; j++) {
                joined->indices[joined->numIndices] = strip->indices[j];
                joined->numIndices++;
            }
        }
        RwFree(strip->indices);
        strip->indices = NULL;
        if (rest == strip) {'''
F0 = '''    for (i = 0; i < strip->numIndices; i++) {
        joined->indices[joined->numIndices] = strip->indices[i];
        joined->numIndices++;
    }
    RwFree(strip->indices);
'''
F1 = '''    {
        u32 j;
        for (j = 0; j < strip->numIndices; j++) {
            joined->indices[joined->numIndices] = strip->indices[j];
            joined->numIndices++;
        }
    }
    RwFree(strip->indices);
'''
REPL["j_last"] = [(S0, S1), (N0, N1), (A0, A1)]
REPL["j_first"] = [(S0, S1), (N0, N1), (F0, F1)]
