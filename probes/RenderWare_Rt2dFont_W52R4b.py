"""Wave 52 (R4): fn_804737E4 over W52R4's inline font-path search: which of the cursor, the counter
and the file are the inline's parameters, the order of its locals and of their set-up."""
import itertools, os
SCORE = ["fn_804737E4"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_Rt2dFont_W52R4.py")).read().split("REPL = {")[0])
REPL = {"cur": []}
PD = {"p": "const RwChar *p", "i": "s32 i", "f": "void *file", "n": "const RwChar *name", "a": "RwChar *path"}
PA = {"p": "lbl_805E1950.fontPath", "i": "0", "f": "0", "n": "name", "a": "path"}
IS = {"p": "    p = lbl_805E1950.fontPath;\n", "i": "    i = 0;\n", "f": "    file = 0;\n"}
for params in ("na", "nap", "nai", "naf", "napi", "naip", "pna", "ina"):
    rest = [x for x in "cfip" if x not in params]
    for perm in itertools.permutations(rest):
        inits = [x for x in perm if x in "pif"]
        for iperm in set(itertools.permutations(inits)):
            fn = ("static inline void *FontFindMetrics(%s) {\n" % ", ".join(PD[x] for x in params)
                  + "".join(D[x] for x in perm) + "\n" + "".join(IS[x] for x in iperm) + BODY_NOINIT
                  + "    return file;\n}\n\n")
            call = "        file = FontFindMetrics(%s);\n" % ", ".join(PA[x] for x in params)
            REPL["%s_%s_%s" % (params, "".join(perm), "".join(iperm))] = [
                (DECLS, "    void *file;\n    s32 i;\n"), (ANCH, fn + ANCH), (LOOP, call)]
