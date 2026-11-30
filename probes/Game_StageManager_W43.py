"""Wave 43: OnStageDataLoaded. Retail adds the header and the index first, then 0x34 (the 'bytes2'
shape of wave 41 does that), and colours the entry after the header and the block (header r27,
block r26, entry r25): the entry behaves like a compiler temporary."""
SCORE = ["OnStageDataLoaded__12StageManagerFP12StageManager"]
SRC = open("src/Game/StageManager.cpp", encoding="utf-8").read()
s = SRC.index("void StageManager::OnStageDataLoaded(StageManager *manager) {")
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
DECL = "        UnkArchiveEntry_8004C358 *entry = header->GetEntry(i);\n"
GE = """    UnkArchiveEntry_8004C358 *GetEntry(int i) {
        return &m_entries[i];
    }
"""
GE2 = GE + """    UnkArchiveEntry_8004C358 *GetEntry2(int i) {
        UnkArchiveEntry_8004C358 *entry = (UnkArchiveEntry_8004C358 *)((u8 *)this + i * 0x38);
        return (UnkArchiveEntry_8004C358 *)((u8 *)entry + 0x34);
    }
    UnkArchiveEntry_8004C358 *GetEntry3(int i) {
        return (UnkArchiveEntry_8004C358 *)((u8 *)this + i * 0x38 + 0x34);
    }
    u8 *Record(int i) { return (u8 *)this + i * 0x38; }
"""
def sub(text, pairs):
    for a, b in pairs:
        assert a in text, a
        text = text.replace(a, b)
    return text
def fnv(pairs):
    return [(GE, GE2), (FN, sub(FN, pairs))]
B2 = "        UnkArchiveEntry_8004C358 *entry = (UnkArchiveEntry_8004C358 *)((u8 *)header + i * 0x38);\n        entry = (UnkArchiveEntry_8004C358 *)((u8 *)entry + 0x34);\n"
REPL = {
    "base": [],
    "noentry_ge": fnv([(DECL, ""), ("entry->", "header->GetEntry(i)->")]),
    "noentry_ge2": fnv([(DECL, ""), ("entry->", "header->GetEntry2(i)->")]),
    "noentry_ge3": fnv([(DECL, ""), ("entry->", "header->GetEntry3(i)->")]),
    "ge2": fnv([(DECL, DECL.replace("GetEntry", "GetEntry2"))]),
    "ge3": fnv([(DECL, DECL.replace("GetEntry", "GetEntry3"))]),
    "rec": fnv([(DECL, "        UnkArchiveEntry_8004C358 *entry = (UnkArchiveEntry_8004C358 *)(header->Record(i) + 0x34);\n")]),
    "b2_top": fnv([(DECL, B2.replace("        UnkArchiveEntry_8004C358 *entry =", "        entry =", 1)),
                   ("    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n", "    UnkArchiveEntry_8004C358 *entry;\n    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n")]),
    "b2_after_hdr": fnv([(DECL, B2.replace("        UnkArchiveEntry_8004C358 *entry =", "        entry =", 1)),
                   ("    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n", "    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n    UnkArchiveEntry_8004C358 *entry;\n")]),
    "b2_blockfirst": fnv([(DECL, "        void *block;\n" + B2), ("            void *block;\n", "")]),
}

HDRLINE = "    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n    for (int i = 2;"
def order(top, b2=True, entry_top=False):
    pairs = [(HDRLINE, top + "    for (i = 2;"), ("            void *block;\n", "")]
    d = B2 if b2 else DECL
    if entry_top:
        pairs.append((DECL, d.replace("        UnkArchiveEntry_8004C358 *entry =", "        entry =", 1)))
    else:
        pairs.append((DECL, d))
    return fnv(pairs)
H = "    UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n"
BL = "    void *block;\n"
I = "    int i;\n"
E = "    UnkArchiveEntry_8004C358 *entry;\n"
REPL.update({
    "o_bl_i_h_b2": order(BL + I + H),
    "o_bl_i_h_ge": order(BL + I + H, b2=False),
    "o_bl_i_h_e_b2": order(BL + I + H + E, entry_top=True),
    "o_bl_i_h_e_ge": order(BL + I + H + E, b2=False, entry_top=True),
    "o_i_h_bl_b2": order(I + H + BL),
    "o_h_i_bl_b2": order(H + I + BL),
    "o_bl_h_i_b2": order(BL + H + I),
})

