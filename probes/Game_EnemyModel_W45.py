"""Wave 45 (t1): fn_801A3CE4 without a count variable: the table's count read through the const
pointer at each use (the code generator's own value numbering may unite those loads)."""
SCORE = ["fn_801A3CE4"]
SIG = ('extern "C" void fn_801A3CE4(UnkModel_801A3E9C *model, int slot, const EnemyMotionTable *table,\n'
       '                            _stMtnPlayWork *motion) {')
SYMBOLS = {"fn_801A3CE4": SIG}
TAIL = """    if (motion != 0) {
        model->m_parts[0].SetMotion(motion);
    }
    int n = table->count;
    for (i = 1; i < n; i++) {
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
TAIL2 = TAIL.replace("    int n = table->count;\n", "").replace("i < n", "i < table->count")


def body(head, tail=TAIL):
    return head + tail


V = {}
V["tc_all"] = """    int i;
    model->m_frameCount = table->count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[table->count]);
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < table->count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
"""
V["tc_new_cnt"] = """    int i;
    int count = table->count;
    model->m_frameCount = count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[table->count]);
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
"""
V["tc_store_new"] = """    int i;
    model->m_frameCount = table->count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[table->count]);
    int count = table->count;
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
"""
V["tc_loopfc"] = """    int i;
    model->m_frameCount = table->count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[table->count]);
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < model->m_frameCount; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
"""
B = {}
for k, h in V.items():
    B[k] = body(h)
    B[k + "_t2"] = body(h, TAIL2)
BODIES = {"fn_801A3CE4": B}
