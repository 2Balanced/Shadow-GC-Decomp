"""cftcnv wave 60 (C5): fn_804091B4 with the peephole off (retail keeps forwardable srwi/extrwi/clrlwi +
slwi pairs that GC/2.7's peephole merges) and the GQR save/restore as asm statements (the peephole
off leaves C's global store as lis/addi/stw; retail has lis + stw @l)."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_804091B4"]
a = SRC.index("void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
PO = "#pragma peephole off\n"
PR = "#pragma peephole reset\n"
SAVE_C = """    asm {
        mfspr g, GQR4
    }
    lbl_805DEFA0 = g;
    asm {
        li q, 4
        oris q, q, 4
        mtspr GQR4, q
    }
"""
REST_C = """    g2 = lbl_805DEFA0;
    asm {
        mtspr GQR4, g2
    }
"""
SAVE_V = """    asm {
        mfspr g, GQR4
        li q, 4
        lis ga, lbl_805DEFA0@ha
        oris q, q, 4
        stw g, lbl_805DEFA0@l(ga)
        mtspr GQR4, q
    }
"""
REST_V = """    asm {
        lis ga2, lbl_805DEFA0@ha
        lwz g2, lbl_805DEFA0@l(ga2)
        mtspr GQR4, g2
    }
"""
SAVE_P = """    asm {
        mfspr r0, GQR4
        li r7, 4
        lis r6, lbl_805DEFA0@ha
        oris r7, r7, 4
        stw r0, lbl_805DEFA0@l(r6)
        mtspr GQR4, r7
    }
"""
REST_P = """    asm {
        lis r3, lbl_805DEFA0@ha
        lwz r0, lbl_805DEFA0@l(r3)
        mtspr GQR4, r0
    }
"""
GDECL = "    register Uint32 g, q, g2;\n"
def fn(save, rest, decl):
    f = F.replace(SAVE_C, save).replace(REST_C, rest).replace(GDECL, decl)
    return f
REPL = {"base": []}
REPL["po"] = [(F, PO + F + PR)]
REPL["po_v"] = [(F, PO + fn(SAVE_V, REST_V, "    register Uint32 g, q, g2, *ga, *ga2;\n") + PR)]
REPL["po_p"] = [(F, PO + fn(SAVE_P, REST_P, "") + PR)]

# The block body's registers as register variables (t9, t15..t25, t28): no register is named, so
# the allocator keeps K = 29 and may reuse the block's registers for the prologue's temporaries
# (retail: dst->f0C in r16, arg->f00 in r17, dst->f10 in r15).
import re
TEMPS = ["t9"] + ["t%d" % i for i in range(15, 26)] + ["t28"]
def tempify(f):
    i0 = f.index("        for (x = 0; x < bw; x++) {\n")
    i1 = f.index("        ys += ypw * 3;\n")
    inner = re.sub(r"\br(9|1[5-9]|2[0-5]|28)\b", lambda m: "t" + m.group(1), f[i0:i1])
    return f[:i0] + inner + f[i1:]
FV = fn(SAVE_V, REST_V, "    register Uint32 g, q, g2, *ga, *ga2;\n")
def withdecl(f, order):
    """Replace the register declarations with ones in the given order."""
    d0 = f.index("    register Uint32 *out0;\n")
    d1 = f.index("    Sint32 bw, bh, y, x, skip;\n")
    TY = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
          "pv1": "Uint16 *", "pu1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ut": "CftEnt *",
          "vt": "CftEnt *", "ystr": "Sint32 ", "ystr2": "Sint32 ", "zero": "Sint32 ", "g": "Uint32 ",
          "q": "Uint32 ", "g2": "Uint32 ", "ga": "Uint32 *", "ga2": "Uint32 *"}
    for t in TEMPS:
        TY[t] = "Sint32 "
    s = "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    return f[:d0] + s + f[d1:]
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pv1", "pu1", "u", "v", "ut", "vt", "ystr", "ystr2", "zero", "g", "q", "g2", "ga", "ga2"]
FT = tempify(FV)
REPL["po_vt_cur_t"] = [(F, PO + withdecl(FT, CUR + TEMPS) + PR)]
REPL["po_vt_t_cur"] = [(F, PO + withdecl(FT, TEMPS + CUR) + PR)]
