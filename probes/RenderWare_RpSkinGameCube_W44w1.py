"""Wave 44 (agent w1), RenderWare/RpSkinGameCube. fn_8044DA3C (k1: `return object` is zero rows) and fn_80451BCC (k2: the mesh loop's
declarations, 5 rows at best).

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpSkinGameCube.c", newline="").read().replace("\r\n", "\n")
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


_section('k1', r'''
SYMS = ["fn_8044DA3C"]
SIG = "R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {\n"
A = "    R2Atomic *atomic = object;\n"
TAILOLD = "                    SKIN_ATOMIC(atomic)->hierarchy);\n    }\n    return atomic;\n}"
V = {
 "retobj": [(TAILOLD, TAILOLD.replace("return atomic;", "return object;"))],
 "retobj_cast": [(TAILOLD, TAILOLD.replace("return atomic;", "return (R2Atomic *)object;"))],
 "cast": [(A, "    R2Atomic *atomic = (R2Atomic *)object;\n")],
 "late": [(A, "    R2Atomic *atomic;\n"), ("    geometry = atomic->geometry;\n    skin = SKIN_OF(geometry);", "    atomic = (R2Atomic *)object;\n    geometry = atomic->geometry;\n    skin = SKIN_OF(geometry);")],
 "geo_obj": [("    geometry = atomic->geometry;\n    skin = SKIN_OF(geometry);", "    geometry = ((R2Atomic *)object)->geometry;\n    skin = SKIN_OF(geometry);")],
 "u8p": [(SIG, "R2Atomic *fn_8044DA3C(u8 *object, R2ResEntry **repEntry) {\n"), (A, "    R2Atomic *atomic = (R2Atomic *)object;\n")],
 "param_atomic": [(SIG, "R2Atomic *fn_8044DA3C(R2Atomic *atomic, R2ResEntry **repEntry) {\n"), (A, "")],
 "param_atomic_obj": [(SIG, "R2Atomic *fn_8044DA3C(R2Atomic *atomicIn, R2ResEntry **repEntry) {\n"), (A, "    void *object = atomicIn;\n    R2Atomic *atomic = (R2Atomic *)object;\n")],
}
''')

_section('k2', r'''
SYMS = ["fn_80451BCC"]
a = SRC.index("R2Atomic *fn_80451BCC(R2Atomic *atomic, R2GxNodeData *node) {\n    R2DisplayList *list;")
D = "        R2Mesh *mesh = (R2Mesh *)(meshHeader + 1);\n        s32 remaining = meshHeader->numMeshes;\n"
assert D in SRC[a:]
M = "(R2Mesh *)(meshHeader + 1)"
R = "meshHeader->numMeshes"
V = {
 "swap": [(D, "        s32 remaining = %s;\n        R2Mesh *mesh = %s;\n" % (R, M))],
 "split_mr": [(D, "        R2Mesh *mesh;\n        s32 remaining;\n\n        remaining = %s;\n        mesh = %s;\n" % (R, M))],
 "split_rm": [(D, "        s32 remaining;\n        R2Mesh *mesh;\n\n        remaining = %s;\n        mesh = %s;\n" % (R, M))],
 "split_rm2": [(D, "        s32 remaining;\n        R2Mesh *mesh;\n\n        mesh = %s;\n        remaining = %s;\n" % (M, R))],
 "split_mr2": [(D, "        R2Mesh *mesh;\n        s32 remaining;\n\n        mesh = %s;\n        remaining = %s;\n" % (M, R))],
}
''')