INC = '#include "size_assert.h"\n'
INC_TB = INC + '#define TBLOCKMANAGE_DEFINE_CLASS\n#include "Game/TBlockManage.h"\n'
BLK = """            void *block;
            void *data = fn_8004C358(s_archive, i, 0, 0);
            block = operator new(0x980);
            if (block != 0) {
                block = __ct__12TBlockManageFP4TaskiPCcPC5Vec3f(block, fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0);
            }
            fn_8003AB68(block, data);
"""
NEWB = """            void *data = fn_8004C358(s_archive, i, 0, 0);
            fn_8003AB68(new TBlockManage(fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0), data);
"""
NEWB2 = """            void *data = fn_8004C358(s_archive, i, 0, 0);
            TBlockManage *block = new TBlockManage(fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0);
            fn_8003AB68(block, data);
"""
REPL.update({
    "newb": [(INC, INC_TB), (BLK, NEWB)],
    "newb_named": [(INC, INC_TB), (BLK, NEWB2)],
    "newb_b2": [(INC, INC_TB), (BLK, NEWB), (DECL, B2)],
    "newb_named_b2": [(INC, INC_TB), (BLK, NEWB2), (DECL, B2)],
})

import itertools
HN = "    UnkArchiveHeader_8004C358 *header;\n"
HASSIGN = "    header = s_archive->m_header;\n"
def order2(decls, entry_top):
    top = "".join(decls) + HASSIGN
    pairs = [(INC, INC_TB), (BLK, NEWB), (HDRLINE, top + "    for (i = 2;")]
    if entry_top:
        pairs.append((DECL, B2.replace("        UnkArchiveEntry_8004C358 *entry =", "        entry =", 1)))
    else:
        pairs.append((DECL, B2))
    return [(GE, GE2)] + [(a, b) for a, b in pairs if a != FN] if False else pairs
for perm in itertools.permutations([("h", HN), ("i", I), ("e", E)]):
    name = "p_" + "".join(p[0] for p in perm)
    REPL[name] = order2([p[1] for p in perm], True)
for perm in itertools.permutations([("h", HN), ("i", I)]):
    name = "q_" + "".join(p[0] for p in perm)
    REPL[name] = order2([p[1] for p in perm], False)

BLK_AFTER = """            void *data = fn_8004C358(s_archive, i, 0, 0);
            void *block = operator new(0x980);
            if (block != 0) {
                block = __ct__12TBlockManageFP4TaskiPCcPC5Vec3f(block, fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0);
            }
            fn_8003AB68(block, data);
"""
BLK_TB = """            void *data = fn_8004C358(s_archive, i, 0, 0);
            TBlockManage *block = (TBlockManage *)operator new(0x980);
            if (block != 0) {
                block = (TBlockManage *)__ct__12TBlockManageFP4TaskiPCcPC5Vec3f(block, fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0);
            }
            fn_8003AB68(block, data);
"""
BLK_CTORRES = """            void *data = fn_8004C358(s_archive, i, 0, 0);
            void *mem = operator new(0x980);
            void *block = 0;
            if (mem != 0) {
                block = __ct__12TBlockManageFP4TaskiPCcPC5Vec3f(mem, fn_801EB304(fn_8001C4F8(), 10), 0, 0, 0);
            }
            fn_8003AB68(block, data);
"""
for nm, blk in (("after", BLK_AFTER), ("ctorres", BLK_CTORRES)):
    REPL["blk_" + nm] = [(BLK, blk)]
    REPL["blk_" + nm + "_b2"] = [(BLK, blk), (DECL, B2)]
    REPL["blk_" + nm + "_b2_ih"] = [(BLK, blk), (HDRLINE, I + H + "    for (i = 2;"), (DECL, B2)]
REPL["newb_b2_ih_init"] = [(INC, INC_TB), (BLK, NEWB), (HDRLINE, I + H + "    for (i = 2;"), (DECL, B2)]
REPL["newb_b2_hdrloop"] = [(INC, INC_TB), (BLK, NEWB), (DECL, B2), (HDRLINE, "    for (int i = 2;"),
    ("    for (int i = 2; i < header->m_count + 2; i++) {\n", "    for (int i = 2; i < s_archive->m_header->m_count + 2; i++) {\n        UnkArchiveHeader_8004C358 *header = s_archive->m_header;\n")]
REPL["newb_b2_self"] = [(INC, INC_TB), (BLK, NEWB), (DECL, B2), (HDRLINE, "    StageManager *self = manager;\n" + HDRLINE), ("manager->m_loadPath", "self->m_loadPath")]
REPL["newb_b2_ih_self"] = [(INC, INC_TB), (BLK, NEWB), (DECL, B2), (HDRLINE, "    StageManager *self = manager;\n" + I + H + "    for (i = 2;"), ("manager->m_loadPath", "self->m_loadPath")]

