"""Wave 43: fn_801BFFD8 (retail: world r21, hits r20, node r19, object r18, &filter r17): the
loop's node and object and the world through references and copies (the TVehicleCarMove and
ArkCannon levers)."""
SCORE = ["fn_801BFFD8"]
N = "                UnkColliContactNode_800587A0 *node = it.m_node;\n                void *object = node->m_object;\n"
FD = 'extern "C" bool fn_801BFFD8(TVehicleBase *vehicle, u32 mask, Vec3f *position, Vec3f *velocity, bool slide,'
ND = "/* Tests line against the world (skipping the vehicle's colliders); the distance to the first hit,"
V = {
 "noderef": [(N, "                UnkColliContactNode_800587A0 &nodeRef = *it.m_node;\n                UnkColliContactNode_800587A0 *node = &nodeRef;\n                void *object = nodeRef.m_object;\n")],
 "objfirst": [(N, "                void *object = it.m_node->m_object;\n                UnkColliContactNode_800587A0 *node = it.m_node;\n")],
 "itref": [(N, "                UnkColliContactIter_8001EDFC &cur = it;\n                UnkColliContactNode_800587A0 *node = cur.m_node;\n                void *object = node->m_object;\n")],
 "objref": [(N, "                UnkColliContactNode_800587A0 *node = it.m_node;\n                void *const &objectRef = node->m_object;\n                void *object = objectRef;\n")],
}
REPL = {}
for k, v in V.items():
    REPL["n_" + k] = v
    REPL["p_" + k] = v + [(FD, "#pragma opt_propagation off\n" + FD), (ND, "#pragma opt_propagation reset\n" + ND)]
