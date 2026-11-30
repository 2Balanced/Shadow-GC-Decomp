# Wave 44: _rwStringStreamFindAndRead (fn_80483060): the unicode reader with its character count
# as a variable (probes/RenderWare_RwString_W44.py), against the string reader's count forms and
# declaration orders.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwString_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80483060"]
S_D = "        count = 64;\n        if (length <= 64) {\n            count = length;\n        }"
S_T = "        count = (length > 64) ? 64 : length;"
S_I = "        if (length > 64) {\n            count = 64;\n        } else {\n            count = length;\n        }"
S_M = "        count = length;\n        if (count > 64) {\n            count = 64;\n        }"
DECL_OC = "    char buffer[64];\n    char *out;\n    u32 count;\n"
DECL_CO = "    char buffer[64];\n    u32 count;\n    char *out;\n"
U_M = "        count = length;\n        if (count > 128) {\n            count = 128;\n        }\n"
U_I = "        if (length > 128) {\n            count = 128;\n        } else {\n            count = length;\n        }\n"
UC = dict(_m.COUNTS, m=U_M, i=U_I)
REPL = {}
for sk, sf in (("d", S_D), ("t", S_T), ("i", S_I), ("m", S_M)):
    for dk, df in (("oc", DECL_OC), ("co", DECL_CO)):
        for uk in UC:
            for order in ("aciho", "oacih", "cihao", "ihoac"):
                rep = [(_m.UOLD, _m.ubody(UC[uk], order, False))]
                if sk != "d":
                    rep.append((S_D, sf))
                if dk != "oc":
                    rep.append((DECL_OC, df))
                REPL["s%s%s_u%s_%s" % (sk, dk, uk, order)] = rep
