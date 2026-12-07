"""Wave 53 (R5): fn_8046E3E0 - order of numStrips++ and the vertex count's +2: pragmas x spellings."""
import itertools
SCORE = ["fn_8046E3E0"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,\n                 u8 *out) {")
b = src.index("\n}\n", a) + 3
E = "        numVertices += run + 2; \\\n        run = 0;                \\\n        numStrips++;            \\\n"
assert E in src
SP = {
 "cur": E,
 "pre": "        numVertices += run + 2; \\\n        run = 0;                \\\n        ++numStrips;            \\\n",
 "pe1": "        numVertices += run + 2; \\\n        run = 0;                \\\n        numStrips += 1;         \\\n",
 "ex": "        numVertices = numVertices + run + 2; \\\n        run = 0;                \\\n        numStrips++;            \\\n",
 "ex2": "        numVertices = run + numVertices + 2; \\\n        run = 0;                \\\n        numStrips++;            \\\n",
 "tw": "        numVertices += 2;       \\\n        numVertices += run;     \\\n        run = 0;                \\\n        numStrips++;            \\\n",
}
PR = [None, "opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction"]
REPL = {}
for k, pr in itertools.product(SP, PR):
    s = src.replace(E, SP[k])
    if pr:
        a = s.index("void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split")
        b = s.index("\n}\n", a) + 3
        s = s[:a] + "#pragma %s off\n" % pr + s[a:b] + "#pragma %s reset\n" % pr + s[b:]
    REPL["%s_%s" % (k, pr)] = [(src, s)]
