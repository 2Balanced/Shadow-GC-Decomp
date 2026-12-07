"""Wave 55 (C3): fn_803BA638 under opt_lifetimes off (t kept one node, so blk - 1 is copied as retail does)."""
SCORE = ["fn_803BA638"]
P0 = "#pragma opt_common_subs off\nvoid fn_803BA638(ADXB adxb) {\n"
E0 = "#pragma opt_common_subs reset\n"
T0 = "    pad = t = blk - 1;\n    t += f70;\n    nfill = t / blk;\n    pad -= t % blk;\n"
TS = {"0": T0,
      "a": "    t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n",
      "b": "    t = blk - 1;\n    t += f70;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n",
      "c": "    pad = t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad -= t % blk;\n"}
PR = {"L": ["opt_lifetimes"], "LC": ["opt_lifetimes", "opt_common_subs"], "C": ["opt_common_subs"]}
REPL = {}
for tk, tv in TS.items():
    for pk, ps in PR.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL[pk + tk] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (T0, tv)]
NR0 = "    nrest = (total - pos - 1 + blk) / blk;\n"
NRS = {"n0": NR0, "n1": "    nrest = (blk + (total - pos - 1)) / blk;\n", "n2": "    x2 = total - pos - 1;\n    nrest = (blk + x2) / blk;\n"}
TX = {"x": "    t = blk - 1;\n    x = t;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = x - t % blk;\n",
      "y": "    x = t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = x - t % blk;\n",
      "z": "    t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n"}
PR2 = {"L": ["opt_lifetimes"], "LC": ["opt_lifetimes", "opt_common_subs"], "LD": ["opt_lifetimes", "opt_dead_assignments"], "LCD": ["opt_lifetimes", "opt_common_subs", "opt_dead_assignments"], "LP": ["opt_lifetimes", "opt_propagation"]}
DECL0 = "    s32 m;\n\n"
for tk, tv in TX.items():
    for nk, nv in NRS.items():
        for pk, ps in PR2.items():
            a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
            REPL["%s_%s_%s" % (pk, tk, nk)] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (T0, tv), (NR0, nv), (DECL0, "    s32 m;\n    s32 x;\n    s32 x2;\n\n")]
NRS2 = {"n3": "    {\n        s32 d = total - pos - 1;\n        nrest = (blk + d) / blk;\n    }\n",
        "n4": "    {\n        s32 d = total - pos;\n        d -= 1;\n        nrest = (blk + d) / blk;\n    }\n",
        "n5": "    x2 = total - pos;\n    x2 -= 1;\n    nrest = (blk + x2) / blk;\n",
        "n6": "    nrest = total - pos - 1;\n    nrest = (blk + nrest) / blk;\n",
        "n7": "    nrest = total - pos - 1;\n    nrest += blk;\n    nrest /= blk;\n"}
for nk, nv in NRS2.items():
    for pk, ps in {"LC": ["opt_lifetimes", "opt_common_subs"], "LCD": ["opt_lifetimes", "opt_common_subs", "opt_dead_assignments"], "LCP": ["opt_lifetimes", "opt_common_subs", "opt_propagation"]}.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL["%s_x_%s" % (pk, nk)] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (T0, TX["x"]), (NR0, nv), (DECL0, "    s32 m;\n    s32 x;\n    s32 x2;\n\n")]
NRS3 = {"r1": "    nrest = (total - pos + (blk - 1)) / blk;\n", "r2": "    nrest = ((total - pos) + (blk - 1)) / blk;\n", "r3": "    nrest = (blk - 1 + (total - pos)) / blk;\n"}
for nk, nv in NRS3.items():
    for tk in ["x", "y", "z"]:
        for pk, ps in {"C": ["opt_common_subs"], "LC": ["opt_lifetimes", "opt_common_subs"], "L": ["opt_lifetimes"], "N": []}.items():
            a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
            REPL["%s_%s_%s" % (pk, tk, nk)] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (T0, TX[tk]), (NR0, nv), (DECL0, "    s32 m;\n    s32 x;\n    s32 x2;\n\n")]
    for pk, ps in {"C": ["opt_common_subs"], "N": []}.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL["%s_0_%s" % (pk, nk)] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (NR0, nv)]
for nk in ["n3", "n5", "n6"]:
    nv = NRS2[nk]
    for pk, ps in {"CPD": ["opt_common_subs", "opt_propagation", "opt_dead_assignments"], "CP": ["opt_common_subs", "opt_propagation"], "LCPD": ["opt_lifetimes", "opt_common_subs", "opt_propagation", "opt_dead_assignments"], "CPDR": ["opt_common_subs", "opt_propagation", "opt_dead_assignments", "opt_strength_reduction"]}.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL["%s_x_%s" % (pk, nk)] = [(P0, a + "void fn_803BA638(ADXB adxb) {\n"), (E0, b), (T0, TX["x"]), (NR0, nv), (DECL0, "    s32 m;\n    s32 x;\n    s32 x2;\n\n")]
