"""Wave 43 (2): ReverbHICreate (fn_80386990) - the delay line and the length pointer of the comb
loop as named locals declared after the counters (retail colours them last, r17/r18), the
operand order of the index, and const copies of the work pointer."""
SCORE = ["fn_80386990"]
COMB = """        for (k = 0; k < 3; k++) {
            if (!DLcreate(&rv->C[k + i * 3], lens[k] + 2)) {
                ReverbHIFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->C[k + i * 3], lens[k]);
            rv->combCoef[k + i * 3] = powf(10.0f, (lens[k] * -3) / (32000.0f * time));
        }
"""
COMB_DL = """        for (k = 0; k < 3; k++) {
            AXFX_REVHI_DELAYLINE *dl = &rv->C[k + i * 3];

            if (!DLcreate(dl, lens[k] + 2)) {
                ReverbHIFree(rv);
                return FALSE;
            }
            DLsetdelay(dl, lens[k]);
            rv->combCoef[k + i * 3] = powf(10.0f, (lens[k] * -3) / (32000.0f * time));
        }
"""
COMB_LP = """        for (k = 0, lp = lens; k < 3; k++, lp++) {
            if (!DLcreate(&rv->C[k + i * 3], *lp + 2)) {
                ReverbHIFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->C[k + i * 3], *lp);
            rv->combCoef[k + i * 3] = powf(10.0f, (*lp * -3) / (32000.0f * time));
        }
"""
COMB_IK = COMB.replace("[k + i * 3]", "[i * 3 + k]")
DECL = "    u8 i;\n    u8 k;\n"
SIG = "int ReverbHICreate(AXFX_REVHI_WORK *rv, f32 coloration,"
SIGW = "int ReverbHICreate(AXFX_REVHI_WORK *work, f32 coloration,"
REPL = {
    "base": [],
    "comb_dl": [(COMB, COMB_DL)],
    "comb_lp": [(DECL, DECL + "    s32 *lp;\n"), (COMB, COMB_LP)],
    "comb_dl_lp": [(DECL, DECL + "    s32 *lp;\n"), (COMB, COMB_LP.replace(
        "            if (!DLcreate(&rv->C[k + i * 3], *lp + 2)) {",
        "            AXFX_REVHI_DELAYLINE *dl = &rv->C[k + i * 3];\n\n            if (!DLcreate(dl, *lp + 2)) {").replace(
        "            DLsetdelay(&rv->C[k + i * 3], *lp);", "            DLsetdelay(dl, *lp);"))],
    "comb_ik": [(COMB, COMB_IK)],
    "const_copy_first": [(SIG, SIGW), (DECL, "    AXFX_REVHI_WORK *const rv = work;\n" + DECL)],
    "const_copy_last": [(SIG, SIGW), (DECL, DECL + "    AXFX_REVHI_WORK *const rv = work;\n")],
}

# Round 2: the all-pass loop's length index spelled from the other side, with and without a
# counter of its own.
AP = """        for (k = 0; k < 2; k++) {
            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {
                ReverbHIFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);
        }
"""
REPL = {
    "ap_3k": [(AP, AP.replace("lens[k + 3]", "lens[3 + k]"))],
    "ap_ptr": [(AP, AP.replace("lens[k + 3]", "(lens + 3)[k]"))],
    "ap_j_3j": [(DECL, DECL + "    u8 j;\n"), (AP, AP.replace("for (k = 0; k < 2; k++)", "for (j = 0; j < 2; j++)").replace("[k + i * 3]", "[j + i * 3]").replace("lens[k + 3]", "lens[3 + j]"))],
    "comb_3i_k": [(COMB, COMB.replace("[k + i * 3]", "[3 * i + k]"))],
}
