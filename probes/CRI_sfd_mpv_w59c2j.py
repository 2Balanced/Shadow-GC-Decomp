# wave 59 C2: fn_803F3CF4: spellings of the pair loop with the ChkPrm wk loop and SfdMpvInitFrms' fr++.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2h import CK0, IF0, IFS
from CRI_sfd_mpv_w59c2g import OLD, H
from CRI_sfd_mpv_w59c2i import W0, V as WV
SCORE = ["fn_803F3CF4"]
B = [(IF0, IFS["fr"]), (W0, WV["loop_s32"])]
P = {
 "p0": "    for (i = 1; i <= 16; i++) {\n        w->frm[i - 1].pair = &w->bufs.pair[i];\n    }\n",
 "p1": "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = &w->bufs.pair[1 + i];\n    }\n",
 "p2": "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = w->bufs.pair + i + 1;\n    }\n",
 "p3": "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = &w->bufs.pair[1] + i;\n    }\n",
 "p4": "    for (i = 1; i < 17; i++) {\n        w->frm[i - 1].pair = &w->bufs.pair[i];\n    }\n",
 "p5": "    for (i = 0; i < 16; i++) {\n        w->frm[i].pair = w->bufs.pair + (i + 1);\n    }\n",
}
REPL = {}
for t in ("int", "s32", "u32", "long"):
    for k, v in P.items():
        REPL[k + "_" + t] = B + [(H, H + "    %s i;\n" % t), (OLD, v)]
