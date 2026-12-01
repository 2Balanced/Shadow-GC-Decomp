"""Wave 49 (g4): fn_8005A9D0, cross product of the AFE4/B2F0 closing shapes (direct vector
assignments, ContactObject) with the manager and world as inline results."""
import itertools
SCORE = ["fn_8005A9D0"]
HEAD = "#pragma opt_dead_assignments off\nextern \"C\" HitResult fn_8005A9D0("
MGRI = "static inline void *ContactManager() { return fn_80021B08(); }\nstatic inline void *ContactWorld() { return fn_80020D40(); }\n"
W = "    void *world = fn_80020D40();\n    void *manager = fn_80021B08();\n"
O1 = "            void *object = node->m_object;\n            boost::shared_ptr<CharInfo> hit;\n"
V1 = "            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n"
V2 = "            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n"
V3 = "            AssignVector((Vec3f &)result.field_0x18, ((VectorSubtractFn)fn_8040CD74)(to, from));\n"
D1 = "            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));\n"
D2 = "            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));\n"
D3 = "            fn_800091D0((Vec3f *)&result.field_0x18, &((VectorSubtractFn)fn_8040CD74)(to, from));\n"
REPL = {}
for v1, v2, v3, oi, m, w in itertools.product((0, 1), repeat=6):
    if (v1, v2, v3, oi, m, w) == (0,) * 6:
        continue
    r = [(HEAD, MGRI + HEAD)]
    if v1: r.append((V1, D1))
    if v2: r.append((V2, D2))
    if v3: r.append((V3, D3))
    if oi: r.append((O1, O1.replace("node->m_object", "ContactObject(node)")))
    ww = W
    if m: ww = ww.replace("void *manager = fn_80021B08();", "void *manager = ContactManager();")
    if w: ww = ww.replace("void *world = fn_80020D40();", "void *world = ContactWorld();")
    if m or w: r.append((W, ww))
    REPL["v%d%d%d_o%d_m%d_w%d" % (v1, v2, v3, oi, m, w)] = r
