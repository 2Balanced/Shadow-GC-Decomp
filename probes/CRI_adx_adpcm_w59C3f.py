"""Wave 59 (C3): fn_803C4ADC: histL/histR given a second definition by a save/restore copy pair
(wave 57 C5's sfd_sj lever: under opt_propagation off the restore reaches the later uses, the
copies coalesce into the argument register and cost no code), which would keep each history
pointer as a node coalesced into r6/r8 and live through the function (colsim: retail colours
as if two such nodes existed)."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
DECL = "    s32 dL;\n"
TOP = "    for (i = 0; i < nblk; i++) {\n"
BEND = "        src += 0x12;\n    }\n"
IEND = "            dstR += 2;\n        }\n"
INI = "    nblk = nsmpl / 2;\n"
REPL = {"base": [(OFN, OFN)]}
def V(f, pr=("opt_propagation",)):
    pre = "".join("#pragma %s off\n" % p for p in pr)
    post = "".join("#pragma %s reset\n" % p for p in pr)
    return [(OFN, pre + f + post)]
def make(where, decl="after", init="decl", ptrs=("histL", "histR")):
    f = OFN
    nm = {"histL": "hL", "histR": "hR"}
    if init == "decl":
        d = "".join("    s16 *%s = %s;\n" % (nm[p], p) for p in ptrs)
        a = ""
    else:
        d = "".join("    s16 *%s;\n" % nm[p] for p in ptrs)
        a = "".join("    %s = %s;\n" % (nm[p], p) for p in ptrs)
    if decl == "after":
        f = f.replace(DECL, DECL + d)
    else:
        f = f.replace(HEAD, HEAD + d)
    if a:
        f = f.replace(INI, a + INI) if init == "top" else f.replace(INI, INI + a)
    r = "".join("%s = %s;\n" % (p, nm[p]) for p in ptrs)
    if where == "bend":
        f = f.replace(BEND, "        src += 0x12;\n" + "".join("        " + l + "\n" for l in r.splitlines()) + "    }\n")
    elif where == "btop":
        f = f.replace(TOP, TOP + "".join("        " + l + "\n" for l in r.splitlines()))
    elif where == "iend":
        f = f.replace(IEND, "            dstR += 2;\n" + "".join("            " + l + "\n" for l in r.splitlines()) + "        }\n")
    return f
for where in ("bend", "btop", "iend"):
    for decl in ("after", "first"):
        for init in ("decl", "top", "mid"):
            REPL["%s_%s_%s" % (where, decl, init)] = V(make(where, decl, init))
REPL["bend_after_decl_L"] = V(make("bend", "after", "decl", ("histL",)))
REPL["bend_after_decl_npdl"] = V(make("bend", "after", "decl"), ("opt_propagation", "opt_dead_assignments"))
REPL["np"] = V(OFN)
for where in ("bend", "btop", "iend"):
    REPL["%s_nopr" % where] = V(make(where, "after", "decl"), ())
    REPL["%s_da" % where] = V(make(where, "after", "decl"), ("opt_dead_assignments",))
    REPL["%s_lt" % where] = V(make(where, "after", "decl"), ("opt_lifetimes",))
