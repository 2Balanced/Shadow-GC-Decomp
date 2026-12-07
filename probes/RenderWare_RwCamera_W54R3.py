"""Wave 54 (R3): fn_804842C8: the head as whole-vector statements read through ltm."""
SCORE = ["fn_804842C8"]
src = open("src/RenderWare/RwCamera.c", newline="").read().replace("\r\n", "\n")
a = src.index("    RwV3d *corners = camera->frustumCorners;\n", src.index("void fn_804842C8("))
b = src.index("    for (i = 0; i < 4; i++) {\n", a)
OLD = src[a:b]
HEAD = """    RwV3d *corners = camera->frustumCorners;
    const RwMatrix *ltm = &CameraFrame(camera)->ltm;
    RwV3d temp;
    RwV3d vRight;
    RwV3d vUp;
    RwV3d vOffset;
    RwV3d edge;
    s32 i;
    RwV3d *corner;

"""
R = """    vRight.x = ltm->right.x * camera->viewWindow.x;
    vRight.y = ltm->right.y * camera->viewWindow.x;
    vRight.z = ltm->right.z * camera->viewWindow.x;
    vUp.x = ltm->up.x * camera->viewWindow.y;
    vUp.y = ltm->up.y * camera->viewWindow.y;
    vUp.z = ltm->up.z * camera->viewWindow.y;
"""
C = """    temp.x = ltm->at.x + vRight.x;
    temp.y = ltm->at.y + vRight.y;
    temp.z = ltm->at.z + vRight.z;
    temp.x = temp.x + vUp.x;
    temp.y = temp.y + vUp.y;
    temp.z = temp.z + vUp.z;
    corners[0] = temp;
    vRight.x *= 2.0f;
    vRight.y *= 2.0f;
    vRight.z *= 2.0f;
    temp.x = temp.x - vRight.x;
    temp.y = temp.y - vRight.y;
    temp.z = temp.z - vRight.z;
    corners[1] = temp;
    vUp.x *= 2.0f;
    vUp.y *= 2.0f;
    vUp.z *= 2.0f;
    temp.x = temp.x - vUp.x;
    temp.y = temp.y - vUp.y;
    temp.z = temp.z - vUp.z;
    corners[2] = temp;
    temp.x = temp.x + vRight.x;
    temp.y = temp.y + vRight.y;
    temp.z = temp.z + vRight.z;
    corners[3] = temp;
"""
O = """    vOffset.x = ltm->right.x * -camera->viewOffset.x;
    vOffset.y = ltm->right.y * -camera->viewOffset.x;
    vOffset.z = ltm->right.z * -camera->viewOffset.x;
    vOffset.x += ltm->up.x * camera->viewOffset.y;
    vOffset.y += ltm->up.y * camera->viewOffset.y;
    vOffset.z += ltm->up.z * camera->viewOffset.y;
"""
def fix(s):
    return s.replace("offsetX", "vOffset.x").replace("offsetY", "vOffset.y").replace("offsetZ", "vOffset.z")
REPL = {
 "rco": [(OLD, HEAD + R + C + O)] ,
 "roc": [(OLD, HEAD + R + O + C)],
 "orc": [(OLD, HEAD + O + R + C)],
}
TAIL_OLD = src[b:src.index("    camera->frustumPlanes[0].plane.normal = ltm->at;", b)]
for k in REPL:
    REPL[k].append((TAIL_OLD, fix(TAIL_OLD)))
