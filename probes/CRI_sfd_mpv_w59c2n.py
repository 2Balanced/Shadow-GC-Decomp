# wave 59 C2: the w59c2m best (ida) scored on every function of the unit (side effects check).
import importlib.util, os
_s = importlib.util.spec_from_file_location("m", os.path.join(os.path.dirname(__file__), "CRI_sfd_mpv_w59c2m.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_803F3564", "fn_803F5F78", "fn_803F5AA8", "fn_803F5858", "fn_803F6A70", "fn_803F6DB8", "fn_803F5134", "fn_803F4D04", "fn_803F47F4"]
REPL = {"base": [], "ida": _m.GG + _m.IDa}
