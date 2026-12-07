"""fn_803EF790 at optimization_level 1 under other scheduling models (wave 56, C5).

821, 823 and 860 hang mwcceppc (kill the sjiswrap processes); they are left out here."""
exec(open("probes/CRI_sfd_sj_W56C5g.py", encoding="utf-8").read())
REPL = {"base": [], "p0": mk(BODY)}
for m in ("off", "601", "603", "603e", "604", "604e", "750", "7400", "7450", "8240", "8260", "505", "509", "403", "602", "5100", "5200"):
    r = mk(BODY)
    REPL["s" + m] = [(r[0][0], r[0][1].replace("#pragma optimization_level 1\n", "#pragma optimization_level 1\n#pragma scheduling %s\n" % m).replace("#pragma optimization_level 4\n", "#pragma optimization_level 4\n#pragma scheduling reset\n"))]
