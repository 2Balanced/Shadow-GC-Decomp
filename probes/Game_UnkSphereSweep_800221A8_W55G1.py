"""Wave 55 (agent G1): fn_80023B28: seg read for the cross product through a second pointer
variable (a copy of seg) that propagation off keeps apart, so its loads get value numbers of their
own; pragmas around the function only.
Results: 54 rows without a pragma or with lifetimes off, 59 dead assignments off, 145 propagation
off (651 instructions; the copy's loads are still shared with seg's), 189 CSE off."""
import itertools
SCORE = ["fn_80023B28"]
CR = "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n"
H = "extern \"C\" bool fn_80023B28("
B = "    bool flag = false;\n"
PR = {"prop": "opt_propagation", "cse": "opt_common_subs", "life": "opt_lifetimes", "dead": "opt_dead_assignments"}
_END = "/* ---- The tests ---- */"
REPL = {"cur": []}
VAR = {
    "late": [(CR, "    const RwV3d *sr = (const RwV3d *)seg;\n    CrossRw((RwV3d *)&n, sr, move);\n")],
    "top": [(B, B + "    const RwV3d *sr = (const RwV3d *)seg;\n"), (CR, "    CrossRw((RwV3d *)&n, sr, move);\n")],
    "vlate": [(CR, "    const Vec3f *sv = seg;\n    CrossRw((RwV3d *)&n, (const RwV3d *)sv, move);\n")],
}
for vn, v in VAR.items():
    for pn in [None, "prop", "cse", "life", "dead", ("prop", "life"), ("prop", "dead")]:
        ps = [] if pn is None else ([pn] if isinstance(pn, str) else list(pn))
        pre = "".join("#pragma %s %s\n" % (PR[p], "off") for p in ps)
        r = list(v)
        if ps:
            # the function is defined last-but... wrap it: pragma before its definition comment
            r.append(("/* Whether a sphere of the given radius at the origin, moved by move, touches the segment from p to",
                      pre + "/* Whether a sphere of the given radius at the origin, moved by move, touches the segment from p to"))
        REPL["%s_%s" % (vn, "+".join(ps) or "none")] = r
