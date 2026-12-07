"""Wave 53 (G2): UnkEventCharaList::Find's two "second argument first" rows."""
SCORE = ["Find__26UnkEventCharaList_80172D4CFPCc"]
GP = "    model->m_part = GetPart(copy);\n"
REPL = {
    "base": [],
    "g_cast": [(GP, "    model->m_part = GetPart((const char *)copy);\n")],
    "g_part": [(GP, "    int part = GetPart(copy);\n    model->m_part = part;\n")],
    "g_plus0": [(GP, "    model->m_part = GetPart(copy + 0);\n")],
    "g_name": [(GP, "    model->m_part = GetPart(model->m_name);\n")],
    "g_cc": [("    char *copy;\n", "    const char *copy;\n"), ("    copy = CopyBaseName(base);\n", "    copy = CopyBaseName(base);\n"),
             ("tag = fn_803AC6C0(copy,", "tag = fn_803AC6C0((char *)copy,")],
    "g_list": [(GP, "    UnkEventCharaList_80172D4C *list = this;\n    model->m_part = list->GetPart(copy);\n")],
    "s_strcmp_rev": [("strcmp(m_models[i].m_name, copy)", "strcmp(m_models[i].m_name, (const char *)copy)")],
    "s_ol": [("UnkEventCharaModel *UnkEventCharaList_80172D4C::Find(const char *name) {\n", "#pragma opt_lifetimes off\nUnkEventCharaModel *UnkEventCharaList_80172D4C::Find(const char *name) {\n"),
             ("void UnkEventCharaList_80172D4C::SetVisible", "#pragma opt_lifetimes reset\nvoid UnkEventCharaList_80172D4C::SetVisible")],
}
FH = "UnkEventCharaModel *UnkEventCharaList_80172D4C::Find(const char *name) {\n"
ID = "inline const char *IdZ_(const char *s) {\n    return s;\n}\n\n"
REPL.update({
    "g_id": [(FH, ID + FH), (GP, "    model->m_part = GetPart(IdZ_(copy));\n")],
    "g_addr": [(GP, "    model->m_part = GetPart(&copy[0]);\n")],
    "g_ternary": [(GP, "    model->m_part = GetPart(copy ? copy : 0);\n")],
})
REPL.update({
    "s_paren": [("strcmp(m_models[i].m_name, copy)", "(strcmp)(m_models[i].m_name, copy)")],
    "s_std": [("strcmp(m_models[i].m_name, copy)", "std::strcmp(m_models[i].m_name, copy)")],
})
SC = "strcmp(m_models[i].m_name, copy) == 0"
REPL.update({
    "l_not": [(SC, "!strcmp(m_models[i].m_name, copy)")],
    "l_swap": [(SC, "strcmp(copy, m_models[i].m_name) == 0")],
    "l_name": [(SC, "strcmp(m_models[i].m_name, (char *)copy) == 0")],
})
REPL.update({
    "x_nouse": [(SC, "strcmp(m_models[i].m_name, base) == 0")],
    "x_uncond": [("        } else if (" + SC + ") {", "        }\n        if (" + SC + ") {")],
})
CA = "    copy = CopyBaseName(base);\n    tag = fn_803AC6C0(copy, \"!LOCATOR\");\n"
REPL.update({
    "a_assign": [(CA, "    tag = fn_803AC6C0(copy = CopyBaseName(base), \"!LOCATOR\");\n")],
    "a_assign2": [(CA, "    tag = fn_803AC6C0(copy = CopyBaseName(fn_802DFAB4(fn_801702E4(), name)), \"!LOCATOR\");\n"), ("    base = fn_802DFAB4(fn_801702E4(), name);\n", "")],
    "a_assign_gp": [(CA, "    tag = fn_803AC6C0(copy = CopyBaseName(base), \"!LOCATOR\");\n"), (GP, "    UnkEventCharaList_80172D4C *list = this;\n    model->m_part = list->GetPart(copy);\n")],
})
DECL = "    UnkEventCharaModel *model;\n    int i;\n    int free;\n    const char *base;\n    char *copy;\n    char *tag;\n    free = -1;\n    base = fn_802DFAB4(fn_801702E4(), name);\n    copy = CopyBaseName(base);\n"
REPL.update({
    "c_copy": [(DECL, "    UnkEventCharaModel *model;\n    int i;\n    int free;\n    const char *base;\n    char *tag;\n    free = -1;\n    base = fn_802DFAB4(fn_801702E4(), name);\n    char *const copy = CopyBaseName(base);\n")],
    "c_copy_base": [(DECL, "    UnkEventCharaModel *model;\n    int i;\n    int free;\n    char *tag;\n    free = -1;\n    const char *const base = fn_802DFAB4(fn_801702E4(), name);\n    char *const copy = CopyBaseName(base);\n")],
    "c_name": [(FH, FH.replace("const char *name", "const char *const name"))],
    "c_copy_name": [(DECL, "    UnkEventCharaModel *model;\n    int i;\n    int free;\n    const char *base;\n    char *tag;\n    free = -1;\n    base = fn_802DFAB4(fn_801702E4(), name);\n    char *const copy = CopyBaseName(base);\n"), (FH, FH.replace("const char *name", "const char *const name"))],
})
CBO = """    if (base != 0) {
        u32 length = strlen(base);
        copy = (char *)fn_80049B90(length + 1, 2);
        strcpy(copy, base);
        for (u32 j = length - 1; j > 0; j--) {
            if (copy[j] == '.') {
                copy[j] = 0;
            }
        }
    } else {
        copy = 0;
    }
"""
REPL.update({
    "w_out": [("    copy = CopyBaseName(base);\n", CBO)],
    "w_out_len": [("    copy = CopyBaseName(base);\n", CBO.replace("        u32 length = strlen(base);\n", "        length = strlen(base);\n")), ("    char *tag;\n", "    char *tag;\n    u32 length;\n")],
})
CUTS = """    tag = fn_803AC6C0(copy, "!LOCATOR");
    if (tag != 0) {
        *tag = 0;
    }
    tag = fn_803AC6C0(copy, lbl_805E6830);
    if (tag != 0) {
        *tag = 0;
    }
    tag = fn_803AC6C0(copy, lbl_805ED3D0);
    if (tag != 0) {
        *tag = 0;
    }
"""
def helper(body_decl):
    h = "inline char *CopyCharaNameZ_(const char *name) {\n    char *copy;\n    char *tag;\n" + CBO.replace("base", "name") + CUTS + "    return copy;\n}\n\n"
    return h
