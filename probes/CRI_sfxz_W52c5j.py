F = "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n"
E = "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n\n/* Sets"
def pr(on, off):
    return [(F, on + "\n" + F), (E, "    sfxz_MakeZtbl(tbl, lo, hi);\n}\n" + off + "\n\n/* Sets")]
REPL = {}
for n in [1, 2, 4, 8, 9, 16]:
    REPL["uc%d" % n] = pr("#pragma opt_unroll_count %d" % n, "#pragma opt_unroll_count reset")
for n in [4, 8, 10, 16, 20, 32, 64]:
    REPL["uic%d" % n] = pr("#pragma opt_unroll_instr_count %d" % n, "#pragma opt_unroll_instr_count reset")
REPL["ul_off"] = pr("#pragma opt_unroll_loops off", "#pragma opt_unroll_loops reset")
for n in [1, 2, 4]:
    REPL["pufl%d" % n] = pr("#pragma ppc_unroll_factor_limit %d" % n, "#pragma ppc_unroll_factor_limit reset")
SCORE = ["fn_803D22F4"]
