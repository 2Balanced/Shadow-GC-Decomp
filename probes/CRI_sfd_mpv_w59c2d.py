# wave 59 C2: both TcNext callers under opt_lifetimes off, n %= fps, decl h m s n odd fps fld.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2c import NF, decl, prag, F0, F1, G0, G1
SCORE = ["fn_803F6A70", "fn_803F5858"]
BASE = NF + decl("h m s n odd fps fld".split()) + prag(F0, F1, "opt_lifetimes") + prag(G0, G1, "opt_lifetimes")
REPL = {"both": BASE}
