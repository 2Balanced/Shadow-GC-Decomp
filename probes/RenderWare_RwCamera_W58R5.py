"""Wave 58 (R5): fn_804842C8 (the perspective frustum) at 0 rows; each REPL undoes one lever of the
matched head (rows of fn_804842C8 / name of its 2.0f, retail @110), measured on the matched source:
  final          0  @112
  window_y       0  @111  the view window's y read into a local too: one name closer, but nothing
                          says why y and not x (x in a local breaks the colouring, 77 rows)
  vo_cse        70  @113  -camera->viewOffset.x written at each use: a common subexpression found
                          first, numbered above the right axis' z, so it is coloured after the head
  offset_scalar 70  @109  the offset in f32 locals: declared locals are numbered lowest and are
                          coloured after the right axis' z and the negated offset (deferred nodes)
  up_scalar     81  @109  the scaled up axis in f32 locals
  right_scalar  77  @109  the scaled right axis in f32 locals
  offset_last   77  @109  the offset after the corner sums (as before wave 58): the right axis'
                          loads are no longer common subexpressions (stores to temp between)
How the method found it (scratch scripts, not kept): build/t/r5cam.py (autowant + per-node constraints:
which neighbours retail colours before each node), build/t/r5camcon.py (retail's order constraints)
and build/t/r5rel.py (colsim.simulate under relabelings) on wave 57's c2first graph showed retail's
pass-one order upY > upZ > viewOffset.y > right.x > right.y > right2X > right2Y and the offset,
right.z, -viewOffset.x coloured first; GC/2.7 numbers declared locals lowest, then later webs,
then common subexpressions (the first found highest), then scalarised RwV3d fields (the variable
assigned first highest, x above y above z), then back-end temporaries in creation order."""
SCORE = ["fn_804842C8"]
_s = open("src/RenderWare/RwCamera.c", encoding="utf-8").read().replace("\r\n", "\n")
_a = _s.index("void fn_804842C8(")
_b = _s.index("\n}\n", _a)
_F = _s[_a:_b]
_OFF = ("    negOffsetX = -camera->viewOffset.x;\n"
        "    offset.x = ltm->right.x * negOffsetX;\n    offset.y = ltm->right.y * negOffsetX;\n"
        "    offset.z = ltm->right.z * negOffsetX;\n    offset.x += ltm->up.x * camera->viewOffset.y;\n"
        "    offset.y += ltm->up.y * camera->viewOffset.y;\n    offset.z += ltm->up.z * camera->viewOffset.y;\n")


def _scalar(F, name, base):
    import re
    F = F.replace("    RwV3d %s;\n" % name, "    f32 %sX;\n    f32 %sY;\n    f32 %sZ;\n" % (base, base, base))
    return re.sub(r"(?<![.>\w])%s\.([xyz])\b" % name, lambda m: base + m.group(1).upper(), F)


_V = {}
_V["final"] = _F
_V["window_y"] = (_F.replace("    f32 negOffsetX;\n", "    f32 windowY;\n    f32 negOffsetX;\n")
                  .replace("camera->viewWindow.y;", "windowY;")
                  .replace("    up.x = ltm->up.x * windowY;\n",
                           "    windowY = camera->viewWindow.y;\n    up.x = ltm->up.x * windowY;\n"))
_V["vo_cse"] = (_F.replace("    f32 negOffsetX;\n", "").replace("    negOffsetX = -camera->viewOffset.x;\n", "")
                .replace("* negOffsetX;", "* -camera->viewOffset.x;"))
_V["offset_scalar"] = _scalar(_F, "offset", "offset")
_V["up_scalar"] = _scalar(_F, "up", "up")
_V["right_scalar"] = _scalar(_F, "right", "right")
_V["offset_last"] = _F.replace(_OFF, "").replace("    corners[0] = temp;\n", _OFF + "    corners[0] = temp;\n", 1)
REPL = {k: [(_F, v)] for k, v in _V.items()}
