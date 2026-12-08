"""Wave 58 (R4): fn_8048F1E4's depth-limited call (retail calls fn_8048DAC8; ours calls the
out-of-line static inline PalQuantLeafColour). One body for both (PalQuantLeafColour's spelling, the
one fn_8048F1E4's expansions match) with a pragma scoped to fn_8048DAC8's standalone definition."""
SCORE = ["fn_8048DAC8", "fn_8048F1E4", "fn_8048F5D0"]
import re as _re
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
DAC = _re.search(r"/\* The colour a leaf stands for\. \*/\nvoid fn_8048DAC8\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n", _s, _re.S).group(0)
PLC = _re.search(r"static inline void PalQuantLeafColour\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n", _s, _re.S).group(0)
BODY = PLC[PLC.index("{"):]
CALL = ("PalQuantLeafColour(&palette[index], &node->leaf);", "fn_8048DAC8(&palette[index], &node->leaf);")
# wave 58: fn_8048F5D0 expands the same body (PalQuantLeafColour matches there too)
CALL2 = ("PalQuantLeafColour(&palette[i], &pq->Mvol[i]);", "fn_8048DAC8(&palette[i], &pq->Mvol[i]);")
def v(pre="", post="", body=BODY):
    return [(DAC, "/* The colour a leaf stands for. */\n" + pre + "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) " + body + post),
            (PLC, ""), CALL, CALL2]
REPL = {"cur": [], "one": v()}
PR = ["optimization_level 0", "optimization_level 1", "optimization_level 2", "optimization_level 3",
      "opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off",
      "scheduling once", "scheduling off", "opt_pointer_analysis on", "peephole off", "optimize_for_size on",
      "opt_unroll_loops on", "global_optimizer off", "opt_dead_code off", "opt_loop_invariants off",
      "opt_strength_reduction off", "opt_vectorize_loops on"]
for i, p in enumerate(PR):
    REPL["p%d" % i] = v("#pragma push\n#pragma %s\n" % p, "#pragma pop\n")
import itertools as _it, os as _os
if _os.environ.get("W58R4B") == "2":
    REPL = {}
    for i, j in _it.combinations(range(len(PR)), 2):
        if PR[i].startswith("optimization_level") and PR[j].startswith("optimization_level"):
            continue
        REPL["q%d_%d" % (i, j)] = v("#pragma push\n#pragma %s\n#pragma %s\n" % (PR[i], PR[j]), "#pragma pop\n")
