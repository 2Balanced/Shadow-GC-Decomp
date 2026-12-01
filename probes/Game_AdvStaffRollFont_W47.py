"""Wave 47 (g3): ParseEscape. The volatile read of the character (W42 vol_ptr: one load per pass,
54 rows) combined with scoped optimizer pragmas so that each test promotes the character again."""
import os
_h = {"__file__": ""}
exec(open(os.path.join("probes", "Game_AdvStaffRollFont_W42.py"), encoding="utf-8").read(), _h)
SCORE = _h["SCORE"]
H0, body, STD, HD = _h["H0"], _h["body"], _h["STD"], _h["HD"]
E = "        break;\n    }\n    return p;\n}\n"
LOADS = {
    "volptr": "        char c = ((const volatile char *)text)[1];\n",
    "volptr_const": "        const char c = ((const volatile char *)text)[1];\n",
    "volptr_s8": "        s8 c = ((const volatile s8 *)text)[1];\n",
}
REPL = {}
for lk, ld in LOADS.items():
    for prags in [(), ("opt_common_subs",), ("opt_propagation",), ("opt_common_subs", "opt_propagation"), ("opt_lifetimes",), ("opt_dead_assignments",)]:
        pre = "".join("#pragma %s off\n" % p for p in prags)
        post = "".join("#pragma %s reset\n" % p for p in prags)
        REPL[lk + "_" + "_".join(prags or ("none",))] = [(H0, pre + body(HD, ld + STD)), (E, E + post)]
