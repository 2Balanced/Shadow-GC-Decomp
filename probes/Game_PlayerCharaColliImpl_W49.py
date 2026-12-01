"""Wave 49 (g4): fn_80098224. colsim: the filter pointer ranks as a back-end temporary (the
hoisted &filter, no local), and the inner loop's object as a local declared after the counter."""
SCORE = ["fn_80098224"]
SELF = "    const UnkPlayerColliFilter_80097E74 *self = &filter;\n"
L1 = "        CollisionResultList *hits = fn_80021CA4(world, &sphere, 1, 2, AcceptHit, self, &list);\n"
L2 = "            UnkColliContactNode_800587A0 *blocked = fn_80021E24(world, &line, 1, 2, AcceptHit, self);\n"
TOP = "    for (int i = 3; i > 0; i--) {\n        UnkHitList_800270CC list;\n"
IN = """            void *object = node->m_object;
            Line line;
            AssignVector(line.m_start, reinterpret_cast<Vec3f &>(point));
            AssignVector(line.m_end, *fn_8001E9BC(object));
            UnkColliContactNode_800587A0 *blocked = fn_80021E24(world, &line, 1, 2, AcceptHit, self);
            if (blocked != 0) {
                fn_800265A4(blocked, 1);
            } else {
                AssignVector(reinterpret_cast<Vec3f &>(point),
                             fn_8040CDD0(fn_8001E9BC(object), &fn_8040CDA8(fn_800266D4(object), lift)));
"""
noself = [(SELF, ""), (L1, L1.replace("self", "&filter"))]
def inner(decl, ns):
    body = IN.replace("void *object = ", "touched = ").replace("(object)", "(touched)")
    if ns: body = body.replace("self", "&filter")
    return [(TOP, "    for (int i = 3; i > 0; i--) {\n" + decl + "        UnkHitList_800270CC list;\n"), (IN, body)]
REPL = {
  "noself": noself + [(IN, IN.replace("self", "&filter"))],
  "inner": inner("        void *touched;\n", False),
  "noself_inner": noself + inner("        void *touched;\n", True),
}
REPL["none"]=[]
HEAD = 'extern "C" UnkCopyVector3_800091EC fn_80098224(boost::shared_ptr<PlayerBase> *player,\n'
INL = "static inline const UnkPlayerColliFilter_80097E74 *FilterOf(const UnkPlayerColliFilter_80097E74 &filter) { return &filter; }\n\n"
REPL["inner_inl"] = inner("        void *touched;\n", False) + [(HEAD, INL + HEAD), (SELF, "    const UnkPlayerColliFilter_80097E74 *self = FilterOf(filter);\n")]
INL2 = "static inline const UnkPlayerColliFilter_80097E74 *FilterOf(const UnkPlayerColliFilter_80097E74 *filter) { return filter; }\n\n"
REPL["inner_inl2"] = inner("        void *touched;\n", False) + [(HEAD, INL2 + HEAD), (SELF, "    const UnkPlayerColliFilter_80097E74 *self = FilterOf(&filter);\n")]
REPL["inner_cself"] = inner("        void *touched;\n", False) + [(SELF, "    const UnkPlayerColliFilter_80097E74 *const self = &filter;\n")]
R = "    float reach = radius + 1.0f;\n    float lift = radius + s_skin;\n"
REPL["inner_r1"] = inner("        void *touched;\n", False) + [(R, "    float reach = 1.0f + radius;\n    float lift = radius + s_skin;\n")]
REPL["inner_r2"] = inner("        void *touched;\n", False) + [(R, "    float lift = radius + s_skin;\n    float reach = radius + 1.0f;\n")]
REPL["inner_r3"] = inner("        void *touched;\n", False) + [(R, "    float reach = radius;\n    reach += 1.0f;\n    float lift = radius + s_skin;\n")]
