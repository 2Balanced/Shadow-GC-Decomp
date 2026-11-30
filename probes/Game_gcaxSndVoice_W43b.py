"""Wave 43, round 2: fn_8043C89C (retail's saved registers: region r31, table r30, first r29, the
layer count r28, i r27, the region count r26, j r25, then data, key, bank and list r24-r21, the
two offsets r20/r19, the layer r18, the node r17, the regions r16 and the layers r15). Locals
declared at the top in retail's order, the node, layer, regions and layers after them or as
expressions, under `#pragma opt_lifetimes off` (the lever of StageManager and ClumpUpdater this
wave) with or without propagation off."""
import itertools

SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
H = "void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, u32 data) {\n"
I = SRC.index(H)
J = SRC.index("\n}\n", I) + 3
OLD = SRC[I:J]

BODY_TOP = """    GcaxProgramBank *table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    node = NULL;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        GcaxTableRef layerRef = ((GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs)))[program];
        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);
        i = 0;
        layerCount = GCAX_REF_COUNT(layerRef);
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        while (i < layerCount) {
            layer = &layers[i];
            j = 0;
            regionCount = GCAX_REF_COUNT(layer->m_regions);
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(layer->m_regions));
            while (j < regionCount) {
                region = &regions[j];
                if (region->m_keyLow <= key && key <= region->m_keyHigh) {
                    node = fn_8043B3DC(list, node);
                    if (node != NULL && node->m_item != NULL) {
                        fn_8043CA7C(bank, (GcaxVoice *)node->m_item, (u32)layer, (u32)table,
                                    (u32)region, key, (u32)first, data);
                    }
                }
                j++;
            }
            i++;
        }
    }
}
"""
DECL = {
    "region": "    GcaxRegion *region;\n",
    "first": "    u8 *first;\n",
    "layerCount": "    int layerCount;\n",
    "i": "    int i;\n",
    "regionCount": "    int regionCount;\n",
    "j": "    int j;\n",
    "node": "    GcaxListNode *node;\n",
    "layer": "    GcaxLayer *layer;\n",
    "regions": "    GcaxRegion *regions;\n",
    "layers": "    GcaxLayer *layers;\n",
}
RETAIL = ["region", "first", "layerCount", "i", "regionCount", "j"]
TAILS = {
    "a": ["layer", "node", "regions", "layers"],
    "b": ["node", "layer", "regions", "layers"],
    "c": ["layers", "regions", "node", "layer"],
}
PR = {
    "lt": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
    "ltprop": ("#pragma opt_lifetimes off\n#pragma opt_propagation off\n",
               "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n"),
    "none": ("", ""),
}
REPL = {}
for (tk, tail), (pk, (on, off)) in itertools.product(TAILS.items(), PR.items()):
    decls = "".join(DECL[n] for n in RETAIL + tail)
    # table is declared with its initializer as the first statement after the declarations,
    # retail ranking it second: put its declaration right after region's instead.
    decls2 = DECL["region"] + "    GcaxProgramBank *table;\n" + "".join(DECL[n] for n in RETAIL[1:] + tail)
    body2 = BODY_TOP.replace("    GcaxProgramBank *table = ", "    table = ", 1)
    REPL["%s_%s" % (tk, pk)] = [(OLD, on + H + decls2 + body2 + off)]
