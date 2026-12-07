"""Wave 57 (R5): fn_804842C8 on c2first with the frame's right axis, the view window and the view
offset read into named locals, declared in the orders below."""
SCORE = ["fn_804842C8"]
src = open("src/RenderWare/RwCamera.c", newline="").read()
NL = "\r\n" if "\r\n" in src else "\n"
s = src.replace("\r\n", "\n")
a = s.index("    f32 offsetX;\n", s.index("void fn_804842C8("))
b = s.index("    RwV3d edge;\n", a)
DECLS = s[a:b]
h0 = s.index("    rightX = ltm->right.x * camera->viewWindow.x;\n", b)
h1 = s.index("    corners[0] = temp;\n", h0)
HEAD = s[h0:h1]
LOADS = {"axX": "ltm->right.x", "axY": "ltm->right.y", "axZ": "ltm->right.z",
         "vwX": "camera->viewWindow.x", "vwY": "camera->viewWindow.y",
         "voY": "camera->viewOffset.y", "negVoX": "-camera->viewOffset.x"}
UP = ("    upX *= 2.0f;\n    upY *= 2.0f;\n    upZ *= 2.0f;\n",
      "    upX = 2.0f * upX;\n    upY = 2.0f * upY;\n    upZ = 2.0f * upZ;\n")
def variant(order, pre_order=("vwX", "axX", "axY", "axZ", "vwY", "negVoX", "voY")):
    decls = "".join("    f32 %s;\n" % n for n in order)
    head = HEAD
    used = [n for n in order if n in LOADS]
    # longest expressions first so -camera->viewOffset.x is replaced before nothing shorter eats it
    for n in sorted(used, key=lambda n: -len(LOADS[n])):
        head = head.replace(LOADS[n], n)
    pre = "".join("    %s = %s;\n" % (n, LOADS[n]) for n in
                  [x for x in pre_order if x in used])
    head = pre + head
    reps = [(DECLS, decls), (HEAD, head), UP]
    return reps
REPL = {}
# Orders found by the colouring search (simulated with tools/colsim.simulate on the c2first graph:
# a hill climb and an anneal over declaration orders with the loads promoted to locals). Compiled:
# o5 22 rows, o4 19, o5b 16, o5b_ax 15 (5 float nodes off: upY, upX, right2X, axX, axY).
ORDERS = {
 "o5": ("rightY rightZ right2X upY axY voY axX right2Z upX right2Y offsetX vwX rightX vwY upZ "
        "offsetY axZ offsetZ negVoX", None),
 "o4": ("rightY rightZ right2X offsetX axY upZ offsetY voY offsetZ axX upY rightX axZ vwY vwX upX "
        "right2Y right2Z negVoX", None),
 "o5b": ("right2Z axY axX upZ voY right2X rightY offsetX upX upY right2Y rightZ offsetY rightX "
         "offsetZ vwX axZ negVoX", None),
 "o5b_ax": ("right2Z axY axX upZ voY right2X rightY offsetX upX upY right2Y rightZ offsetY rightX "
            "offsetZ vwX axZ negVoX", "axX vwX axY axZ negVoX voY"),
}
for name, (order, pre) in ORDERS.items():
    REPL[name] = variant(order.split(), pre.split()) if pre else variant(order.split())
