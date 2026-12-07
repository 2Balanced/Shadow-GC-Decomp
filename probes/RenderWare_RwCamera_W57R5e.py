"""Wave 57 (R5): fn_804842C8's corners as an inline helper (retail's @N names run 15 ahead of ours
from this function on: an inline definition costs 3 names and each of its locals 1; band search,
build/t/camband.py: retail's registers want the head's values numbered as inline locals)."""
SCORE = ["fn_804842C8"]
s = open("src/RenderWare/RwCamera.c", encoding="utf-8").read()
f0 = s.index("/* The frustum of a perspective camera:")
fb = s.index("void fn_804842C8(RwCamera *camera) {\n", f0)
d0 = s.index("    RwV3d *corners = camera->frustumCorners;\n", fb)
h0 = s.index("    rightX = ltm->right.x * camera->viewWindow.x;\n", fb)
p0 = s.index("    camera->frustumPlanes[0].plane.normal = ltm->at;\n", fb)
OLDHEAD = s[fb:p0]
DECLS = s[d0:h0]
BODY = s[h0:p0]
UP = ("    upX *= 2.0f;\n    upY *= 2.0f;\n    upZ *= 2.0f;\n",
      "    upX = 2.0f * upX;\n    upY = 2.0f * upY;\n    upZ = 2.0f * upZ;\n")
def helper(decls, body, sig, call, c2=True):
    if c2:
        body = body.replace(UP[0], UP[1])
    h = ("static inline void CameraCorners(%s) {\n" % sig) + decls + body + "}\n\n"
    return [(OLDHEAD, h + "void fn_804842C8(RwCamera *camera) {\n" + MAINDECLS + call)]
MAINDECLS = ("    RwV3d *corners = camera->frustumCorners;\n"
             "    const RwMatrix *ltm = &CameraFrame(camera)->ltm;\n"
             "    RwV3d temp;\n    RwV3d edge;\n\n")
INDECLS = DECLS.replace("    RwV3d *corners = camera->frustumCorners;\n", "").replace(
    "    const RwMatrix *ltm = &CameraFrame(camera)->ltm;\n", "").replace("    RwV3d edge;\n", "")
REPL = {
 "inl_all": helper(INDECLS, BODY, "RwCamera *camera, RwV3d *corners, const RwMatrix *ltm",
                   "    CameraCorners(camera, corners, ltm);\n\n"),
 "inl_all_up": helper(INDECLS, BODY, "RwCamera *camera, RwV3d *corners, const RwMatrix *ltm",
                   "    CameraCorners(camera, corners, ltm);\n\n", c2=False),
}

# Head-only inline (no loop: GC/2.7 keeps a helper with a loop out of line); offsets in the caller.
INL_HEAD = """static inline void CameraCorners(RwV3d *corners, const RwMatrix *ltm, f32 width, f32 height) {
    RwV3d temp;
%(decls)s
    rightX = ltm->right.x * width;
    rightY = ltm->right.y * width;
    rightZ = ltm->right.z * width;
    temp.x = ltm->at.x + rightX;
    temp.y = ltm->at.y + rightY;
    temp.z = ltm->at.z + rightZ;
    upX = ltm->up.x * height;
    upY = ltm->up.y * height;
    upZ = ltm->up.z * height;
    temp.x = temp.x + upX;
    temp.y = temp.y + upY;
    temp.z = temp.z + upZ;
    corners[0] = temp;
    right2X = 2.0f * rightX;
    right2Y = 2.0f * rightY;
    right2Z = 2.0f * rightZ;
    temp.x = temp.x - right2X;
    temp.y = temp.y - right2Y;
    temp.z = temp.z - right2Z;
    corners[1] = temp;
    upX = 2.0f * upX;
    upY = 2.0f * upY;
    upZ = 2.0f * upZ;
    temp.x = temp.x - upX;
    temp.y = temp.y - upY;
    temp.z = temp.z - upZ;
    corners[2] = temp;
    temp.x = temp.x + right2X;
    temp.y = temp.y + right2Y;
    temp.z = temp.z + right2Z;
    corners[3] = temp;
}

"""
OFFS = """    offsetX = ltm->right.x * -camera->viewOffset.x;
    offsetY = ltm->right.y * -camera->viewOffset.x;
    offsetZ = ltm->right.z * -camera->viewOffset.x;
    offsetX += ltm->up.x * camera->viewOffset.y;
    offsetY += ltm->up.y * camera->viewOffset.y;
    offsetZ += ltm->up.z * camera->viewOffset.y;
"""
LOOP = s[s.index("    for (i = 0; i < 4; i++) {\n", fb):p0]
D9 = ["rightX", "rightY", "rightZ", "upX", "upY", "upZ", "right2X", "right2Y", "right2Z"]
def inl_head(order, offs_first, inner_decls=D9):
    decls = "".join("    f32 %s;\n" % n for n in inner_decls)
    caller = ("void fn_804842C8(RwCamera *camera) {\n"
              "    RwV3d *corners = camera->frustumCorners;\n"
              "    const RwMatrix *ltm = &CameraFrame(camera)->ltm;\n"
              "    RwV3d temp;\n" + "".join("    f32 %s;\n" % n for n in order) +
              "    RwV3d edge;\n    s32 i;\n    RwV3d *corner;\n\n")
    call = "    CameraCorners(corners, ltm, camera->viewWindow.x, camera->viewWindow.y);\n"
    body = (OFFS + call) if offs_first else (call + OFFS)
    return [(OLDHEAD, (INL_HEAD % {"decls": decls}) + caller + body + "\n" + LOOP)]
REPL["ih_call_first"] = inl_head(["offsetX", "offsetY", "offsetZ"], False)
REPL["ih_offs_first"] = inl_head(["offsetX", "offsetY", "offsetZ"], True)
