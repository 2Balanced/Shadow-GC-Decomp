"""Wave 60 (C3): wave 60 X2's numbering lever (a reused variable's later lifetimes are grouped by
variable and ordered by its first assignment; a dead declaration initialiser counts as that first
assignment). colsim first: every order of the declared locals and the later lifetimes together
(build/t/cs_exp25.py, back-end temporaries held) leaves fn_803C4ADC at 7 wrong registers (decl
table) / 8 (direct table) and fn_803C4D3C (dm39, W60C3i) at 9, none better than declaration
order alone, so the table address (a back-end temporary) still comes first. These check it on
real compiles: a dead `= 0` initialiser on each local in turn (one at a time), on the current
fn_803C4ADC and on fn_803C4D3C's dm39 form."""
import os, re
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ns = {"__file__": os.path.join(_root, "probes", "CRI_adx_adpcm_W60C3i.py")}
exec(open(os.path.join(_root, "probes", "CRI_adx_adpcm_W60C3i.py"), encoding="utf-8").read(), _ns)
FA, HA, FD, HD, FD39 = _ns["FA"], _ns["HA"], _ns["FD"], _ns["HD"], _ns["FD39"]
def deadinit(f, head, var):
    body = f[len(head):]
    decls = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", body).group(1)
    new = re.sub(r"^(    [^\n=(]*[ *]%s);\n" % var, r"\1 = 0;\n", decls, count=1, flags=re.M)
    if new == decls:
        return None
    return head + new + body[len(decls):]
REPL = {"base": [(FD, FD39)]}
for v in ("s2R", "s1R", "j", "nblk", "s1L", "i", "dL", "dR", "s2L", "scaleR", "scaleL", "v1R"):
    a = deadinit(FA, HA, v)
    d = deadinit(FD39, HD, v)
    if a and d:
        REPL["di_" + v] = [(FA, a), (FD, d)]
# RESULTS (wave 60): every di_* keeps 28 + 39 except di_dR (fn_803C4ADC 44) and di_v1R (fn_803C4D3C 54).
