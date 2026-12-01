"""Wave 49 (agent g2): Load's first loop through a pointer declared ahead of the loader, in forms
that might keep retail's this + i * 8 addressing."""
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
TOP = "    u32 i;\n    void *loader = fn_800122D4();\n"
A = "        if (m_files.m_set1[i].m_index >= 0) {\n            m_clumps[i] = fn_8001277C(loader, m_files.m_set1[i].m_file, m_files.m_set1[i].m_index);\n"
def P(decl, use, pre=""):
    return [(TOP, "    u32 i;\n" + decl + "    void *loader = fn_800122D4();\n"),
            (A, pre + "        if (%s.m_index >= 0) {\n            m_clumps[i] = fn_8001277C(loader, %s.m_file, %s.m_index);\n" % (use, use, use))]
REPL = {
    "base": [],
    "files": P("    UnkMotionFiles_800ADE78 *files = &m_files;\n", "files->m_set1[i]"),
    "set": P("    UnkMotionFile_800ADE6C *set = m_files.m_set1;\n", "set[i]"),
    "fileplus": P("    UnkMotionFile_800ADE6C *file;\n", "file->", "        file = m_files.m_set1 + i;\n"),
    "fileref": P("", "file", "        UnkMotionFile_800ADE6C &file = m_files.m_set1[i];\n"),
    "fileidx": P("    UnkMotionFile_800ADE6C *file;\n", "file[i]", "        file = m_files.m_set1;\n"),
}
REPL["fileplus"] = [(a, b.replace("file->.", "file->")) for a, b in REPL["fileplus"]]
LF = (TOP, "    void *loader = fn_800122D4();\n    u32 i;\n")
MOT = "            if (m_player->m_motion != 0) {\n                fn_80038198(m_clumps[i], fn_800AA584(m_player->m_motion));\n            }\n"
BONE = "            if (s_handModels[i].m_bone >= 0) {\n                m_anims[i] = fn_8041B908(bones[s_handModels[i].m_bone], 1);\n            }\n"
CL = "            m_clumps[i] = fn_80457090(m_clumps[i]);\n"
REPL.update({
    "base": [],
    "lf": [LF],
    "lf_bone": [LF, (BONE, "            s32 bone = s_handModels[i].m_bone;\n            if (bone >= 0) {\n                m_anims[i] = fn_8041B908(bones[bone], 1);\n            }\n")],
    "lf_mot": [LF, (MOT, "            PlayerMotion *motion = m_player->m_motion;\n            if (motion != 0) {\n                fn_80038198(m_clumps[i], fn_800AA584(motion));\n            }\n")],
    "lf_motres": [LF, (MOT, "            if (m_player->m_motion != 0) {\n                UnkClumpFade_80027D5C *m = fn_800AA584(m_player->m_motion);\n                fn_80038198(m_clumps[i], m);\n            }\n")],
    "lf_clump": [LF, (CL, "            RpClump *clump = fn_80457090(m_clumps[i]);\n            m_clumps[i] = clump;\n")],
    "lf_idx": [LF, (A, "        s32 index = m_files.m_set1[i].m_index;\n        if (index >= 0) {\n            m_clumps[i] = fn_8001277C(loader, m_files.m_set1[i].m_file, index);\n")],
    "lf_bone_mot": [LF, (BONE, "            s32 bone = s_handModels[i].m_bone;\n            if (bone >= 0) {\n                m_anims[i] = fn_8041B908(bones[bone], 1);\n            }\n"), (MOT, "            PlayerMotion *motion = m_player->m_motion;\n            if (motion != 0) {\n                fn_80038198(m_clumps[i], fn_800AA584(motion));\n            }\n")],
})
FN = "void MotionHandImpl::Load() {\n"
def PR(*ps):
    on = "".join("#pragma %s\n" % p for p in ps)
    off = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    return (FN, on + FN), ("\nvoid MotionHandImpl::Unload() {", "\n" + off + "void MotionHandImpl::Unload() {")

for p in ["opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off",
          "opt_propagation off", "opt_pointer_analysis on", "opt_strength_reduction off", "opt_dead_code off"]:
    REPL["lf_" + p.split()[0]] = [LF] + list(PR(p))
LOOP = "    for (i = 0; i < 5; i++) {\n        m_anims[i] = 0;\n"
REPL.update({
    "base": [], "lf": [LF],
    "lf_int": [(TOP, "    void *loader = fn_800122D4();\n    int i;\n")],
    "lf_ptrs": [LF, (LOOP, "    for (i = 0; i < 5; i++) {\n        _stMtnPlayWork **anim = &m_anims[i];\n        *anim = 0;\n")],
    "lf_anims_ptr": [LF, (LOOP, "    for (i = 0; i < 5; i++) {\n        *(m_anims + i) = 0;\n")],
    "lf_clumpref": [LF, (LOOP, "    for (i = 0; i < 5; i++) {\n        RpClump *&clump = m_clumps[i];\n        m_anims[i] = 0;\n")],
    "lf_ushort": [(TOP, "    void *loader = fn_800122D4();\n    u16 i;\n")],
    "lf_s32": [(TOP, "    void *loader = fn_800122D4();\n    s32 i;\n")],
})
