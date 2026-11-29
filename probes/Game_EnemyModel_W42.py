"""Wave 42: fn_801A3CE4 (retail: entries r31, the parameters r27..r30 in order, then the
induction offsets r26/r25 and count r24, i r23): the entries pointer declared first and the
counts and counters in inner scopes or inline helpers, with and without copy propagation."""
SCORE = ["fn_801A3CE4"]
HEAD = """extern "C" void fn_801A3CE4(UnkModel_801A3E9C *model, int slot, const EnemyMotionTable *table,
                            _stMtnPlayWork *motion) {
"""
B = """    int i;
    int count = table->count;
    model->m_frameCount = count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[count]);
    const EnemyMotionEntry *entries = table->entries;
    for (i = 0; i < count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
    if (motion != 0) {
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
}
"""
SECOND = """    if (motion != 0) {
        model->m_parts[0].SetMotion(motion);
    }
"""
LOOP2 = """        int id = entries[i].value;
        if (id >= 0) {
            RwFrame *frame = model->m_parts[0].FindFrame(id);
            if (frame != 0) {
                model->GetPart(i)->Attach(frame);
            }
        } else if (motion != 0) {
            model->m_parts[i].SetMotion(motion);
        }
"""
A = """    const EnemyMotionEntry *entries;
    {
        int count = table->count;
        model->m_frameCount = count;
        model->m_parts.reset(new UnkModel_801A3E9C::Part[count]);
        entries = table->entries;
        for (int i = 0; i < count; i++) {
            model->m_parts[i].Load(slot, entries[i].id);
        }
    }
""" + SECOND + """    {
        int n = table->count;
        for (int i = 1; i < n; i++) {
""" + LOOP2.replace("\n        ", "\n            ").replace("        int id", "            int id", 1) + """        }
    }
}
"""
INL = """inline void LoadParts_(UnkModel_801A3E9C *model, int slot, const EnemyMotionEntry *entries, int count) {
    for (int i = 0; i < count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
}
"""
C = """    const EnemyMotionEntry *entries;
    int count = table->count;
    model->m_frameCount = count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[count]);
    entries = table->entries;
    LoadParts_(model, slot, entries, count);
""" + SECOND + """    int n = table->count;
    for (int i = 1; i < n; i++) {
""" + LOOP2 + """    }
}
"""
INL2 = """inline void AllocParts_(UnkModel_801A3E9C *model, int count) {
    model->m_frameCount = count;
    model->m_parts.reset(new UnkModel_801A3E9C::Part[count]);
}
"""
D = """    const EnemyMotionEntry *entries;
    int count = table->count;
    AllocParts_(model, count);
    entries = table->entries;
    for (int i = 0; i < count; i++) {
        model->m_parts[i].Load(slot, entries[i].id);
    }
""" + SECOND + """    int n = table->count;
    for (int i = 1; i < n; i++) {
""" + LOOP2 + """    }
}
"""
P = "#pragma opt_propagation off\n"
R = "#pragma opt_propagation reset\n"
REPL = {
  "base": [],
  "a_scopes": [(HEAD + B, HEAD + A)],
  "a_scopes_p": [(HEAD + B, P + HEAD + A + R)],
  "c_inl": [(HEAD + B, INL + HEAD + C)],
  "c_inl_p": [(HEAD + B, INL + P + HEAD + C + R)],
  "d_alloc": [(HEAD + B, INL2 + HEAD + D)],
  "d_alloc_p": [(HEAD + B, INL2 + P + HEAD + D + R)],
}
NEWL = "        model->m_parts.reset(new UnkModel_801A3E9C::Part[count]);\n"
CNT = "        int count = table->count;\n"
HN = "inline UnkModel_801A3E9C::Part *NewParts_(int n) {\n    return new UnkModel_801A3E9C::Part[n];\n}\n"
def ap(*pairs, pre=""):
    t = A
    for o, n in pairs:
        t = t.replace(o, n)
    return [(HEAD + B, pre + P + HEAD + t + R)]
REPL.update({
  "a_p_reg": ap((CNT, "        register int count = table->count;\n")),
  "a_p_sep": ap((CNT, "        int count;\n        count = table->count;\n")),
  "a_p_newinl": ap((NEWL, "        model->m_parts.reset(NewParts_(count));\n"), pre=HN),
  "a_p_u32": ap((CNT, "        u32 count = table->count;\n"), ("for (int i = 0; i < count; i++)", "for (u32 i = 0; i < count; i++)")),
  "a_p_fc": ap((NEWL, "        model->m_parts.reset(new UnkModel_801A3E9C::Part[model->m_frameCount]);\n")),
})
