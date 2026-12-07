"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): retail colours near/far last (pushed in the
first simplify pass, as high-index temporaries would be): the planes read through the camera where
they are used (a const view of the camera, so the reads may be shared across the calls)."""
NF = "    float nearPlane = camera->nearPlane;\n    float farPlane = camera->farPlane;\n"
Z = ("    float z = farPlane / position.z *\n"
     "                  ((position.z - nearPlane) *\n"
     "                   ((lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane))) +\n")


def direct(ptr):
    return [(NF, ""),
            ("    if (position.z < nearPlane) {\n", "    if (position.z < %s->nearPlane) {\n" % ptr),
            ("    if (position.z > farPlane) {\n", "    if (position.z > %s->farPlane) {\n" % ptr),
            (Z, Z.replace("farPlane", "%s->farPlane" % ptr).replace("nearPlane", "%s->nearPlane" % ptr))]

REPL = {
    "base": [],
    "direct": direct("camera"),
    "cview": [("    RwV3d position = {", "    const RwCamera *view = camera;\n    RwV3d position = {")] + direct("view"),
}
