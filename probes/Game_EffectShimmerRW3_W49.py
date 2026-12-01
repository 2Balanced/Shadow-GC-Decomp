"""Wave 49 (agent g2): EffectShimmerRW3::Draw with the data pool on (retail addresses the RTTI
records of its two dynamic_casts through one base register, r19)."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
D = "#pragma pool_data off\nvoid EffectShimmerRW3::Draw() {\n"
REPL = {
    "base": [],
    "pool_on": [(D, "#pragma pool_data on\nvoid EffectShimmerRW3::Draw() {\n")],
}
P = (D, "#pragma pool_data on\nvoid EffectShimmerRW3::Draw() {\n")
NF = "    float nearPlane = camera->nearPlane;\n    float farPlane = camera->farPlane;\n    if (position.z < nearPlane || position.z > farPlane) {\n        return;\n    }\n"
SEP = "    float nearPlane = camera->nearPlane;\n    float farPlane = camera->farPlane;\n    if (position.z < nearPlane) {\n        return;\n    }\n    if (position.z > farPlane) {\n        return;\n    }\n"
REPL.update({
    "sep": [P, (NF, SEP)],
    "farfirst": [P, (NF, "    float farPlane;\n    float nearPlane;\n    nearPlane = camera->nearPlane;\n    farPlane = camera->farPlane;\n    if (position.z < nearPlane || position.z > farPlane) {\n        return;\n    }\n")],
    "notin": [P, (NF, "    float nearPlane = camera->nearPlane;\n    float farPlane = camera->farPlane;\n    if (!(position.z >= nearPlane && position.z <= farPlane)) {\n        return;\n    }\n")],
    "this_local": [P, ("    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n", "    EffectShimmerRW3 *self = this;\n    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n")],
})
