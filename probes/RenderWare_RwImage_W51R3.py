"""Wave 51 (R3): RwImageGammaCorrect (fn_804894B8): the back end's speculative unroller pragmas
(ppc_unroll_factor_limit / ppc_unroll_instructions_limit), which the opt_unroll_* ones are not."""
SCORE = ["fn_804894B8"]
FSIG = "RwImage *fn_804894B8(RwImage *image) {\n"
REPL = {"base": []}
for n in (2, 4, 8, 16):
    REPL["uf%d" % n] = [(FSIG, "#pragma ppc_unroll_factor_limit %d\n" % n + FSIG)]
for n in (16, 32, 40, 48, 56, 64, 80, 100, 128, 200):
    REPL["ui%d" % n] = [(FSIG, "#pragma ppc_unroll_instructions_limit %d\n" % n + FSIG)]
    REPL["uiF%d" % n] = [(FSIG, "#pragma ppc_unroll_factor_limit 4\n#pragma ppc_unroll_instructions_limit %d\n" % n + FSIG)]
INC = '#include "Game/rw/r6.h"\n'
for n in (66, 68, 70, 72, 74, 76, 78, 100, 128):
    REPL["file%d" % n] = [(INC, INC + "#pragma ppc_unroll_instructions_limit %d\n" % n)]
SCORE = ["fn_804894B8", "fn_80488088", "fn_804886CC", "fn_80488B94", "fn_8048915C", "fn_80487FA8", "fn_804893B8"]
