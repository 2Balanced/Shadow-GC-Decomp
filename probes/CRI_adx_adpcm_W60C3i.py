"""Wave 60 (C3): both stereo decoders in the direct-index form (fn_803C4D3C also with v1R and the
first mix as one variable, the copy into s2R before the mix: W60C3h), under each placement of the
history pointers' copy/restore (wave 59's second definitions), to be read with colsim's best
declaration order per variant (build/t/pipe.py): the placement both functions agree on."""
import os, re
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    head = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % name
    a = _s.index(head)
    return head, _s[a:_s.index("\n}\n", a) + 3]
HA, FA = fn("fn_803C4ADC")
HD, FD = fn("fn_803C4D3C")
def direct(f):
    return f.replace("    const s32 *tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
CP = "            s2R = v1R;\n"
MIXB1 = ("            mix = (s2L + v1R) * 7 / 10;\n            CLIP16(mix);\n            dstR[0] = mix;\n"
         "            dstL[0] = mix;\n")
MIXB2 = ("            mix = (s1L + s1R) * 7 / 10;\n            CLIP16(mix);\n            dstR[1] = mix;\n"
         "            dstL[1] = mix;\n")
def merged(f):
    if "    s32 mix;\n" not in f:  # the source already has this form (kept in wave 60)
        return f
    f = f.replace(CP, "", 1)
    f = f.replace(MIXB1, CP + MIXB1.replace("mix", "v1R"), 1)
    f = f.replace(MIXB2, MIXB2.replace("mix", "v1R"), 1)
    f = f.replace("k0 * v1R + k1 * s1R", "k0 * s2R + k1 * s1R", 1)
    return f.replace("    s32 mix;\n", "")
FA0 = direct(FA)
FD0 = merged(direct(FD))
RL = "        histL = hL;\n        histR = hR;\n"
SRC = "        src += 0x12;\n"
TOP = "    for (i = 0; i < nblk; i++) {\n"
IEND = "            dstR += 2;\n        }\n"
DL = "    s16 *hL = histL;\n    s16 *hR = histR;\n"
def H(f, h):
    if h == "H1":
        return f
    if h == "H0":
        return f.replace(RL, "").replace(DL, "")
    if h == "H2":
        return f.replace(RL + SRC, SRC + RL)
    if h == "H3":
        return f.replace(RL, "").replace(TOP, TOP + RL)
    if h == "H4":
        f = f.replace(DL, "    s16 *hL;\n    s16 *hR;\n")
        return f.replace(TOP, TOP + "        hL = histL;\n        hR = histR;\n")
    if h == "H5L":
        return f.replace(RL, "        histL = hL;\n").replace("    s16 *hR = histR;\n", "")
    if h == "H5R":
        return f.replace(RL, "        histR = hR;\n").replace("    s16 *hL = histL;\n", "")
    if h == "H6":
        return f.replace(RL, "").replace(IEND, "            dstR += 2;\n" + RL.replace("        ", "            ") + "        }\n")
    if h == "H7":
        f = f.replace(DL, "    s16 *hL;\n    s16 *hR;\n")
        return f.replace(TOP, "    hL = histL;\n    hR = histR;\n" + TOP, 1)
REPL = {"base": [(FA, FA)]}
for h in ("H0", "H1", "H2", "H3", "H4", "H5L", "H5R", "H6", "H7"):
    REPL["i_" + h] = [(FA, H(FA0, h)), (FD, H(FD0, h))]
# fn_803C4D3C merged (v1R carries the first mix) with the table kept as the declared pointer
FD1 = merged(FD)
REPL["dm_decl"] = [(FD, FD1)]
for h in ("H2", "H7"):
    REPL["dm_decl_" + h] = [(FD, H(FD1, h))]
# real-compile declaration climb (build/t/climb_d3c.py) on dm_decl: 45 -> 39 with s2L and s2R
# swapped; nothing better one swap/move further.
def reorder(f, order):
    body = f[len(HD):]
    decls = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", body).group(1)
    d = {re.search(r"(\w+)( = [^;]*)?;", x).group(1): x for x in decls.splitlines(keepends=True)}
    return HD + "".join(d[n] for n in order) + body[len(decls):]
O39 = ['s2R', 's1R', 's1L', 'i', 'v1R', 'dL', 'dR', 'tbl', 's2L', 'scaleR', 'scaleL', 'nblk', 'j', 'hL', 'hR']
FD39 = reorder(FD1, O39)
REPL["dm39"] = [(FD, FD39)]
# dm39 with the second mix in a variable of its own (declared where mix stood / last / first)
FD39m = FD39.replace(MIXB2.replace("mix", "v1R"), MIXB2, 1)
for nm, pos in (("mixfirst", 0), ("mixlast", None), ("mixmid", 12)):
    o = O39[:]
    if pos is None: o.append("mix")
    else: o.insert(pos, "mix")
    body = FD39m[len(HD):]
    REPL["dm39_" + nm] = [(FD, reorder(HD + "    s32 mix;\n" + body, o))]
for h in ("H2", "H3", "H7"):
    REPL["dm39_" + h] = [(FD, H(FD39, h))]
# colsim's best declaration order for dm39 (9 wrong registers), as a real compile
REPL["dm39_cs"] = [(FD, reorder(FD1, ['s2R', 's1R', 'tbl', 's1L', 's2L', 'dL', 'dR', 'scaleL', 'scaleR', 'hL', 'i', 'v1R', 'hR', 'nblk', 'j']))]
# RESULTS (wave 60): measured on the wave 59 source: base 88 (28 + 60). i_H1/i_H7 116 (31 + 85), i_H2 119, H5L/H5R
# 300 (151 instr), H0/H3/H4/H6 338-340. dm_decl 45 (fn_803C4D3C), climb -> dm39 39 (KEPT in wave 60),
# dm_decl_H2 47, dm39_H2 41, dm39_H3 120, dm39_H7 39, dm39_mix* 39 (same build), dm39_cs 40.
