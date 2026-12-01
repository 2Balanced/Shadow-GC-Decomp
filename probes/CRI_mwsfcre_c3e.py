NL = chr(10)
HA = """    switch (ftype) {
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }"""
def sw(cases):
    out = "    switch (ftype) {" + NL
    for labels, body in cases:
        out += "".join("    %s:" % l + NL for l in labels) + "".join("        %s" % b + NL for b in body)
    return out + "    }"
V = {
 "s1": [(["case 0", "case 1", "case 4"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s2": [(["case 1", "case 4"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s3": [(["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 4"], ["ret = 1;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s4": [(["case 1"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 4"], ["ret = 1;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s5": [(["case 0"], ["ret = 1;", "break;"]), (["case 1"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 4"], ["ret = 1;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s6": [(["case 1"], ["ret = 1;", "break;"]), (["case 2"], ["ret = 0;", "break;"]), (["case 3"], ["ret = 0;", "break;"]), (["case 4"], ["ret = 1;", "break;"]), (["default"], ["ret = 1;", "break;"])],
 "s7": [(["case 0", "case 1"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 4"], ["ret = 1;", "break;"]), (["default"], ["ret = 1;", "break;"])],
}
REPL = {k: [(HA, sw(v))] for k, v in V.items()}
SCORE = ["fn_8040543C"]
V = {
 "u1": [(["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 4", "default"], ["ret = 1;", "break;"])],
 "u2": [(["case 2", "case 3"], ["ret = 0;", "break;"]), (["default", "case 4"], ["ret = 1;", "break;"])],
 "u3": [(["case 4", "default"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"])],
 "u4": [(["case 1", "case 4", "default"], ["ret = 1;", "break;"]), (["case 2", "case 3"], ["ret = 0;", "break;"])],
 "u5": [(["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 1", "case 4", "default"], ["ret = 1;", "break;"])],
 "u6": [(["case 2", "case 3"], ["ret = 0;", "break;"]), (["case 0", "case 4", "default"], ["ret = 1;", "break;"])],
}
REPL = {k: [(HA, sw(v))] for k, v in V.items()}
HAF = """static inline Sint32 mwsfcre_HasAudio(Sint32 ftype) {
    Sint32 ret;
""" + HA + """
    return ret;
}"""
def fn(body):
    return "static inline Sint32 mwsfcre_HasAudio(Sint32 ftype) {" + NL + body + NL + "}"
W = {
 "w1": """    switch (ftype) {
    case 2:
    case 3:
        return 0;
    case 4:
    default:
        return 1;
    }""",
 "w2": """    Sint32 ret = 1;
    switch (ftype) {
    case 2:
    case 3:
        ret = 0;
        break;
    case 4:
    default:
        break;
    }
    return ret;""",
 "w3": """    switch (ftype) {
    case 2:
    case 3:
        return 0;
    case 4:
    default:
        break;
    }
    return 1;""",
 "w4": """    Sint32 ret;
    switch (ftype) {
    case 2:
    case 3:
        ret = 0;
        break;
    case 4:
    default:
        ret = 1;
    }
    return ret;""",
 "w5": """    Sint32 ret;
    switch (ftype) {
    case 4:
    default:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    }
    return ret;""",
}
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
W = {
 "x1": """    Sint32 ret;
    switch (ftype) {
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;""",
 "x2": """    switch (ftype) {
    case 4:
        return 1;
    case 2:
    case 3:
        return 0;
    default:
        return 1;
    }""",
 "x3": """    Sint32 ret;
    switch (ftype) {
    case 1:
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;""",
}
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
W = {
 "y1": """    switch (ftype) {
    case 4:
        break;
    case 2:
    case 3:
        return 0;
    default:
        break;
    }
    return 1;""",
 "y2": """    Sint32 ret;
    switch (ftype) {
    case 4:
        break;
    case 2:
    case 3:
        ret = 0;
        return ret;
    default:
        break;
    }
    ret = 1;
    return ret;""",
 "y3": """    switch (ftype) {
    case 4:
        break;
    case 2:
    case 3:
        return 0;
    }
    return 1;""",
 "y4": """    switch (ftype) {
    case 1:
    case 4:
        break;
    case 2:
    case 3:
        return 0;
    default:
        break;
    }
    return 1;""",
}
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
W = {
 "z1": """    Sint32 ret = 1;
    switch (ftype) {
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;""",
 "z2": """    Sint32 ret = 1;
    switch (ftype) {
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    }
    return ret;""",
 "z3": """    Sint32 ret;
    switch (ftype) {
    case 0:
    case 1:
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;""",
 "z4": """    Sint32 ret = 0;
    switch (ftype) {
    case 4:
        ret = 1;
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    default:
        ret = 1;
        break;
    }
    return ret;""",
 "z5": """    Sint32 ret = 1;
    switch (ftype) {
    case 2:
    case 3:
        ret = 0;
        break;
    case 4:
        ret = 1;
        break;
    }
    return ret;""",
 "z6": """    Sint32 ret = 1;
    switch (ftype) {
    case 4:
        break;
    case 2:
    case 3:
        ret = 0;
        break;
    }
    return ret;""",
}
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
import itertools
W = {}
inits = {"n": "    Sint32 ret;", "z": "    Sint32 ret = 0;", "o": "    Sint32 ret = 1;"}
A = ("    case 2:" + NL + "    case 3:" + NL + "        ret = 0;" + NL + "        break;")
Bs = {"b1": "    case 4:" + NL + "        ret = 1;" + NL + "        break;", "b0": "    case 4:" + NL + "        break;"}
Cs = {"c1": "    default:" + NL + "        ret = 1;" + NL + "        break;", "c0": "    default:" + NL + "        break;", "cx": None}
k = 0
for ik, iv in inits.items():
    for bk, bv in Bs.items():
        for ck, cv in Cs.items():
            blocks = [A, bv] + ([cv] if cv else [])
            for perm in itertools.permutations(blocks):
                body = iv + NL + "    switch (ftype) {" + NL + NL.join(perm) + NL + "    }" + NL + "    return ret;"
                W["p%03d" % k] = body
                k += 1
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
Z1 = W["p000"]
ANCH = "void *fn_8040543C(MwPly *ply, MwsfdCrePrm *cprm) {"
REPL = {}
for pk, pv in {"sz": "optimize_for_size on", "pe": "peephole on", "ox": "opt_dead_code on"}.items():
    REPL["q" + pk] = [(HAF, fn(Z1)), (ANCH, "#pragma " + pv + NL + ANCH)]
W = {}
k = 0
opts = ["absent", "withdef", "own1", "own0"]
for o0 in opts:
  for o1 in opts:
    for o4 in opts:
      for order in ("Afirst", "Alast"):
        labels_def = []
        own = []
        for val, o in ((0, o0), (1, o1), (4, o4)):
            if o == "withdef": labels_def.append("    case %d:" % val)
            elif o == "own1": own.append("    case %d:" % val + NL + "        ret = 1;" + NL + "        break;")
            elif o == "own0": own.append("    case %d:" % val + NL + "        break;")
        D = NL.join(labels_def + ["    default:", "        ret = 1;", "        break;"])
        blocks = ([A] + own + [D]) if order == "Afirst" else (own + [D, A])
        body = "    Sint32 ret;" + NL + "    switch (ftype) {" + NL + NL.join(blocks) + NL + "    }" + NL + "    return ret;"
        W["r%03d" % k] = body
        k += 1
REPL = {k: [(HAF, fn(v))] for k, v in W.items()}
