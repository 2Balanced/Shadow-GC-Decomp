"""Wave 49 (g4): fn_8005AFE4. alloctrace: the node (deg 30) is pushed after the object, so it is
coloured first and takes r23; retail has the object first. The two AssignVector wrapper copies of
the object's vectors are two of the node's coalesced neighbours."""
SCORE = ["fn_8005AFE4"]
A1 = "            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n            AssignVector((Vec3f &)result.field_0x18, ((VectorSubtractFn)fn_8040CD74)(to, from));\n            result.field_0x2C = fn_80026588(node) & 0x0FFFFFFF;\n            result.field_0x30 = fn_80026588(node) >> 28;\n            void *manager"
D1 = "            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));\n            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));\n"
D1a = "            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));\n            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n"
D1b = "            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));\n"
REST = "            AssignVector((Vec3f &)result.field_0x18, ((VectorSubtractFn)fn_8040CD74)(to, from));\n            result.field_0x2C = fn_80026588(node) & 0x0FFFFFFF;\n            result.field_0x30 = fn_80026588(node) >> 28;\n            void *manager"
LOOP = "        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {\n            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n            fn_800091D0"
L2 = "        void *object;\n        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {\n            UnkColliContactNode_800587A0 *node = it.m_node;\n            object = node->m_object;\n            fn_800091D0"
L3 = "        void *object;\n        UnkColliContactNode_800587A0 *node;\n        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); (node = it.m_node) != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {\n            object = node->m_object;\n            fn_800091D0"
L4 = "        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {\n            void *object;\n            UnkColliContactNode_800587A0 *node = it.m_node;\n            object = node->m_object;\n            fn_800091D0"
REPL = {}
for dn, d in [("d", D1), ("da", D1a), ("db", D1b)]:
    base = [(A1, d + REST)]
    REPL[dn] = base
    if dn == "d":
        for ln, l in [("l2", L2), ("l3", L3), ("l4", L4)]:
            REPL[dn + ln] = base + [(LOOP, l)]
HEAD = 'extern "C" HitResult fn_8005AFE4(int kind, const Vec3f *from, const Vec3f *to,\n                                 const boost::shared_ptr<CharaColliAttack> *attack) {\n'
MGRI = "static inline void *ContactManager() { return fn_80021B08(); }\n\n"
OBJI = "static inline void *ContactObject(const UnkColliContactNode_800587A0 *node) { return node->m_object; }\n\n"
M = "            void *manager = fn_80021B08();\n"
O = "            void *object = node->m_object;\n            fn_800091D0"
REPL["d_mgr"] = REPL["d"] + [(HEAD, MGRI + HEAD), (M, "            void *manager = ContactManager();\n")]
REPL["d_obj"] = REPL["d"] + [(HEAD, OBJI + HEAD), (O, "            void *object = ContactObject(node);\n            fn_800091D0")]
