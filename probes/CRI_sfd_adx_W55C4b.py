SCORE = ["fn_803EDD18"]
# Wave 55 (C4): the SJ store moved below the argument copy of fn_803C20F0 under opt_propagation off,
# so that the SJ's own value is live where r3 is written (retail `mr. r4,r3`).
src = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("s32 fn_803EDD18(SfdAdxHn *hn) {")
i1 = src.index("\n}\n", i0) + 3
F = src[i0:i1]
LINES = ["    work->adxt = adxt;\n", "    hn->cb = &hn->cbtab;\n", "    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;\n",
 "    hn->cbtab.fn[0] = fn_803EEB38;\n", "    hn->cbtab.fn[1] = fn_803EEB10;\n", "    hn->cbtab.fn[2] = fn_803EEAE8;\n",
 "    hn->cbtab.fn[3] = fn_803EEAC0;\n", "    hn->cbtab.fn[4] = fn_803EEA04;\n"]
SJ = "    work->sj = sj;\n"
OLD = LINES[0] + LINES[1] + SJ + "".join(LINES[2:]) + "    fn_803C20F0(adxt);\n"
PR = {"p": ["opt_propagation off"], "pl": ["opt_propagation off", "opt_lifetimes off"],
      "pc": ["opt_propagation off", "opt_common_subs off"], "l": ["opt_lifetimes off"]}
REPL = {"base": []}
for pk, ps in PR.items():
    pre = "".join("#pragma %s\n" % p for p in ps)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
    for pos in (1, 2, 8):
        L = list(LINES)
        L.insert(pos, SJ)
        G = F.replace(OLD, "".join(L) + "    fn_803C20F0(adxt);\n")
        REPL["%s_s%d" % (pk, pos)] = [(F, pre + G + post)]
