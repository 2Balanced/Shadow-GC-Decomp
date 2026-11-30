"""Wave 43: ReverbHICreate (fn_80386990). Retail colours each loop's counter above the pointers
the loop steps (pre-delay loop: i r17, pointer r16; ours the other way), and gives the comb and
all-pass loops' counters different registers (r23, r17) where ours shares one (r21). Probed:
separate counters per loop, and the optimizer pragmas of GC/1.2.5n."""
SCORE = ["fn_80386990"]
FN = "int ReverbHICreate(AXFX_REVHI_WORK *rv, f32 coloration, f32 time, f32 mix, f32 damping,\n"
DECL = "    u8 i;\n    u8 k;\n"
AP_LOOP = """        for (k = 0; k < 2; k++) {
            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {
                ReverbHIFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);
        }
"""
AP_LOOP_J = AP_LOOP.replace("[k + 3]", "[j + 3]").replace("[k + i * 3]", "[j + i * 3]").replace(
    "for (k = 0; k < 2; k++)", "for (j = 0; j < 2; j++)")
PD_LOOP = """        for (i = 0; i < 3; i++) {
            rv->preDelayLine[i] = __AXFXAlloc(rv->preDelayTime * sizeof(f32));
            if (rv->preDelayLine[i] == NULL) {
                ReverbHIFree(rv);
                return FALSE;
            }
            memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));
            rv->preDelayPtr[i] = rv->preDelayLine[i];
        }
"""
PD_LOOP_J = PD_LOOP.replace("[i]", "[j]").replace("for (i = 0; i < 3; i++)", "for (j = 0; j < 3; j++)")


def prag(p):
    return [(FN, "#pragma " + p + "\n" + FN)]


REPL = {
    "base": [],
    "pd_j": [(DECL, DECL + "    u8 j;\n"), (PD_LOOP, PD_LOOP_J)],
    "ap_j": [(DECL, DECL + "    u8 j;\n"), (AP_LOOP, AP_LOOP_J)],
    "ap_pd_j": [(DECL, DECL + "    u8 j;\n"), (AP_LOOP, AP_LOOP_J), (PD_LOOP, PD_LOOP_J)],
    "j_first_ap_pd": [(DECL, "    u8 j;\n" + DECL), (AP_LOOP, AP_LOOP_J), (PD_LOOP, PD_LOOP_J)],
    "lifetimes_off": prag("opt_lifetimes off"),
    "sr_strict": prag("opt_strength_reduction_strict on"),
    "size": prag("optimize_for_size on"),
    "cse_off": prag("opt_common_subs off"),
    "dead_assign_off": prag("opt_dead_assignments off"),
    "global_opt_off": prag("global_optimizer off"),
    "sched_off": prag("scheduling off"),
}
