ORIG = open("build/t/f188.c").read()
R = """    if (pred->maxerr == 0) {
        pred->rscale = 32767.0;
    } else {
        pred->rscale = 32767.0 / pred->maxerr;
    }
"""
REPL = {
 "r1": [(ORIG, ORIG.replace(R, """    if (pred->maxerr != 0) {
        pred->rscale = 32767.0 / pred->maxerr;
    } else {
        pred->rscale = 32767.0;
    }
"""))],
 "r2": [(ORIG, ORIG.replace(R, """    pred->rscale = (pred->maxerr == 0) ? 32767.0 : 32767.0 / pred->maxerr;
"""))],
 "r3": [(ORIG, ORIG.replace(R, """    if (pred->maxerr == 0) {
        pred->rscale = 32767.0;
    } else {
        pred->rscale = 32767.0 / (double)pred->maxerr;
    }
"""))],
 "lt": [(ORIG, "#pragma opt_loop_invariants off\n" + ORIG + "#pragma opt_loop_invariants reset\n")],
 "v": [(ORIG, ORIG.replace("        v = q * pred->rscale;\n", "        v = (double)q * pred->rscale;\n"))],
 "v2": [(ORIG, ORIG.replace("        q = adxenc_GetErr(pred, i);\n        v = q * pred->rscale;\n", "        v = adxenc_GetErr(pred, i);\n        v = v * pred->rscale;\n"))],
}
SCORE = ["fn_803BF188"]
