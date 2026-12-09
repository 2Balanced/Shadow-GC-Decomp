"""Wave 60 (C3): fn_803C4ADC: the table pointer declared AND stored back like the histories
(`const s32 *t2 = tbl; ... tbl = t2;` at the block end, G4: a named GPR local is not
copy-propagated into): t2 is a coalesced copy of tbl, so it is a neighbour of every value but
tbl, which is what colsim asks for (the address one neighbour fewer than everything else), and
tbl keeps a declared local's index.  With colsim's declaration orders (s2L first, scaleL
declared before scaleR) and every tbl/t2 position."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3.py"), encoding="utf-8").read())
TD = "    const s32 *tbl = lbl_80515A00;\n"
D["t2"] = "    const s32 *t2 = tbl;\n"
def sr(where):
    def f(rest):
        if where == "end":
            return rest.replace("        histL = hL;\n", "        tbl = t2;\n        histL = hL;\n", 1)
        if where == "end2":
            return rest.replace("        histR = hR;\n", "        histR = hR;\n        tbl = t2;\n", 1)
        if where == "src":
            return rest.replace("        src += 0x12;\n    }\n", "        src += 0x12;\n        tbl = t2;\n    }\n", 1)
    return f
REPL = {"base": [(OFN, OFN)]}
B0 = [n for n in CUR if n != "tbl"]
for oname, o in (("cur", B0), ("O1", O1)):
    for tp in range(0, len(o) + 1, 2):
        for t2p in ("after", "last"):
            for where in ("end", "src"):
                oo = o[:]
                oo.insert(tp, "tbl")
                if t2p == "after":
                    oo.insert(tp + 1, "t2")
                else:
                    oo.append("t2")
                REPL["%s_t%d_%s_%s" % (oname, tp, t2p, where)] = [(OFN, make(oo, "decl", None, sr(where)))]
# RESULTS (wave 60): 154 instructions in every variant, best 41 rows.
