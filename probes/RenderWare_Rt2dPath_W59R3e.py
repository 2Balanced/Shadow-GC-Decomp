"""Wave 59 (R3): fn_804754F4's halving sums as webs of reused variables, chosen by the colouring
constraints retail's registers put on our graph (build/t/ana.py): every y sum and the x sums but
right[1].x's and left[3].x's in a variable, left[2].x before left[2].y."""
SCORE = ["fn_804754F4"]
OLD = """            left[1].x = 0.5f * (x0 + x1);
            mid.x = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + p[2].y);
            right[2].x = 0.5f * (p[3].x + p[2].x);
            right[2].y = 0.5f * (p[3].y + p[2].y);
            left[2].y = 0.5f * (left[1].y + mid.y);
            left[2].x = 0.5f * (left[1].x + mid.x);
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * (right[2].y + mid.y);
            left[3].x = 0.5f * (left[2].x + right[1].x);
            left[3].y = 0.5f * (left[2].y + right[1].y);
"""
ST = [("left[1].x", "x0 + x1"), ("mid.x", "x1 + p[2].x"), ("left[1].y", "y0 + y1"), ("mid.y", "y1 + p[2].y"),
      ("right[2].x", "p[3].x + p[2].x"), ("right[2].y", "p[3].y + p[2].y"), ("left[2].y", "left[1].y + mid.y"),
      ("left[2].x", "left[1].x + mid.x"), ("right[1].x", "right[2].x + mid.x"), ("right[1].y", "right[2].y + mid.y"),
      ("left[3].x", "left[2].x + right[1].x"), ("left[3].y", "left[2].y + right[1].y")]


def make(vx, vy, direct=(), order=None):
    out = []
    sts = ST if order is None else [ST[i] for i in order]
    for dst, e in sts:
        v = vx if dst.endswith(".x") else vy
        if dst in direct or v is None:
            out.append("            %s = 0.5f * (%s);\n" % (dst, e))
        else:
            out.append("            %s = %s;\n            %s = 0.5f * %s;\n" % (v, e, dst, v))
    return "".join(out)


SW = [0, 1, 2, 3, 4, 5, 7, 6, 8, 9, 10, 11]   # left[2].x before left[2].y
REPL = {}
for vx, vy in (("ax", "ay"), ("bx", "by"), ("dot", "blen"), ("blen", "dot")):
    for dname, direct in (("none", ()), ("r1x_l3x", ("right[1].x", "left[3].x")), ("r1x", ("right[1].x",))):
        for oname, order in (("cur", None), ("sw", SW)):
            REPL["%s%s_%s_%s" % (vx, vy, dname, oname)] = [(OLD, make(vx, vy, direct, order))]
# A dead assignment after the last sum (kept to the allocator by opt_dead_assignments off): the
# last web of the variable is then not the variable's final value, and the allocator deletes the
# assignment in the halving block, which schedules the block again after allocation.
FN = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
END = "            fn_804754F4(sub, right, depth);\n        }\n    }\n}\n"
L3Y = "            left[3].y = 0.5f * ay;\n"
L3YD = "            left[3].y = 0.5f * (left[2].y + right[1].y);\n"
for base in ("axay_r1x_l3x_sw", "axay_r1x_cur", "axay_none_sw", "axay_none_cur", "axay_r1x_l3x_cur", "axay_r1x_sw"):
    for dname, dead in (("y0", "            ay = 0.0f;\n"), ("x0y0", "            ax = 0.0f;\n            ay = 0.0f;\n"),
                        ("yx", "            ay = ax;\n")):
        for where in ("after", "end"):
            pairs = list(REPL[base])
            pairs.append((FN, "#pragma opt_dead_assignments off\n" + FN))
            pairs.append((END, END + "#pragma opt_dead_assignments reset\n"))
            if where == "after":
                pairs.append(("            right[0] = left[3];\n", dead + "            right[0] = left[3];\n"))
            else:
                pairs.append(("            fn_804754F4(sub, right, depth);\n", "            fn_804754F4(sub, right, depth);\n" + dead))
            REPL["%s_D%s_%s" % (base, dname, where)] = pairs
