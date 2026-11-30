"""Wave 44 (agent w1), RenderWare/RpPTankGameCube. fn_80448850 before tools/shapesearch.py found the declaration order: call results through `void
*` temporaries and the data flags as a converted copy; no variant improved it.

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpPTankGameCube.c", newline="").read().replace("\r\n", "\n")
REPL = {}
SCORE = []


def _section(name, text):
    ns = {"SRC": SRC, "itertools": itertools}
    try:
        exec(text, ns)
    except Exception:  # the section's anchors are no longer in the source
        return
    for key, pairs in ns.get("V", {}).items():
        REPL[name + "_" + key] = pairs
    for sym in ns.get("SYMS", []):
        if sym not in SCORE:
            SCORE.append(sym)


_section('p1', r'''
import itertools
SYMS = ["fn_80448850"]
SIG = "u32 fn_80448850(R2Atomic *atomic, s32 maxParticles, u32 unused, u32 dataFlags) {\n"
SIGV = "u32 fn_80448850(void *object, s32 maxParticles, u32 unused, u32 dataFlags) {\n    R2Atomic *atomic = (R2Atomic *)object;\n"
X = {
 "d": ("    desc = fn_8046301C();\n", "    { void *t = fn_8046301C(); desc = (R2VertexDesc *)t; }\n"),
 "g": ("    geometry = fn_80458D24(1.0f);\n", "    { void *t = fn_80458D24(1.0f); geometry = (R2Geometry *)t; }\n"),
 "m": ("    material = fn_8045B13C();\n", "    { void *t = fn_8045B13C(); material = (R2Material *)t; }\n"),
 "h": ("    header = fn_8045BF30(sizeof(R2MeshHeader) + sizeof(R2Mesh));\n", "    { void *t = fn_8045BF30(sizeof(R2MeshHeader) + sizeof(R2Mesh)); header = (R2MeshHeader *)t; }\n"),
 "a": ("    atomic = fn_80456F0C(atomic, geometry, 0);\n", "    { void *t = fn_80456F0C(atomic, geometry, 0); atomic = (R2Atomic *)t; }\n"),
}
V = {}
for sv in (0, 1):
    for n in range(0, 6):
        for combo in itertools.combinations("dgmha", n):
            r = [X[c] for c in combo]
            if sv:
                r.append((SIG, SIGV))
            V[("v_" if sv else "p_") + "".join(combo)] = r
''')

_section('p2', r'''
import itertools
SYMS = ["fn_80448850"]
SIG = "u32 fn_80448850(R2Atomic *atomic, s32 maxParticles, u32 unused, u32 dataFlags) {\n"
D0 = "    desc = fn_8046301C();\n    geometryFlags = 0x2;\n    fn_80462F7C(desc, 4, 0);\n"
DECL = "    u32 geometryFlags;\n\n"
V = {}
for pt in ["s32", "int", "void *", "u8 *", "u16", "u8"]:
    for lt in ["u32", "s32"]:
        sig = SIG.replace("u32 dataFlags", pt + " dataFlagsIn")
        for pos, d0 in [
            ("a", "    dataFlags = (%s)dataFlagsIn;\n" % lt + D0),
            ("b", "    desc = fn_8046301C();\n    dataFlags = (%s)dataFlagsIn;\n    geometryFlags = 0x2;\n    fn_80462F7C(desc, 4, 0);\n" % lt),
            ("c", "    desc = fn_8046301C();\n    geometryFlags = 0x2;\n    dataFlags = (%s)dataFlagsIn;\n    fn_80462F7C(desc, 4, 0);\n" % lt),
            ("d", "    desc = fn_8046301C();\n    geometryFlags = 0x2;\n    fn_80462F7C(desc, 4, 0);\n    dataFlags = (%s)dataFlagsIn;\n" % lt),
        ]:
            for dp, decl in [("l", "    u32 geometryFlags;\n    %s dataFlags;\n\n" % lt), ("f", "    %s dataFlags;\n    u32 geometryFlags;\n\n" % lt)]:
                V["%s_%s_%s%s" % (pt.replace(" *", "p"), lt, pos, dp)] = [(SIG, sig), (DECL, decl), (D0, d0)]
''')
