# wave 61 C7: proof of concept on the 15-row form: one more coalesced temporary in FINDB (a second
# identity wrap round one backward search's result), and the same wraps with RFind (W61C7c: a
# parameterised helper gives exactly SfdMpvPtr's two nodes per search, rows 15 as the wrap).
SCORE = ["fn_803F770C"]
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import CRI_sfd_mpv_W61C7c as C
AFTER = C.AFTER
FB2, FB1 = C.FB2, C.FB1
def w(old, new):
    return [(old, new.ljust(len(old)))]
REPL = {
    "pp2": AFTER + w(FB2, "        pos = SfdMpvPtr(SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask))));"),
    "pp1": AFTER + w(FB1, "    pos = SfdMpvPtr(SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask))));"),
}
# Results: pp2 15, pp1 15: a nested identity wrap is propagated (14 coalesced neighbours).
