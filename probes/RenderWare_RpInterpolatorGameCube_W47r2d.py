"""Wave 47 (r2): fn_80464814 - the positions' gqr as a second web of its variable (alloctrace: only
split webs had the lookup's temporary coalesced into them)."""
SCORE = ["fn_80464814"]
S1 = "    start = &targets[interpolator->startMorphTarget];\n    end = &targets[interpolator->endMorphTarget];\n"
REPL = {
 "s": [(S1, "    gqr = interpolator->startMorphTarget;\n    start = &targets[gqr];\n    end = &targets[interpolator->endMorphTarget];\n")],
 "e": [(S1, "    start = &targets[interpolator->startMorphTarget];\n    gqr = interpolator->endMorphTarget;\n    end = &targets[gqr];\n")],
 "se": [(S1, "    gqr = interpolator->startMorphTarget;\n    start = &targets[gqr];\n    gqr = interpolator->endMorphTarget;\n    end = &targets[gqr];\n")],
 "t": [(S1, "    gqr = (u32)geometry->morphTarget;\n    start = &((RpMorphTarget *)gqr)[interpolator->startMorphTarget];\n    end = &targets[interpolator->endMorphTarget];\n")],
 "o": [("    out = header->arrays[0].data;\n    targets", "    gqr = (u32)header->arrays[0].data;\n    out = (void *)gqr;\n    targets")],
}
import itertools
DECLS = """    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
    void *out;
    RxGCVertexDesc *desc;
    u32 gqr;
    RpMorphTarget *targets;
"""
D = {"z": "    u32 size;\n", "s": "    RpMorphTarget *start;\n", "e": "    RpMorphTarget *end;\n", "x": "    u32 extra;\n",
     "o": "    void *out;\n", "d": "    RxGCVertexDesc *desc;\n", "g": "    u32 gqr;\n", "t": "    RpMorphTarget *targets;\n"}
REUSE = {k: REPL[k] for k in ("s", "t")}
REPL = {}
for rk, rr in REUSE.items():
    for p in itertools.permutations("odgtz"):
        decl = "    RpMorphTarget *start;\n    RpMorphTarget *end;\n    u32 extra;\n    f32 scale;\n" + "".join(D[c] for c in p)
        REPL[rk + "_" + "".join(p)] = rr + [(DECLS, decl)]
REPL = {}
for rk, rr in REUSE.items():
    for p in itertools.permutations("odgt"):
        for zk, top in (("Z", "    u32 size;\n    RpMorphTarget *start;\n    RpMorphTarget *end;\n    u32 extra;\n    f32 scale;\n"),
                        ("Y", "    RpMorphTarget *start;\n    RpMorphTarget *end;\n    u32 size;\n    u32 extra;\n    f32 scale;\n"),
                        ("X", "    RpMorphTarget *start;\n    u32 size;\n    RpMorphTarget *end;\n    u32 extra;\n    f32 scale;\n")):
            REPL[rk + zk + "_" + "".join(p)] = rr + [(DECLS, top + "".join(D[c] for c in p))]
