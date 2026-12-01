"""Wave 47 (r3): fn_8047AC10: the count getter (W47 'size') or the offset/round helpers (W47c
'off+round') with one or two optimizer pragmas around the function."""
import itertools, importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
def _load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(_d, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = _load("RenderWare_RtFSystDVD_W47e")
PR = ["opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off",
      "opt_propagation off", "opt_strength_reduction off", "opt_dead_code off", "opt_pointer_analysis on", "scheduling off", "peephole off"]
BASES = {"size": E.REPL["size"], "offround": E.REPL["off+round"], "size_round": E.REPL["size+round"]}
END = "    return size - remaining;\n}\n"
REPL = {}
for bk, b in BASES.items():
    for n in (1, 2):
        for combo in itertools.combinations(range(len(PR)), n):
            pre = "".join("#pragma %s\n" % PR[i] for i in combo)
            r = [(x, y.replace(E.ANCH, "#pragma push\n" + pre + E.ANCH) if x == E.ANCH else y) for x, y in b]
            r.append((END, END + "#pragma pop\n"))
            REPL["%s_%s" % (bk, "_".join(str(i) for i in combo))] = r
