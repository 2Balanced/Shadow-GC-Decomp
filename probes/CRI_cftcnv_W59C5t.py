"""cftcnv wave 59 (C5): on W59C5s's model order: the GQR save's reload of c (retail keeps it, ours
forwards c's value into the asm) and where zero = 0 goes (ours spills zero, retail three products)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5s as S
SCORE = ["fn_8040977C"]
BASE = S.variant(S.MODEL + S.GQ)
F2 = BASE[0][1]


def v(*pairs):
    f = F2
    for o, n in pairs:
        assert o in f, o
        f = f.replace(o, n, 1)
    return [(S.F, f)]


ZY = "    zero = 0;\n    y = 0;\n"
LOOP = "    for (; y < bh; y++) {\n"
REPL = {"base": [], "m": v()}
REPL["z_late"] = v((ZY, "    y = 0;\n"), (LOOP, "    zero = 0;\n" + LOOP))
REPL["zy_late"] = v((ZY, ""), (LOOP, "    zero = 0;\n    y = 0;\n" + LOOP))
REPL["yz_late"] = v((ZY, ""), (LOOP, "    y = 0;\n    zero = 0;\n" + LOOP))
REPL["for_y"] = v((ZY, "    zero = 0;\n"), (LOOP, "    for (y = 0; y < bh; y++) {\n"))
for ck, ct in {"void": "void *", "f32": "Float32 *", "u8": "Uint8 *", "s32": "Sint32 *"}.items():
    REPL["c_" + ck] = v(("    Uint32 *c;\n", "    %sc;\n" % ct), ("    c = &lbl_805DEFA0;\n", "    c = (%s)&lbl_805DEFA0;\n" % ct.strip()))
