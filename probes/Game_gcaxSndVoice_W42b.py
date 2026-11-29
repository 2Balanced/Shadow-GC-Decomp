"""Wave 42: fn_8043C89C with copy propagation off and the locals declared at the top in orders
following retail's saved registers (region r31, table r30, first r29, layerCount r28, i r27,
regionCount r26, j r25, the parameters r24..r21, then the two offsets, layer, node, regions, layers)."""
import itertools
SCORE = ["fn_8043C89C"]
OLD_START = "void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, u32 data) {\n"
OLD_END = "/* Works out a voice's AX mix"
src = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
i0 = src.index(OLD_START)
i1 = src.index(OLD_END)
OLD = src[i0:i1]
D = {
    "R": "    GcaxRegion *region;\n",
    "T": "    GcaxProgramBank *table;\n",
    "F": "    u8 *first;\n",
    "C": "    int layerCount;\n",
    "I": "    int i;\n",
    "K": "    int regionCount;\n",
    "J": "    int j;\n",
    "Y": "    GcaxLayer *layer;\n",
    "N": "    GcaxListNode *node;\n",
    "S": "    GcaxRegion *regions;\n",
    "L": "    GcaxLayer *layers;\n",
}
BODY = """    GcaxTableRef *programs;
    GcaxTableRef layerRef;
    GcaxTableRef regionRef;
    node = NULL;
    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        layerRef = programs[program];
        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);
        i = 0;
        layerCount = GCAX_REF_COUNT(layerRef);
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        while (i < layerCount) {
            layer = &layers[i];
            j = 0;
            regionRef = layer->m_regions;
            regionCount = GCAX_REF_COUNT(regionRef);
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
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
#pragma opt_propagation reset

"""
def make(order, prag=True):
    return ("#pragma opt_propagation off\n" if prag else "") + OLD_START + "".join(D[k] for k in order) + BODY.replace("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n" if prag else "")
REPL = {}
for o in ("RTFCIKJYNSL", "RTFCIKJNYSL", "RTFCIKJLSYN", "LSNYRTFCIKJ", "NRTFCIKJYSL", "RTFCIKJ" + "SLYN"):
    REPL["p_" + o] = [(OLD, make(o))]
    REPL["n_" + o] = [(OLD, make(o, False))]
for o in ("LSNYJKICFTR", "JKICFTRLSNY", "LSNYJKICFTR"[::-1]):
    REPL["q_" + o] = [(OLD, make(o))]
    REPL["qn_" + o] = [(OLD, make(o, False))]
