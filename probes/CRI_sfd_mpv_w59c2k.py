# wave 59 C2: fn_803F3CF4 applied: ChkPrm's wk checks as a 2-step loop, SfdMpvInitFrms stepping fr,
# the 16 pair pointers as an int-counted loop (fully unrolled; s32 = long keeps an unfolded guard).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2j import B, P, OLD, H
SCORE = ["fn_803F3CF4", "fn_803F3BA0", "fn_803F87EC", "fn_803F5134"]
REPL = {"apply": B + [(H, H + "    int i;\n"), (OLD, P["p2"])]}
