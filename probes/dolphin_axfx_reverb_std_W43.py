"""Wave 43: ReverbSTDCreate (fn_80387898) - retail colours the work pointer first (r31), this source
last (r23). Probed: a const copy of the pointer (not merged back into the parameter), separate
counters per loop, the index operand order, and the optimizer pragmas of GC/1.2.5n."""
SCORE = ["fn_80387898"]
SIG = "int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration,"
SIGW = "int ReverbSTDCreate(AXFX_REVSTD_WORK *work, f32 coloration,"
SIGC = "int ReverbSTDCreate(AXFX_REVSTD_WORK *const rv, f32 coloration,"
DECL = "    u8 i;\n    u8 k;\n"
AP = """        for (k = 0; k < 2; k++) {
            if (!DLcreate(&rv->AP[k + i * 2], lens[k + 2] + 2)) {
                ReverbSTDFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->AP[k + i * 2], lens[k + 2]);
        }
"""
APJ = AP.replace("for (k = 0; k < 2; k++)", "for (j = 0; j < 2; j++)").replace("[k + i * 2]", "[j + i * 2]").replace("[k + 2]", "[j + 2]")


def prag(p):
    return [(SIG, "#pragma " + p + "\n" + SIG)]


REPL = {
    "base": [],
    "const_copy_first": [(SIG, SIGW), (DECL, "    AXFX_REVSTD_WORK *const rv = work;\n" + DECL)],
    "const_copy_last": [(SIG, SIGW), (DECL, DECL + "    AXFX_REVSTD_WORK *const rv = work;\n")],
    "const_param": [(SIG, SIGC)],
    "ap_j": [(DECL, DECL + "    u8 j;\n"), (AP, APJ)],
    "index_ik": [(SIG, SIG)] + [("[k + i * 2]", "[i * 2 + k]")] * 5,
    "lifetimes_off": prag("opt_lifetimes off"),
    "dead_assign_off": prag("opt_dead_assignments off"),
    "loop_inv_off": prag("opt_loop_invariants off"),
}

# Round 2: ap_j with the counters declared in other orders, with lifetimes off, and a counter of
# its own for the pre-delay loop.
import itertools as _it
PD = """        for (i = 0; i < 3; i++) {
            rv->preDelayLine[i] = __AXFXAlloc(rv->preDelayTime * sizeof(f32));
            if (rv->preDelayLine[i] == NULL) {
                ReverbSTDFree(rv);
                return FALSE;
            }
            memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));
            rv->preDelayPtr[i] = rv->preDelayLine[i];
        }
"""
PDM = PD.replace("for (i = 0; i < 3; i++)", "for (m = 0; m < 3; m++)").replace("[i]", "[m]")
R2 = {}
for perm in _it.permutations("ikj"):
    d = "".join("    u8 %s;\n" % c for c in perm)
    R2["apj_" + "".join(perm)] = [(DECL, d), (AP, APJ)]
    R2["apj_lt_" + "".join(perm)] = prag("opt_lifetimes off") + [(DECL, d), (AP, APJ)]
for perm in _it.permutations("ikjm"):
    d = "".join("    u8 %s;\n" % c for c in perm)
    R2["apj_pdm_" + "".join(perm)] = [(DECL, d), (AP, APJ), (PD, PDM)]
REPL = R2
