import importlib.util, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("l", os.path.join(HERE, "CRI_sfd_mpv_w53c2l.py"))
l = importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
SCORE = ["fn_803F7368", "fn_803F770C"]
KB = l.REPL["k_i"][0]
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
a = src.index("    lim = n1 + n2 - 3;")
b = src.index("#define SFD_MPV_FIND(")
M0 = src[a:b].rstrip("\n")  # through the closing "    }"
assert M0.endswith("}")
def blk(d):
    return "    { " + d + M0[3:] + " }"
V = {"bp": "u8 *p;", "bl": "s32 lim;", "bpl": "s32 lim; u8 *p;", "bi": "s32 i;", "bpi": "u8 *p; s32 i;", "bli": "s32 lim; s32 i;", "bpli": "s32 lim; u8 *p; s32 i;"}
REPL = {"base_ki": [KB]}
for k, d in V.items():
    for kk, pre in [("", []), ("_ki", [KB])]:
        REPL[k + kk] = pre + [(M0, blk(d))]
