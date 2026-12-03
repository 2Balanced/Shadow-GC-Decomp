"""Wave 51 (R4): fn_804842C8 head - retail keeps the frame's right.x and right.y in saved registers
(f28/f27: coloured late, so low-numbered values such as declared locals) but right.z volatile (f2)."""
SCORE = ["fn_804842C8"]
D = "    RwV3d *corner;\n\n"
R = ["    rightX = ltm->right.x * camera->viewWindow.x;\n",
     "    rightY = ltm->right.y * camera->viewWindow.x;\n",
     "    offsetX = ltm->right.x * -camera->viewOffset.x;\n",
     "    offsetY = ltm->right.y * -camera->viewOffset.x;\n"]
def v(decl_after, decls, init):
    reps = [(D, (D if decl_after else "") + decls + init + ("" if decl_after else ""))] if decl_after else []
    return reps
REPL = {}
for name, decl in (("xy", "    f32 axisX;\n    f32 axisY;\n"), ("yx", "    f32 axisY;\n    f32 axisX;\n")):
    for pos in ("top", "end"):
        reps = []
        if pos == "end":
            reps.append((D, "    RwV3d *corner;\n" + decl + "\n"))
        else:
            reps.append(("    RwV3d temp;\n", decl + "    RwV3d temp;\n"))
        for init in ("first", "mid"):
            r = list(reps)
            assign = "    axisX = ltm->right.x;\n    axisY = ltm->right.y;\n"
            if init == "first":
                r.append((R[0], assign + R[0].replace("ltm->right.x", "axisX")))
            else:
                r.append((R[0], R[0].replace("ltm->right.x", "(axisX = ltm->right.x)")))
            if init == "first":
                r.append((R[1], R[1].replace("ltm->right.y", "axisY")))
            else:
                r.append((R[1], R[1].replace("ltm->right.y", "(axisY = ltm->right.y)")))
            r.append((R[2], R[2].replace("ltm->right.x", "axisX")))
            r.append((R[3], R[3].replace("ltm->right.y", "axisY")))
            REPL["%s_%s_%s" % (name, pos, init)] = r
