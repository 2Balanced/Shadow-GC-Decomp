# wave 60 C2: fn_803F770C under #pragma opt_lifetimes off (one web per variable), on the macro
# form (x0 = FIND1 written out, s3 = its loop value wrapped) and the inline-search form (W60C2c).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import CRI_sfd_mpv_W60C2a as A
import CRI_sfd_mpv_W60C2c as C

SCORE = ["fn_803F770C"]
FN = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {\n"
NXT = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"


def prag(p, v="off"):
    return [(FN, "#pragma %s %s\n" % (p, v) + FN), (NXT, "#pragma %s reset\n" % p + NXT)]


REPL = {}
for nm, base in [("x0", A.f1()), ("s3", A.f1(A.S3)), ("i0", C.variant()), ("ipp", C.variant(w1=C.P1, w2=C.P2))]:
    REPL[nm + "_lt"] = base + prag("opt_lifetimes")
