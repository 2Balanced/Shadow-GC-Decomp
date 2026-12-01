"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes: scheduling pragmas around the function."""
import importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("j", os.path.join(_d, "RenderWare_RtFSystDVD_W47j.py")); J = importlib.util.module_from_spec(s); s.loader.exec_module(J)
BASE = J.REPL["s32_bytes"]
END = "    return size - remaining;\n}\n"
REPL = {}
for k, p in (("off", "scheduling off"), ("601", "scheduling 601"), ("603", "scheduling 603"), ("604", "scheduling 604"), ("750", "scheduling 750"), ("7400", "scheduling 7400"), ("gek", "scheduling Gekko"), ("ppc", "peephole off"), ("cprop", "opt_propagation off"), ("cse", "opt_common_subs off"), ("dead", "opt_dead_assignments off"), ("life", "opt_lifetimes off")):
    r = []
    for a, b in BASE:
        if a == J.ANCH:
            b = b.replace(J.ANCH, "#pragma push\n#pragma %s\n" % p + J.ANCH)
        r.append((a, b))
    r.append((END, END + "#pragma pop\n"))
    REPL[k] = r