OLD = "    copy = CopyBaseName(base);\n" + CUTS
REPL.update({
    "h_all": [(FH, helper(0) + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n")],
    "h_all_nobase": [(FH, helper(0) + FH), (OLD, "    copy = CopyCharaNameZ_(fn_802DFAB4(fn_801702E4(), name));\n"), ("    base = fn_802DFAB4(fn_801702E4(), name);\n", "")],
})
HA = [(FH, helper(0) + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n")]
W1 = "inline int PartOfZ_(UnkEventCharaList_80172D4C *list, const char *name) {\n    return list->GetPart(name);\n}\n\n"
W2 = "inline int PartOfZ_(const char *name, UnkEventCharaList_80172D4C *list) {\n    return list->GetPart(name);\n}\n\n"
REPL.update({
    "h_w1": [(FH, helper(0) + W1 + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n"), (GP, "    model->m_part = PartOfZ_(this, copy);\n")],
    "h_w2": [(FH, helper(0) + W2 + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n"), (GP, "    model->m_part = PartOfZ_(copy, this);\n")],
    "h_list": HA + [(GP, "    UnkEventCharaList_80172D4C *list = this;\n    model->m_part = list->GetPart(copy);\n")],
    "h_name": HA + [(GP, "    const char *partName = copy;\n    model->m_part = GetPart(partName);\n")],
})
TAIL = """    model = &m_models[free];
    strcpy(model->m_name, copy);
    model->m_chara = GetEventChara(copy);
    model->m_part = GetPart(copy);
    fn_80049B34(copy);
    m_models[free].m_model = new UnkEventModel_80170A9C(model->m_name, m_scene);
    return model;
"""
assert TAIL in open(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'src', 'Game', 'UnkEventCharaList_80172D4C.cpp')).read().replace('\r\n','\n')
def tailinl(params, call, body_this="list->"):
    b = TAIL.replace("m_models", body_this + "m_models").replace("GetPart(", body_this + "GetPart(").replace("m_scene", body_this + "m_scene")
    b = b.replace("    model = ", "    UnkEventCharaModel *model = ")
    return "inline UnkEventCharaModel *AddModelZ_(" + params + ") {\n" + b + "}\n\n", call
T1 = tailinl("UnkEventCharaList_80172D4C *list, int free, char *copy", "    return AddModelZ_(this, free, copy);\n")
T2 = tailinl("UnkEventCharaList_80172D4C *list, char *copy, int free", "    return AddModelZ_(this, copy, free);\n")
T3 = tailinl("char *copy, int free, UnkEventCharaList_80172D4C *list", "    return AddModelZ_(copy, free, this);\n")
for nm, (d, c) in (("t1", T1), ("t2", T2), ("t3", T3)):
    REPL["h_" + nm] = [(FH, helper(0) + d + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n"), (TAIL, c)]
for nm, rep in (("x_cast", "((UnkEventCharaList_80172D4C *)this)->GetPart(copy)"),
                ("x_deref", "(*this).GetPart(copy)"),
                ("x_cls", "UnkEventCharaList_80172D4C::GetPart(copy)"),
                ("x_args2", "GetPart((char *)copy)")):
    REPL["h_" + nm] = HA + [(GP, "    model->m_part = " + rep + ";\n")]
HDR = {"h_const": {"Game/PjsEventActionScene.h": [("    int GetPart(const char *name);\n", "    int GetPart(const char *name) const;\n")]}}
REPL["h_const"] = HA + [("int UnkEventCharaList_80172D4C::GetPart(const char *name) {", "int UnkEventCharaList_80172D4C::GetPart(const char *name) const {")]
SCORE = [("Find__26UnkEventCharaList_80172D4CFPCc", "Find__26UnkEventCharaList_80172D4CFPCc")]
SV = "void UnkEventCharaList_80172D4C::SetVisible"
def prag(p):
    return [(FH, "#pragma " + p + " off\n" + FH), (SV, "#pragma " + p + " reset\n" + SV)]
for p in ("opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments"):
    REPL["w1_" + p] = REPL["h_w1"] + prag(p)
    REPL["w2_" + p] = REPL["h_w2"] + prag(p)
W3 = "inline int PartOfZ_(UnkEventCharaList_80172D4C *list, const char *name) {\n    name = static_cast<const char *>(name);\n    return list->GetPart(name);\n}\n\n"
W4 = "inline int PartOfZ_(UnkEventCharaList_80172D4C *list, const char *name) {\n    list = static_cast<UnkEventCharaList_80172D4C *>(list);\n    name = static_cast<const char *>(name);\n    return list->GetPart(name);\n}\n\n"
W5 = "inline int PartOfZ_(UnkEventCharaList_80172D4C *list, const char *name) {\n    list = static_cast<UnkEventCharaList_80172D4C *>(list);\n    return list->GetPart(name);\n}\n\n"
for nm, w in (("w3", W3), ("w4", W4), ("w5", W5)):
    REPL["h_" + nm] = [(FH, helper(0) + w + FH), (OLD, "    copy = CopyCharaNameZ_(base);\n"), (GP, "    model->m_part = PartOfZ_(this, copy);\n")]
HDR["h_cparam"] = {"Game/PjsEventActionScene.h": [("    int GetPart(const char *name);\n", "    int GetPart(const char *const name);\n")]}
REPL["h_cparam"] = HA
HDR["h_cparam2"] = {"Game/PjsEventActionScene.h": [("    UnkEventCharaModel *Find(const char *name);\n", "    UnkEventCharaModel *Find(const char *const name);\n")]}
REPL["h_cparam2"] = HA + [(FH, FH.replace("const char *name", "const char *const name"))]
