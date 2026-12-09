"""Wave 60 (X1): fn_804165D8 on W60X1b's nfa_doit (no flags local: the flag word read through
blend->m_flags; the doIt loop's flag is doIt itself), with the first loop's counters swapped
(outer j, inner i) and the locals declared in orders from the slot-model search (build/t)."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("w60b", os.path.join("probes", "Game_MotionPlayWork_W60X1b.py"))
_b = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_b)
S0 = _b.S0
NFA_D = _b.rep(_b.S, _b.NFA_D)

TYPES = {"layer": "MotionLayer *", "blend": "MotionBlend *", "flags": "u32 "}
H0 = NFA_D[:NFA_D.index("    if (!work) {")]
BODY = NFA_D[len(H0):]
FIRST = """    for (i = 0, free = -1; i < count; i++) {
        for (j = 0; j < n2; j++) {
            if (i == work->m_order[j]) {
                break;
            }
            if (work->m_order[j] == -1) {
                break;
            }
        }
        if (work->m_order[j] == -1) {
            free = i;
            break;
        }
    }
"""
SWAP = FIRST.replace("i", "@").replace("j", "i").replace("@", "j").replace("jf", "if").replace("breaj", "break")
assert "breaj" not in SWAP and "jf (" not in SWAP, SWAP


def header(order, init_stmt=True, extra=()):
    lines = ['extern "C" int fn_804165D8(MotionPlayWork *work, int mode, int from, int to) {']
    for v in order:
        t = TYPES.get(v, "int ")
        if not init_stmt and v in ("doIt", "reused", "type"):
            lines.append("    %s%s = %s;" % (t, v, "3" if v == "type" else "0"))
        else:
            lines.append("    %s%s;" % (t, v))
    lines.append("")
    if init_stmt:
        lines += ["    doIt = 0;", "    reused = 0;", "    type = 3;"]
    return "\n".join(lines) + "\n"


def make(order, body_pairs=(), swap=True, init_stmt=True):
    body = BODY
    if swap:
        assert FIRST in body
        body = body.replace(FIRST, SWAP, 1)
    for o, n in body_pairs:
        assert o in body, o[:60]
        body = body.replace(o, n, 1)
    return [(S0, header(order, init_stmt) + body)]


ORIG = "doIt reused type count free i j n2 index pos found seen prev next layer blend".split()
BEST1 = "blend pos found layer prev reused free next index seen doIt n2 type j count i".split()
REPL = {
    "c_orig_noswap": make(ORIG, swap=False, init_stmt=False),
    "c_orig_noswap_st": make(ORIG, swap=False),
    "c_orig_swap": make(ORIG),
    "c_best1": make(BEST1),
}
SCORE = ["fn_804165D8"]
