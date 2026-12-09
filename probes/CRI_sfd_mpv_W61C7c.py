# wave 61 C7: fn_803F770C, the 15-row form (code = 0 after the c1.len check) plus one more
# coalesced temporary while code is live (colsim on the traced graph, build/t/dup.py: one more
# coalesced neighbour anywhere in FINDB, at q's load, in the *pcode block, at FIND1's head result,
# its n1 load or its c2 result gives retail's colouring; FIND1's split loop and the end
# computation do not).  Sites tried here: the backward searches through a helper with
# parameters, q forwarded, the fn_803F7368 result in err, the switch value in a local.
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n"
assert _T.count(HEAD0) == 1
CHK = "    if (si.c1.len == 0) {\n        return 0;\n    }\n"
AFTER = [(HEAD0, CHK + "    code = 0;\n")]
FB2 = "        pos = SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)));"
FB1 = "    pos = SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)));"
assert _T.count(FB2) == 1 and _T.count(FB1) == 1
ANCH = "#define SFD_MPV_FINDB("
HLP = """/* wave 61 probe: the backward search as a helper */
static inline u8 *SfdMpvRFind(u8 *data, s32 len, u32 mask) {
    return fn_803D7124(data + len, len, mask);
}

static inline u8 *SfdMpvRFindC(SfdChunk *c, u32 mask) {
    return fn_803D7124(c->data + c->len, c->len, mask);
}

"""
def fb(new2, new1):
    return [(ANCH, HLP + ANCH), (FB2, ("%-96s" % new2).rstrip() if False else new2.ljust(len(FB2))),
            (FB1, new1.ljust(len(FB1)))]
RF = fb("        pos = SfdMpvRFind((si).c2.data, (si).c2.len, (mask));",
        "    pos = SfdMpvRFind((si).c1.data, (si).c1.len, (mask));")
RFC = fb("        pos = SfdMpvRFindC(&(si).c2, (mask));", "    pos = SfdMpvRFindC(&(si).c1, (mask));")
RF2 = fb("        pos = SfdMpvRFind((si).c2.data, (si).c2.len, (mask));", FB1)
RF1 = fb(FB2, "    pos = SfdMpvRFind((si).c1.data, (si).c1.len, (mask));")
QF = [("            fn_803EF498(hn, sj, pos, r);\n", "            fn_803EF498(hn, sj, q, r);\n")]
ER = [("    if (fn_803F7368(&si, code, q) != 0) {", "    if ((err = fn_803F7368(&si, code, q)) != 0) {")]
SWC = [("    switch (fn_803D7224(q)) {\n    case 8:", "    c = fn_803D7224(q);\n    switch (c) {\n    case 8:")]
REPL = {"rf": AFTER + RF, "rfc": AFTER + RFC, "rf2": AFTER + RF2, "rf1": AFTER + RF1,
        "qf": AFTER + QF, "er": AFTER + ER, "swc": AFTER + SWC}
# Results: rf, rfc, rf2, rf1, qf, er, swc all 15 (474); code keeps 14 coalesced neighbours in each
# (build/t/deg.py). SfdMpvRFind(data, len, mask) / SfdMpvRFindC(&chunk, mask) give exactly the two
# coalesced nodes per search that SfdMpvPtr gives (a less contrived spelling of the wave 59 wrap,
# same code, not applied); q forwarded, the fn_803F7368 result in err and the switch value in c add
# nothing (propagated).
