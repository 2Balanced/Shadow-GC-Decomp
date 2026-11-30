"""Wave 43: fn_804210E4 with more optimizer pragmas scoped to it (the wave 43 scan found that
opt_common_subs, opt_propagation, opt_lifetimes, opt_loop_invariants and opt_strength_reduction
change nothing here)."""
SCORE = ["fn_804210E4"]
SIG = "void fn_804210E4(u16 *dst, const u16 *src, int count) {\n"
END = """        src += 2;
        dst += 2;
    }
}
"""
def sc(*ps):
    pre = "".join("#pragma %s\n" % p for p in ps)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    return [(SIG, pre + SIG), (SIG + "    if (src == 0 || dst == 0) {", SIG + "    if (src == 0 || dst == 0) {")] + [("    }\n}\n\nUnkMotionNameList_80420C74 *fn_804210AC", "    }\n}\n" + post + "\nUnkMotionNameList_80420C74 *fn_804210AC")]
REPL = {
    "base": [],
    "size_off": sc("optimize_for_size off"),
    "dead_off": sc("opt_dead_code off"),
    "unroll_off": sc("opt_unroll_loops off"),
    "peep_off": sc("peephole off"),
    "deadas_off": sc("opt_dead_assignments off"),
    "ol1": sc("optimization_level 1"),
    "ol0": sc("optimization_level 0"),
    "ol2": sc("optimization_level 2"),
    "ol3": sc("optimization_level 3"),
    "ol2_size_off": sc("optimization_level 2", "optimize_for_size off"),
}

REPL.update({
    "pa_off": sc("opt_pointer_analysis off"),
    "pa_on": sc("opt_pointer_analysis on"),
    "bclr_off": sc("ppc_opt_bclr_bcctr off"),
    "sr_strict": sc("opt_strength_reduction_strict on"),
    "vec_off": sc("opt_vectorize_loops off"),
})
