"""Wave 55 (agent G3): fn_8043CA7C on W55G3d's ofaL under opt_propagation off (r kept apart from
region), bytes 5/6/7 and the sample index through r or the parameter."""
import itertools
SCORE = ["fn_8043CA7C"]
exec(open("probes/Game_gcaxSndVoice_W55G3d.py", encoding="utf-8").read().split("REPL = {}")[0])
BASE = [(OLD, SPLIT), (OLDC0, NL.join(line(v, f, "ofaL") for v, f in FIELDS.items()))]
PR = [("#pragma opt_common_subs off" + NL + "void fn_8043CA7C(", "#pragma opt_common_subs off" + NL + "#pragma opt_propagation off" + NL + "void fn_8043CA7C("),
      ("#pragma opt_common_subs reset" + NL + NL + "/* Counts", "#pragma opt_propagation reset" + NL + "#pragma opt_common_subs reset" + NL + NL + "/* Counts")]
C5 = "    curve = first + r[5] * 0x80;"
V6 = "    if (velocity < r[6]) {" + NL + "        velocity = r[6];"
IX = "    sample += *(u32 *)region * sizeof(GcaxSample);"
P = {"r": "r", "g": "((u8 *)region)"}
REPL = {"ofaL": BASE, "prop": BASE + PR}
for a, b in itertools.product("rg", repeat=2):
    for ix in ("g", "r"):
        rep = BASE + PR + [(C5, C5.replace("r[5]", P[a] + "[5]")), (V6, V6.replace("r[6]", P[b] + "[6]"))]
        if ix == "r":
            rep.append((IX, IX.replace("*(u32 *)region", "*(u32 *)r")))
        REPL["p" + a + b + ix] = rep
