SCORE = ["fn_803EDD18"]
src = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("s32 fn_803EDD18(SfdAdxHn *hn) {")
i1 = src.index("\n}\n", i0) + 3
F = src[i0:i1]
O = "    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
O1 = "    work->adxt = adxt;\n    work->sj = sj;\n    hn->cb = &hn->cbtab;\n"
PR = {"pl": ["opt_propagation off", "opt_lifetimes off"], "p": ["opt_propagation off"], "l": ["opt_lifetimes off"], "pld": ["opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off"], "plc": ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off"]}
REPL = {"base": []}
for k, ps in PR.items():
    pre = "".join("#pragma %s\n" % p for p in ps)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    REPL[k] = [(F, pre + F + post)]
    REPL[k + "o"] = [(F, pre + F.replace(O, O1) + post)]
