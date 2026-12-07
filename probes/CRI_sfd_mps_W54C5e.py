SCORE = ["fn_803F2BB8"]
H = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {\n"
DC = "    s32 cnt;\n    u8 *p;\n"
LOOP = """        } else {
            for (cnt = 0; len >= 4; cnt++, p++, len--) {
                if (fn_803D4874(p) & 0xD0000) {
                    *skip = cnt;
                    goto found;
                }
            }
            if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
                cnt += len;
            }
            *skip = cnt;
        }
    found:
"""
INL_A = """static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 **pp, s32 *plen, s32 *skip) {
    s32 cnt;
    for (cnt = 0; *plen >= 4; cnt++, (*pp)++, (*plen)--) {
        if (fn_803D4874(*pp) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (*plen > 0 && *plen < 4 && SfdMpsAtEnd(hn, *pp + *plen) != 0) {
        cnt += *plen;
    }
    *skip = cnt;
}

"""
INL_B = """static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 *p, s32 len, s32 *skip) {
    s32 cnt;
    for (cnt = 0; len >= 4; cnt++, p++, len--) {
        if (fn_803D4874(p) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, p + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

"""
LA = """        } else {
            SfdMpsFindPack(hn, &p, &len, skip);
        }
"""
LB = LA.replace("&p, &len", "p, len")
REPL = {"base": []}
REPL["a"] = [(H, INL_A + H), (LOOP, LA), (DC, "    u8 *p;\n")]
REPL["b"] = [(H, INL_B + H), (LOOP, LB), (DC, "    u8 *p;\n")]
REPL["b2"] = [(H, INL_B + H), (LOOP, LB.replace("hn, p, len", "hn, buf, len")), (DC, ""), ("        p = buf;\n", "")]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from CRI_sfd_mps_W54C5b import SITES, RI
for k, (o, n) in SITES.items():
    for base in ("a", "b"):
        REPL[base + "_" + k] = [(H, RI + H)] + REPL[base] + [(o, n)]
BC2 = REPL["b_c2"]
FE = "    return err;\n}\n\nstatic inline s32 SfdMpsPut"
def scoped(prs):
    return [(H, "".join("#pragma %s off\n" % p for p in prs) + H), (FE, "    return err;\n}\n" + "".join("#pragma %s reset\n" % p for p in prs) + "\nstatic inline s32 SfdMpsPut")]
for nm, prs in (("p", ["opt_propagation"]), ("l", ["opt_lifetimes"]), ("pl", ["opt_propagation", "opt_lifetimes"]), ("c", ["opt_common_subs"]), ("d", ["opt_dead_assignments"]), ("li", ["opt_loop_invariants"])):
    REPL["bc2_" + nm] = BC2 + scoped(prs)
INL_D = """static inline void SfdMpsFindPack(SfdMpsHn *hn, u8 **pp, s32 len, s32 *skip) {
    s32 cnt;
    for (cnt = 0; len >= 4; cnt++, (*pp)++, len--) {
        if (fn_803D4874(*pp) & 0xD0000) {
            *skip = cnt;
            return;
        }
    }
    if (len > 0 && len < 4 && SfdMpsAtEnd(hn, *pp + len) != 0) {
        cnt += len;
    }
    *skip = cnt;
}

"""
LD = LA.replace("&p, &len", "&p, len")
REPL["dd"] = [(H, INL_D + H), (LOOP, LD), (DC, "    u8 *p;\n")]
for k in ("c1", "c2", "q2", "q4"):
    REPL["dd_" + k] = [(H, RI + H)] + REPL["dd"] + [SITES[k]]
import itertools
for base in ("a", "dd"):
    b0 = [x for x in REPL[base]]
    for combo in itertools.combinations(["c1", "c2", "q1", "q2", "q3", "q4", "x4", "lp"], 2):
        REPL["%s2_%s" % (base, "_".join(combo))] = [(H, RI + H)] + b0 + [SITES[k] for k in combo]
