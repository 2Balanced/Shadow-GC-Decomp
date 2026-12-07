"""Wave 57 (R5): fn_804842C8 on wave 49's c2first (`upX = 2.0f * upX`: the doubles become webs of
their own, autowant reports a pure renumbering, no conflicts): the right doubles in place too."""
SCORE = ["fn_804842C8"]
UP = ("    upX *= 2.0f;\n    upY *= 2.0f;\n    upZ *= 2.0f;\n",
      "    upX = 2.0f * upX;\n    upY = 2.0f * upY;\n    upZ = 2.0f * upZ;\n")
RD = ("    f32 right2Z;\n", "")
RD2 = ("    f32 right2X;\n", "")
RD3 = ("    f32 right2Y;\n", "")
R2 = ("    right2X = 2.0f * rightX;\n    right2Y = 2.0f * rightY;\n    right2Z = 2.0f * rightZ;\n",
      "    rightX = 2.0f * rightX;\n    rightY = 2.0f * rightY;\n    rightZ = 2.0f * rightZ;\n")
REST = [("temp.x - right2X", "temp.x - rightX"), ("temp.y - right2Y", "temp.y - rightY"),
        ("temp.z - right2Z", "temp.z - rightZ"), ("temp.x + right2X", "temp.x + rightX"),
        ("temp.y + right2Y", "temp.y + rightY"), ("temp.z + right2Z", "temp.z + rightZ")]
REPL = {
 "c2first": [UP],
 "c2both": [UP, RD, RD2, RD3, R2] + REST,
 "c2z": [UP, RD, (R2[0], "    right2X = 2.0f * rightX;\n    right2Y = 2.0f * rightY;\n    rightZ = 2.0f * rightZ;\n"),
         ("temp.z - right2Z", "temp.z - rightZ"), ("temp.z + right2Z", "temp.z + rightZ")],
}
