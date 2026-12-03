"""Wave 50 (agent L9): EffectShimmerRW3::Draw, on a source that already compiles Draw with the
data pool on (the RTTI records through one base; in the wave 50 source it renumbers nothing): the
near/far tests and the u/v set-up order."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
NF = "    if (position.z < nearPlane || position.z > farPlane) {\n        return;\n    }\n"
SEP = (NF, "    if (position.z < nearPlane) {\n        return;\n    }\n    if (position.z > farPlane) {\n        return;\n    }\n")
WH = ("    u32 width = parent->width;\n    u32 height = parent->height;\n"
      "    float u[2] = {(0.5f + x) / width, (0.5f + (x + rect.w)) / width};\n"
      "    float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};\n")
REPL = {
    "base": [],
    "sep": [SEP],
    "sep_wh1": [SEP, (WH, "    u32 width = parent->width;\n    float u[2] = {(0.5f + x) / width, (0.5f + (x + rect.w)) / width};\n"
                          "    u32 height = parent->height;\n    float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};\n")],
    "sep_wh2": [SEP, (WH, "    float u[2] = {(0.5f + x) / parent->width, (0.5f + (x + rect.w)) / parent->width};\n"
                          "    float v[2] = {(0.5f + y) / parent->height, (0.5f + (y + rect.h)) / parent->height};\n")],
    "sep_wh3": [SEP, (WH, "    u32 height = parent->height;\n    u32 width = parent->width;\n"
                          "    float u[2] = {(0.5f + x) / width, (0.5f + (x + rect.w)) / width};\n"
                          "    float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};\n")],
}