ARCH = "    /* 0x34 */ UnkArchiveHeader_8004C358 *m_header;\n"
ARCH2 = ARCH + "    UnkArchiveHeader_8004C358 *Header() { return m_header; }\n"
HC = "    UnkArchiveHeader_8004C358 *const header = s_archive->m_header;\n    for (int i = 2;"
HG = "    UnkArchiveHeader_8004C358 *header = s_archive->Header();\n    for (int i = 2;"
NB = [(INC, INC_TB), (BLK, NEWB), (DECL, B2)]
REPL.update({
    "hconst": [(HDRLINE, HC)],
    "hconst_nb": NB + [(HDRLINE, HC)],
    "hget": [(ARCH, ARCH2), (HDRLINE, HG)],
    "hget_nb": NB + [(ARCH, ARCH2), (HDRLINE, HG)],
    "hget_b2": [(ARCH, ARCH2), (HDRLINE, HG), (DECL, B2)],
    "hconst_b2": [(HDRLINE, HC), (DECL, B2)],
    "hcc_nb": NB + [(HDRLINE, HC.replace("UnkArchiveHeader_8004C358 *const", "const UnkArchiveHeader_8004C358 *const")),
                    (B2, B2.replace("(u8 *)header", "(const u8 *)header"))],
})

NBG = [(INC, INC_TB), (BLK, NEWB), (ARCH, ARCH2), (HDRLINE, HG)]
ROW = "struct UnkArchiveRow_ { u8 bytes[0x38]; };\n"
SMH = "void StageManager::OnStageDataLoaded(StageManager *manager) {\n"
ET = "UnkArchiveEntry_8004C358"
REPL.update({
    "g_ge": NBG,
    "g_s1": NBG + [(DECL, "        %s *entry = (%s *)((u8 *)header + 0x34) + i;\n" % (ET, ET))],
    "g_s2": NBG + [(DECL, "        %s *entry = (%s *)&((u8 (*)[0x38])header)[i][0x34];\n" % (ET, ET))],
    "g_s3": NBG + [(SMH, ROW + SMH), (DECL, "        %s *entry = (%s *)(((UnkArchiveRow_ *)header)[i].bytes + 0x34);\n" % (ET, ET))],
    "g_s4": NBG + [(SMH, ROW + SMH), (DECL, "        %s *entry = (%s *)&((UnkArchiveRow_ *)header)[i].bytes[0x34];\n" % (ET, ET))],
    "g_s5": NBG + [(DECL, "        u8 *rec = (u8 *)header + i * 0x38;\n        %s *entry = (%s *)(rec + 0x34);\n" % (ET, ET))],
    "g_s6": NBG + [(DECL, "        u8 *rec = (u8 *)header + i * 0x38;\n        rec += 0x34;\n        %s *entry = (%s *)rec;\n" % (ET, ET))],
    "g_s7": NBG + [(DECL, "        %s *entry = (%s *)((u8 *)header + i * 0x38);\n        entry = (%s *)((u8 *)entry + 0x34);\n" % (ET, ET, ET))],
    "g_s8": NBG + [(DECL, "        %s *entry = (%s *)((u8 *)header + i * sizeof(%s) + 0x34);\n" % (ET, ET, ET))],
    "g_s9": NBG + [(DECL, "        %s *entry = (%s *)((u8 *)(header + 0) + i * 0x38 + 0x34);\n" % (ET, ET))],
})

LDS = "bool StageManager::LoadStageData(bool async) {\n"
def prag(p):
    return [(SMH, "#pragma %s\n" % p + SMH), (LDS, "#pragma %s reset\n" % p.split()[0] + LDS)]
S8 = (DECL, "        %s *entry = (%s *)((u8 *)header + i * sizeof(%s) + 0x34);\n" % (ET, ET, ET))
S7 = (DECL, "        %s *entry = (%s *)((u8 *)header + i * 0x38);\n        entry = (%s *)((u8 *)entry + 0x34);\n" % (ET, ET, ET))
for p in ("opt_common_subs off", "opt_propagation off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off", "opt_strength_reduction off", "scheduling off"):
    k = p.split()[0].replace("opt_", "")
    REPL["g8_" + k] = NBG + [S8] + prag(p)
    REPL["g7_" + k] = NBG + [S7] + prag(p)

LT = prag("opt_lifetimes off")
REPL.update({
    "lt_base": LT,
    "lt_b2": [S7] + LT,
    "lt_b2_nb": [(INC, INC_TB), (BLK, NEWB), S7] + LT,
    "lt_b2_get": [(ARCH, ARCH2), (HDRLINE, HG), S7] + LT,
    "lt_b2_get_nb": NBG + [S7] + LT,
    "lt_b2_get_nbn": [(INC, INC_TB), (BLK, NEWB2), (ARCH, ARCH2), (HDRLINE, HG), S7] + LT,
})
