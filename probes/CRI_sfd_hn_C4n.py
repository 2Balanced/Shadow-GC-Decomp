exec(open("probes/CRI_sfd_hn_C4f.py").read())
base = [C1, C2, C3, C4, C5, C6, D]
REPL = {}
for i in range(len(base) + 1):
    l = base[:i] + [C0] + base[i:]
    REPL["pos%d" % i] = S(*l)
REPL["d_c0_end"] = S(C1, C2, C3, C4, C5, C6, D, C0)
REPL["c0_5_6_end"] = S(C1, C2, C3, C4, D, C0, C5, C6)
