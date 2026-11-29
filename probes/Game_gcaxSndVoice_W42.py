"""Wave 42: fn_8043C9D0 (retail forms the program table's pointer first, `add r4,table,offset`,
and indexes it with lwzx; GC/2.7 folds the offset into the index): the table pointers through an
inline function, and the program table's pointer formed in an earlier block."""
SCORE = ["fn_8043C9D0"]
FH = "int fn_8043C9D0(int bank, u32 program, int key) {\n"
OLD = """int fn_8043C9D0(int bank, u32 program, int key) {
    int count = 0;
    GcaxProgramBank *table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        GcaxTableRef *programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        GcaxTableRef layerRef = programs[program];
        GcaxLayer *layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
"""
REF = "static inline void *GcaxRef(void *base, GcaxTableRef ref) {\n    return (u8 *)base + GCAX_REF_OFFSET(ref);\n}\n\n"
REPL = {
    "inl_all": [(OLD, REF + OLD.replace("(GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs))", "(GcaxTableRef *)GcaxRef(table, table->m_programs)")
                 .replace("(GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef))", "(GcaxLayer *)GcaxRef(table, layerRef)")),
                ("(GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef))", "(GcaxRegion *)GcaxRef(table, regionRef)")],
    "inl_programs": [(OLD, REF + OLD.replace("(GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs))", "(GcaxTableRef *)GcaxRef(table, table->m_programs)"))],
    "early_programs": [(OLD, """int fn_8043C9D0(int bank, u32 program, int key) {
    int count = 0;
    GcaxProgramBank *table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    GcaxTableRef *programs;
    if (table == NULL) {
        return count;
    }
    programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
    if (GCAX_REF_COUNT(table->m_programs) > program) {
        GcaxTableRef layerRef = programs[program];
        GcaxLayer *layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
""")],
    "ptr_add": [(OLD, OLD.replace("GcaxTableRef layerRef = programs[program];", "GcaxTableRef layerRef = *(programs + program);"))],
    "prop_off": [(FH, "#pragma opt_propagation off\n" + FH), ("/* Starts one voice of the list for every region", "#pragma opt_propagation reset\n/* Starts one voice of the list for every region")],
}
import itertools
FULL_OLD = """int fn_8043C9D0(int bank, u32 program, int key) {
    int count = 0;
    GcaxProgramBank *table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        GcaxTableRef *programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        GcaxTableRef layerRef = programs[program];
        GcaxLayer *layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        int i;
        for (i = 0; i < (int)GCAX_REF_COUNT(layerRef); i++) {
            GcaxTableRef regionRef = layers[i].m_regions;
            GcaxRegion *regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
            int j;
            for (j = 0; j < (int)GCAX_REF_COUNT(regionRef); j++) {
"""
DECLS = {
    "c": "    int count;\n",
    "t": "    GcaxProgramBank *table;\n",
    "l": "    GcaxLayer *layers;\n",
    "r": "    GcaxRegion *regions;\n",
    "i": "    int i;\n",
}
def full(order):
    head = "int fn_8043C9D0(int bank, u32 program, int key) {\n" + "".join(DECLS[k] for k in order)
    return head + """    GcaxTableRef *programs;
    GcaxTableRef layerRef;
    GcaxTableRef regionRef;
    int j;
    count = 0;
    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;
    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {
        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));
        layerRef = programs[program];
        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));
        for (i = 0; i < (int)GCAX_REF_COUNT(layerRef); i++) {
            regionRef = layers[i].m_regions;
            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));
            for (j = 0; j < (int)GCAX_REF_COUNT(regionRef); j++) {
"""
for perm in itertools.permutations("ctlri"):
    o = "".join(perm)
    REPL["po_" + o] = REPL["prop_off"] + [(FULL_OLD, full(o))]
DECLS["n"] = "    int numLayers;\n"
def full_n(order):
    return full(order).replace("        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));\n        for (i = 0; i < (int)GCAX_REF_COUNT(layerRef); i++) {\n",
                               "        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));\n        numLayers = GCAX_REF_COUNT(layerRef);\n        for (i = 0; i < numLayers; i++) {\n")
for base in ("crtli", "rctli", "rtcli", "rtlci", "rtlic"):
    for pos in range(6):
        o = base[:pos] + "n" + base[pos:]
        REPL["pn_" + o] = REPL["prop_off"] + [(FULL_OLD, full_n(o))]
for pos in range(6):
    o = "lrtni"[:pos] + "c" + "lrtni"[pos:]
    REPL["pq_" + o] = REPL["prop_off"] + [(FULL_OLD, full_n(o))]
for pos in range(6):
    o = "lrtni"[:pos] + "c" + "lrtni"[pos:]
    REPL["nq_" + o] = [(FULL_OLD, full_n(o))]