# The trigger: an integer dead assignment in the halving block (its node is a general register, so
# the float colouring stays) that the allocator deletes, so the block is scheduled again.
B = "axay_r1x_l3x_sw_Dy0_end"
SPOTS = {
    "top": ("            RwV2d mid;\n\n", "            RwV2d mid;\n\n%s"),
    "mid": ("            left[2].x = 0.5f * ax;\n", "            left[2].x = 0.5f * ax;\n%s"),
    "l3": ("            right[0] = left[3];\n", "%s            right[0] = left[3];\n"),
    "call": ("            fn_804754F4(sub, left, depth);\n", "%s            fn_804754F4(sub, left, depth);\n"),
}
for vname, stmt in (("flat", "            flat = 0;\n"), ("stop", "            stop = 0;\n"), ("flat1", "            flat = 1;\n")):
    for sname, (old, new) in SPOTS.items():
        REPL["T_%s_%s" % (vname, sname)] = list(REPL[B]) + [(old, new % stmt)]
# The trigger as a float dead assignment in the halving block (just before the first call), with
# and without the one after the second call.
B0 = "axay_r1x_l3x_sw"
CALL = "            fn_804754F4(sub, left, depth);\n"
for vname, stmt in (("ay0", "            ay = 0.0f;\n"), ("ax0", "            ax = 0.0f;\n"), ("ayax", "            ay = ax;\n"),
                    ("axay", "            ax = ay;\n"), ("dot0", "            dot = 0.0f;\n"), ("blen0", "            blen = 0.0f;\n"),
                    ("x00", "            x0 = 0.0f;\n"), ("tol0", "            tolerance = 0.0f;\n")):
    for keep_end in (True, False):
        pairs = list(REPL["%s_Dy0_end" % B0]) if keep_end else list(REPL["%s_Dy0_end" % B0][:-1])
        pairs.append((CALL, stmt + CALL))
        REPL["U_%s_%s" % (vname, "end" if keep_end else "noend")] = pairs
# Integer/pointer dead assignments in the halving block as the trigger.
BB = "axay_r1x_l3x_sw_Dy0_end"
R3 = "            right[3] = p[3];\n"
for vname, stmt in (("p0", "            p = 0;\n"), ("pleft", "            p = left;\n"), ("pright", "            p = right;\n"),
                    ("depth", "            depth = depth;\n"), ("stop1", "            stop = 1;\n"), ("flatd", "            flat = depth;\n")):
    for sname, (old, new) in (("call", (CALL, "%s" + CALL)), ("r3", (R3, R3 + "%s"))):
        REPL["P_%s_%s" % (vname, sname)] = list(REPL[BB]) + [(old, new % stmt)]
# Float dead assignments of values already in registers (no load), as the trigger.
BB0 = "axay_r1x_l3x_sw"
for vname, stmt in (("half", "            ay = 0.5f;\n"), ("l3y", "            ay = left[3].y;\n"), ("l2y", "            ay = left[2].y;\n"),
                    ("r1y", "            ay = right[1].y;\n"), ("neg", "            ay = -ay;\n"), ("sq", "            ay = ay * ay;\n"),
                    ("l3x", "            ax = left[3].x;\n"), ("axhalf", "            ax = 0.5f;\n")):
    for sname, (old, new) in (("call", (CALL, "%s" + CALL)), ("r3", (R3, R3 + "%s")), ("l0", ("            left[0] = p[0];\n", "%s            left[0] = p[0];\n"))):
        REPL["Q_%s_%s" % (vname, sname)] = list(REPL[BB0 + "_Dy0_end"]) + [(old, new % stmt)]
