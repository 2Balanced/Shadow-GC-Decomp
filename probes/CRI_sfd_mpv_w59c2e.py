# wave 59 C2: fn_803F6A70 on the w59c2d base: the x28 load in d (one web under opt_lifetimes off).
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from CRI_sfd_mpv_w59c2d import BASE
SCORE = ["fn_803F6A70", "fn_803F5858"]
X = """        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
"""
V = {
"e": "        d = hn->tm.tc3c.x28;\n        hn->tm.x1F0 += a2;\n        d = fn_80402344(hn->tm.x1F0, d, b2) - hn->tm.x164;\n",
"a": "        d = fn_80402344(hn->tm.x1F0 += a2, hn->tm.tc3c.x28, b2) - hn->tm.x164;\n",
"r": "        r = hn->tm.tc3c.x28;\n        hn->tm.x1F0 += a2;\n        d = fn_80402344(hn->tm.x1F0, r, b2) - hn->tm.x164;\n",
}
REPL = {"base": BASE}
for k, v in V.items():
    REPL[k] = BASE + [(X, v)]
