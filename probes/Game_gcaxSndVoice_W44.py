"""Wave 44: fn_8043C89C written like its matched sibling fn_8043C9D0 (locals at the top, for
loops), with and without that function's `opt_propagation off`."""
SCORE = ["fn_8043C89C"]
SRC = open('src/Game/gcaxSndVoice.c', encoding="utf-8").read()
a = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, u32 data) {")
b = SRC.index("/* Works out a voice's AX mix", a)
TEXT = SRC[a:b]
HEAD = "void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, u32 data) {\n"
def fn(decls, body, pragma=""):
    t = HEAD + decls + body + "}\n\n"
    if pragma:
        t = "#pragma %s\n" % pragma + t.rstrip("\n") + "\n#pragma %s\n\n" % (pragma.rsplit(" ", 1)[0] + " reset")
    return t
D1 = """    GcaxRegion *region;
    GcaxProgramBank *table;
    u8 *first;
    int layerCount;
    int i;
    int regionCount;
    int j;
    GcaxLayer *layer;
    GcaxListNode *node;
    GcaxRegion *regions;
    GcaxLayer *layers;
    GcaxTableRef *programs;
    GcaxTableRef layerRef;
    GcaxTableRef regionRef;
"""
B1 = """    node = NULL;
    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        layerRef = programs[program];
        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        layerCount = GCAX_REF_COUNT(layerRef);
        for (i = 0; i < layerCount; i++) {
            layer = &layers[i];
            regionRef = layer->m_regions;
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
            regionCount = GCAX_REF_COUNT(regionRef);
            for (j = 0; j < regionCount; j++) {
                region = &regions[j];
                if (region->m_keyLow <= key && key <= region->m_keyHigh) {
                    node = fn_8043B3DC(list, node);
                    if (node != NULL && node->m_item != NULL) {
                        fn_8043CA7C(bank, (GcaxVoice *)node->m_item, (u32)layer, (u32)table,
                                    (u32)region, key, (u32)first, data);
                    }
                }
            }
        }
    }
"""
REPL = {"base": []}
REPL["sib"] = [(TEXT, fn(D1, B1))]
REPL["sib_prop"] = [(TEXT, fn(D1, B1, "opt_propagation off"))]
REPL["sib_li"] = [(TEXT, fn(D1, B1, "opt_loop_invariants off"))]
REPL["sib_lt"] = [(TEXT, fn(D1, B1, "opt_lifetimes off"))]
REPL["sib_da"] = [(TEXT, fn(D1, B1, "opt_dead_assignments off"))]

# the list's next node compared as the call's value (retail: cmplwi r3,0 / mr r17,r3, then the
# item read through r3)
B2 = B1.replace("""                    node = fn_8043B3DC(list, node);
                    if (node != NULL && node->m_item != NULL) {""", """                    if ((node = fn_8043B3DC(list, node)) != NULL && node->m_item != NULL) {""")
B3 = B1.replace("""                    node = fn_8043B3DC(list, node);
                    if (node != NULL && node->m_item != NULL) {
                        fn_8043CA7C(bank, (GcaxVoice *)node->m_item,""", """                    next = fn_8043B3DC(list, node);
                    node = next;
                    if (next != NULL && next->m_item != NULL) {
                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item,""")
D3 = D1 + "    GcaxListNode *next;\n"
for nm, d, bdy in (("asg", D1, B2), ("next", D3, B3)):
    REPL[nm] = [(TEXT, fn(d, bdy))]
    REPL[nm + "_da"] = [(TEXT, fn(d, bdy, "opt_dead_assignments off"))]
    REPL[nm + "_li"] = [(TEXT, fn(d, bdy, "opt_loop_invariants off"))]
    REPL[nm + "_prop"] = [(TEXT, fn(d, bdy, "opt_propagation off"))]
REPL["next_lt"] = [(TEXT, fn(D3, B3, "opt_lifetimes off"))]

# fn_8043CA7C taking what the caller has (int bank, typed pointers): no conversions to hoist
SCORE = ["fn_8043C89C", "fn_8043CA7C"]
P_OLD = """void fn_8043CA7C(u32 bank, GcaxVoice *object, u32 groupEntry, u32 table, u32 entry, int value,
                 u32 firstBase, u32 data);"""
P_NEW = """void fn_8043CA7C(int bank, GcaxVoice *object, GcaxLayer *groupEntry, GcaxProgramBank *table,
                 GcaxRegion *entry, int value, u8 *firstBase, u32 data);"""
D_OLD = """void fn_8043CA7C(u32 bank, GcaxVoice *object, u32 groupEntry, u32 table, u32 entry, int value,
                 u32 firstBase, u32 data) {"""
D_NEW = """void fn_8043CA7C(int bank, GcaxVoice *object, GcaxLayer *groupEntry, GcaxProgramBank *table,
                 GcaxRegion *entry, int value, u8 *firstBase, u32 data) {"""
B4 = B3.replace("""(u32)layer, (u32)table,
                                    (u32)region, key, (u32)first, data);""", """layer, table, region, key,
                                    first, data);""")
TYPED = [(P_OLD, P_NEW), (D_OLD, D_NEW)]
for nm, pr in (("typed", ""), ("typed_da", "opt_dead_assignments off"), ("typed_li", "opt_loop_invariants off"), ("typed_prop", "opt_propagation off"), ("typed_lt", "opt_lifetimes off")):
    REPL[nm] = TYPED + [(TEXT, fn(D3, B4, pr))]
D_NEW2 = """void fn_8043CA7C(int bank, GcaxVoice *object, GcaxLayer *layerArg, GcaxProgramBank *tableArg,
                 GcaxRegion *regionArg, int value, u8 *firstArg, u32 data) {
    u32 groupEntry = (u32)layerArg;
    u32 table = (u32)tableArg;
    u32 entry = (u32)regionArg;
    u32 firstBase = (u32)firstArg;"""
TYPED2 = [(P_OLD, P_NEW), (D_OLD, D_NEW2)]
for nm, pr in (("typed", ""), ("typed_da", "opt_dead_assignments off"), ("typed_li", "opt_loop_invariants off"), ("typed_prop", "opt_propagation off"), ("typed_lt", "opt_lifetimes off")):
    REPL[nm] = TYPED2 + [(TEXT, fn(D3, B4, pr))]
C_OLD = """            fn_8043CA7C(voice->field_0xE4, voice, voice->field_0xE8, voice->field_0xEC,
                        voice->field_0xF0, voice->field_0xF4, voice->field_0xF8, voice->field_0xFC);"""
C_NEW = """            fn_8043CA7C(voice->field_0xE4, voice, (GcaxLayer *)voice->field_0xE8,
                        (GcaxProgramBank *)voice->field_0xEC, (GcaxRegion *)voice->field_0xF0,
                        voice->field_0xF4, (u8 *)voice->field_0xF8, voice->field_0xFC);"""
TYPED3 = TYPED2 + [(C_OLD, C_NEW)]
SCORE = ["fn_8043C89C", "fn_8043CA7C", "fn_8043BE6C"]
for nm, pr in (("typed", ""), ("typed_da", "opt_dead_assignments off"), ("typed_li", "opt_loop_invariants off"), ("typed_prop", "opt_propagation off"), ("typed_lt", "opt_lifetimes off")):
    REPL[nm] = TYPED3 + [(TEXT, fn(D3, B4, pr))]
