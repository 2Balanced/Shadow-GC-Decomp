"""Wave 45 (t1): fn_801A3CE4 with the counts read through the const table: the second loop's
counter (retail r23, ours r24)."""
SCORE = ["fn_801A3CE4"]
SIG = ('extern "C" void fn_801A3CE4(UnkModel_801A3E9C *model, int slot, const EnemyMotionTable *table,\n'
       '                            _stMtnPlayWork *motion) {')
SYMBOLS = {"fn_801A3CE4": SIG}
B0 = """    int i;
    model->m_frameCount = table->count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[table->count]);
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < table->count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
    if (motion != 0) {
        model->m_parts[0].SetMotion(motion);
    }
    for (i = 1; i < table->count; i++) {
        int id = entries[i].value;
        if (id >= 0) {
            RwFrame *frame = model->m_parts[0].FindFrame(id);
            if (frame != 0) {
                model->GetPart(i)->Attach(frame);
            }
        } else if (motion != 0) {
            model->m_parts[i].SetMotion(motion);
        }
    }
"""
def j2(b):
    p = b.split("    for (i = 1;")
    return p[0] + "    for (j = 1;" + p[1].replace("(i)", "(j)").replace("[i]", "[j]").replace("i < table", "j < table").replace("i++", "j++")
B = {}
B["j_after"] = j2(B0).replace("    int i;\n", "    int i;\n    int j;\n")
B["j_before"] = j2(B0).replace("    int i;\n", "    int j;\n    int i;\n")
B["j_late"] = j2(B0).replace("    for (j = 1;", "    int j;\n    for (j = 1;")
B["for_int"] = B0.replace("    int i;\n", "").replace("for (i = 0", "for (int i = 0").replace("for (i = 1", "for (int i = 1")
B["i_late"] = B0.replace("    int i;\n", "").replace("    for (i = 0", "    int i;\n    for (i = 0")
B["i_mid"] = B0.replace("    int i;\n", "").replace("    const EnemyMotionEntry *entries = table->entries;\n", "    const EnemyMotionEntry *entries = table->entries;\n    int i;\n")
B["entries_first"] = B0.replace("    int i;\n", "    const EnemyMotionEntry *entries;\n    int i;\n").replace("    const EnemyMotionEntry *entries = table", "    entries = table")
B["entries_first_i"] = B0.replace("    int i;\n", "    int i;\n    const EnemyMotionEntry *entries;\n").replace("    const EnemyMotionEntry *entries = table", "    entries = table")
B["nopragma"] = B0
BODIES = {"fn_801A3CE4": B}
