"""Wave 57 (R5): fn_804842C8 on c2first with the frame's right axis copied into an RwV3d local (is
a struct local scalarised into named values? the band search wants right.x/right.y loads numbered
as named values)."""
SCORE = ["fn_804842C8"]
s = open("src/RenderWare/RwCamera.c", encoding="utf-8").read()
fb = s.index("void fn_804842C8(RwCamera *camera) {\n")
h0 = s.index("    rightX = ltm->right.x * camera->viewWindow.x;\n", fb)
h1 = s.index("    corners[0] = temp;\n", h0)
HEAD = s[h0:h1]
UP = ("    upX *= 2.0f;\n    upY *= 2.0f;\n    upZ *= 2.0f;\n",
      "    upX = 2.0f * upX;\n    upY = 2.0f * upY;\n    upZ = 2.0f * upZ;\n")
D = "    RwV3d temp;\n"
REPL = {
 "st_right": [UP, (D, D + "    RwV3d right;\n"), (HEAD, "    right = ltm->right;\n" + HEAD.replace("ltm->right.", "right."))],
 "st_right_top": [UP, ("    RwV3d *corners = camera->frustumCorners;\n", "    RwV3d *corners = camera->frustumCorners;\n    RwV3d right;\n"),
                  (HEAD, "    right = ltm->right;\n" + HEAD.replace("ltm->right.", "right."))],
}
