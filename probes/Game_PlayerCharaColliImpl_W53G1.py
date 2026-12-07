"""Wave 53 (agent G1): fn_80098224's inner AcceptHit address in a later web of the outer hit's
object variable (the lever that closed Game/VehicleColliMove's Settle). The first entries were written
against the pre-wave-53 source; m_w_addr (7 rows) is what the source now has, and the entries built
with mirror() apply to either."""
SCORE = ["fn_80098224"]
IT = "        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(&list)); (node = it.m_node) != fn_8001EDEC(&list);\n             fn_80027374(&it, 0)) {\n"
IT2 = "        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));\n        %s = reinterpret_cast<void *>(AcceptHit);\n        for (; (node = it.m_node) != fn_8001EDEC(&list); fn_80027374(&it, 0)) {\n"
CALL = "fn_80021E24(world, &line, 1, 2, AcceptHit, self)"
CALLV = "fn_80021E24(world, &line, 1, 2, reinterpret_cast<UnkPlayerColliFilterFn_80099088>(%s), self)"
OBJ = "            void *object = fn_8002735C(hits)->m_object;\n"
OBJ2 = "            object = fn_8002735C(hits)->m_object;\n"
T = "        void *touched;\n"
REPL = {"base": []}
for name, decl in (("loop_after", T + "        void *object;\n"), ("loop_before", "        void *object;\n" + T)):
    REPL[name] = [(T, decl), (OBJ, OBJ2), (IT, IT2 % "object"), (CALL, CALLV % "object")]
TOPD = "    const UnkPlayerColliFilter_80097E74 *self = &filter;\n"
REPL["top_after_self"] = [(TOPD, TOPD + "    void *object;\n"), (OBJ, OBJ2), (IT, IT2 % "object"), (CALL, CALLV % "object")]
REPL["top_first"] = [("    void *world = fn_80020D40();\n", "    void *object;\n    void *world = fn_80020D40();\n"), (OBJ, OBJ2), (IT, IT2 % "object"), (CALL, CALLV % "object")]
REPL["top_after_world"] = [("    void *world = fn_80020D40();\n", "    void *world = fn_80020D40();\n    void *object;\n"), (OBJ, OBJ2), (IT, IT2 % "object"), (CALL, CALLV % "object")]
LB = REPL["loop_before"]
HEAD = "/* Moves position out of the world objects within the player's radius of it (name inferred). */\n"
INL = ("static inline const UnkPlayerColliFilter_80097E74 *PlayerFilter(const UnkPlayerColliFilter_80097E74 *filter) {\n"
       "    filter = static_cast<const UnkPlayerColliFilter_80097E74 *>(filter);\n    return filter;\n}\n\n")
INL2 = ("static inline const UnkPlayerColliFilter_80097E74 *PlayerFilter(const UnkPlayerColliFilter_80097E74 *filter) {\n"
       "    return filter;\n}\n\n")
SELF = "    const UnkPlayerColliFilter_80097E74 *self = &filter;\n"
RAD = "    float radius = World(player->px)->m_radius;\n"
LOOP = "    for (int i = 3; i > 0; i--) {\n"
for tag, inl in (("w", INL), ("r", INL2)):
    REPL["inl_%s_same" % tag] = LB + [(HEAD, inl + HEAD), (SELF, "    const UnkPlayerColliFilter_80097E74 *self = PlayerFilter(&filter);\n")]
    REPL["inl_%s_beforerad" % tag] = LB + [(HEAD, inl + HEAD), (SELF, ""), (RAD, "    const UnkPlayerColliFilter_80097E74 *self = PlayerFilter(&filter);\n" + RAD)]
    REPL["inl_%s_decltop" % tag] = LB + [(HEAD, inl + HEAD), (SELF, "    self = PlayerFilter(&filter);\n"), ("    void *world = fn_80020D40();\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;", "    void *world = fn_80020D40();\n    const UnkPlayerColliFilter_80097E74 *self;\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;")]
    REPL["inl_%s_decltop_i" % tag] = LB + [(HEAD, inl + HEAD), (SELF, "    self = PlayerFilter(&filter);\n"), (LOOP, "    for (i = 3; i > 0; i--) {\n"), ("    void *world = fn_80020D40();\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;", "    void *world = fn_80020D40();\n    int i;\n    const UnkPlayerColliFilter_80097E74 *self;\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;")]
    REPL["inl_%s_decltop_i2" % tag] = LB + [(HEAD, inl + HEAD), (SELF, "    self = PlayerFilter(&filter);\n"), (LOOP, "    for (i = 3; i > 0; i--) {\n"), ("    void *world = fn_80020D40();\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;", "    void *world;\n    int i;\n    const UnkPlayerColliFilter_80097E74 *self;\n    world = fn_80020D40();\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;")]
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "Game", "PlayerCharaColliImpl.cpp"), newline="").read().replace("\r\n", "\n")
_k = "    void *world = fn_80020D40();\n    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask = 0x1A93;"
if _k not in _src:  # the source since wave 53 (the mirror shape below with self = &filter is kept)
    _k = "    void *world;\n    int i;\n    const UnkPlayerColliFilter_80097E74 *self;\n"
_a = _src.index(_k)
_b = _src.index("    return point;\n}\n\n/* Looks for an edge")
ORIG = _src[_a:_b]
def mirror(order, selfinl=True, reachform=0):
    decls = {"world": "    void *world;\n", "i": "    int i;\n", "self": "    const UnkPlayerColliFilter_80097E74 *self;\n",
             "object": "    void *object;\n", "node": "    UnkColliContactNode_800587A0 *node;\n",
             "hits": "    CollisionResultList *hits;\n", "touched": "    void *touched;\n", "clear": "    bool clear;\n"}
    body = "".join(decls[k] for k in order)
    body += """    world = fn_80020D40();
    UnkPlayerColliFilter_80097E74 filter;
    filter.m_mask = 0x1A93;
    filter.m_exclude = 0x40000;
    filter.m_player = *player;
    UnkCopyVector3_800091EC point;
    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);
    float radius = World(player->px)->m_radius;
    float reach = radius;
    reach += 1.0f;
    float lift = radius + s_skin;
"""
    body += "    self = PlayerFilter(&filter);\n" if selfinl else "    self = &filter;\n"
    body += """    for (i = 3; i > 0; i--) {
        UnkHitList_800270CC list;
        UnkSphere_80021C04 sphere;
        fn_80021C04(&sphere, reinterpret_cast<Vec3f *>(&point), reach);
        hits = fn_80021CA4(world, &sphere, 1, 2, AcceptHit, self, &list);
        if (hits != 0) {
            object = fn_8002735C(hits)->m_object;
            if (fn_80097D0C(object) < radius) {
                AssignVector(reinterpret_cast<Vec3f &>(point),
                             fn_8040CDD0(fn_8001E9BC(object), &fn_8040CDA8(fn_800266D4(object), lift)));
                fn_80026FB4(hits, 1);
                fn_80026A40(reinterpret_cast<CollisionResultList *>(&list));
                continue;
            }
            fn_80026FB4(hits, 1);
        }
        clear = true;
        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));
        object = reinterpret_cast<void *>(AcceptHit);
        for (; (node = it.m_node) != fn_8001EDEC(&list); fn_80027374(&it, 0)) {
            touched = node->m_object;
            Line line;
            AssignVector(line.m_start, reinterpret_cast<Vec3f &>(point));
            AssignVector(line.m_end, *fn_8001E9BC(touched));
            UnkColliContactNode_800587A0 *blocked =
                fn_80021E24(world, &line, 1, 2, reinterpret_cast<UnkPlayerColliFilterFn_80099088>(object), self);
            if (blocked != 0) {
                fn_800265A4(blocked, 1);
            } else {
                AssignVector(reinterpret_cast<Vec3f &>(point),
                             fn_8040CDD0(fn_8001E9BC(touched), &fn_8040CDA8(fn_800266D4(touched), lift)));
                clear = false;
                break;
            }
        }
        fn_80026A40(reinterpret_cast<CollisionResultList *>(&list));
        if (clear) {
            break;
        }
    }
"""
    return [(ORIG, body)]
import itertools as _it
for tag, inl in (("w", INL), ("r", INL2)):
    for si in (True, False):
        nm = "m_%s_%s" % (tag, "inl" if si else "addr")
        if not si and tag == "r":
            continue
        REPL[nm] = [(HEAD, inl + HEAD)] + mirror(["world", "i", "self", "object", "node", "hits", "touched", "clear"], si)
def mv(base, a, b):
    out = []
    for o, n in base:
        if a in n:
            n = n.replace(a, b)
        out.append((o, n))
    return out
MW = REPL["m_w_inl"]
RADL = "    float radius = World(player->px)->m_radius;\n"
REPL["mw_rad_early"] = mv(MW, "    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask", RADL + "    UnkPlayerColliFilter_80097E74 filter;\n    filter.m_mask")
REPL["mw_rad_early"] = mv(REPL["mw_rad_early"], "    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);\n" + RADL, "    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);\n")
REPL["mw_rad_first"] = mv(MW, "    world = fn_80020D40();\n", "    float radius = World(player->px)->m_radius;\n    world = fn_80020D40();\n")
REPL["mw_rad_first"] = mv(REPL["mw_rad_first"], "    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);\n" + RADL, "    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);\n")
REPL["mw_self_afterloopdecl"] = mv(MW, "    self = PlayerFilter(&filter);\n    for (i = 3;", "    for (i = 3;")
REPL["mw_self_afterloopdecl"] = mv(REPL["mw_self_afterloopdecl"], "    float lift = radius + s_skin;\n", "    self = PlayerFilter(&filter);\n    float lift = radius + s_skin;\n")
REPL["mw_self_beforereach"] = mv(MW, "    self = PlayerFilter(&filter);\n    for (i = 3;", "    for (i = 3;")
REPL["mw_self_beforereach"] = mv(REPL["mw_self_beforereach"], "    float reach = radius;\n", "    self = PlayerFilter(&filter);\n    float reach = radius;\n")
MA = REPL["m_w_addr"]
def drop_self(base, repl_with):
    out = []
    for o, n in base:
        n = n.replace("    const UnkPlayerColliFilter_80097E74 *self;\n", "").replace("    self = &filter;\n", "")
        n = n.replace("AcceptHit, self, &list)", "AcceptHit, %s, &list)" % repl_with).replace("(object), self)", "(object), %s)" % repl_with)
        out.append((o, n))
    return out
REPL["ma_noself"] = drop_self(MA, "&filter")
REPL["ma_noself_inl"] = drop_self(MA, "PlayerFilter(&filter)")
for nm, base in (("mw", MW), ("ma", MA)):
    REPL[nm + "_pxl"] = mv(base, RADL, "    PlayerBase *px = player->px;\n    float radius = World(px)->m_radius;\n")
    REPL[nm + "_pxtop"] = mv(mv(base, RADL, "    px = player->px;\n    float radius = World(px)->m_radius;\n"), "    void *world;\n", "    void *world;\n    PlayerBase *px;\n")
    REPL[nm + "_pxtop2"] = mv(mv(base, RADL, "    px = player->px;\n    float radius = World(px)->m_radius;\n"), "    bool clear;\n", "    bool clear;\n    PlayerBase *px;\n")
    REPL[nm + "_pxtop0"] = mv(mv(base, RADL, "    px = player->px;\n    float radius = World(px)->m_radius;\n"), "    void *world;\n", "    PlayerBase *px;\n    void *world;\n")
    REPL[nm + "_radtop"] = mv(mv(base, RADL, "    radius = World(player->px)->m_radius;\n"), "    void *world;\n", "    void *world;\n    float radius;\n")
for nm in ("m_w_inl", "m_r_inl", "m_w_addr"):
    REPL[nm + "_get"] = mv(REPL[nm], RADL, "    float radius = World(player->get())->m_radius;\n")
    REPL[nm + "_get2"] = mv(REPL[nm], RADL, "    float radius = World((*player).get())->m_radius;\n")
RI1 = ("static inline float PlayerRadius(boost::shared_ptr<PlayerBase> *player) {\n    PlayerBase *p = player->px;\n    return World(p)->m_radius;\n}\n\n")
RI2 = ("static inline float PlayerRadius(PlayerBase *p) {\n    p = static_cast<PlayerBase *>(p);\n    return World(p)->m_radius;\n}\n\n")
RI3 = ("static inline PlayerBase *PlayerOf(boost::shared_ptr<PlayerBase> *player) {\n    PlayerBase *p = player->px;\n    return p;\n}\n\n")
for nm in ("m_w_inl", "m_r_inl", "m_w_addr"):
    REPL[nm + "_ri1"] = mv(mv(REPL[nm], RADL, "    float radius = PlayerRadius(player);\n"), HEAD, RI1 + HEAD)
    REPL[nm + "_ri2"] = mv(mv(REPL[nm], RADL, "    float radius = PlayerRadius(player->px);\n"), HEAD, RI2 + HEAD)
    REPL[nm + "_ri3"] = mv(mv(REPL[nm], RADL, "    float radius = World(PlayerOf(player))->m_radius;\n"), HEAD, RI3 + HEAD)
INL3 = ("static inline const UnkPlayerColliFilter_80097E74 *PlayerFilter(const UnkPlayerColliFilter_80097E74 *filter) {\n"
        "    const UnkPlayerColliFilter_80097E74 *f = filter;\n    return f;\n}\n\n")
INL4 = ("static inline const UnkPlayerColliFilter_80097E74 *PlayerFilter(UnkPlayerColliFilter_80097E74 &filter) {\n"
        "    const UnkPlayerColliFilter_80097E74 *f = &filter;\n    return f;\n}\n\n")
INL5 = ("static inline const UnkPlayerColliFilter_80097E74 *PlayerFilter(UnkPlayerColliFilter_80097E74 &filter) {\n"
        "    return &filter;\n}\n\n")
SL = "    self = PlayerFilter(&filter);\n"
for tag, inl, call in (("3", INL3, SL), ("4", INL4, "    self = PlayerFilter(filter);\n"), ("5", INL5, "    self = PlayerFilter(filter);\n"), ("1", INL, SL)):
    b = [(HEAD, inl + HEAD)] + mirror(["world", "i", "self", "object", "node", "hits", "touched", "clear"], True)
    b = mv(b, SL, call)
    REPL["f" + tag] = b
    REPL["f" + tag + "_loop"] = mv(mv(b, call, ""), "        UnkHitList_800270CC list;\n", call.replace("    ", "        ", 1) + "        UnkHitList_800270CC list;\n")
SA = "    self = &filter;\n"
REPL["a_blk"] = mv(MA, SA, "    {\n        const UnkPlayerColliFilter_80097E74 *f = &filter;\n        self = f;\n    }\n")
REPL["a_cast"] = mv(MA, SA, "    self = reinterpret_cast<const UnkPlayerColliFilter_80097E74 *>(reinterpret_cast<const u8 *>(&filter));\n")
REPL["a_beforerad"] = mv(mv(MA, SA, ""), RADL, SA + RADL)
REPL["a_beforept"] = mv(mv(MA, SA, ""), "    UnkCopyVector3_800091EC point;\n", SA + "    UnkCopyVector3_800091EC point;\n")
REPL["a_afterfilt"] = mv(mv(MA, SA, ""), "    filter.m_mask = 0x1A93;\n", "    filter.m_mask = 0x1A93;\n" + SA)
REPL["a_afterlift_reach"] = mv(mv(MA, SA, ""), "    float reach = radius;\n", SA + "    float reach = radius;\n")
_m = mirror(["world", "i", "self", "object", "node", "hits", "touched", "clear"], False)[0][1]
_loop = _m[_m.index("    for (i = 3;"):]
def pushout(params_first, decl_order, size_pragma):
    inl = ""
    if size_pragma:
        inl += "#pragma push\n#pragma inline_max_size(4096)\n"
    inl += ("static inline void PushOut(void *world, UnkCopyVector3_800091EC &point, %s, float radius, float reach, float lift) {\n" % params_first)
    d = {"i": "    int i;\n", "object": "    void *object;\n", "node": "    UnkColliContactNode_800587A0 *node;\n",
         "hits": "    CollisionResultList *hits;\n", "touched": "    void *touched;\n", "clear": "    bool clear;\n"}
    inl += "".join(d[k] for k in decl_order) + _loop + "}\n"
    if size_pragma:
        inl += "#pragma pop\n"
    inl += "\n"
    caller = """    void *world = fn_80020D40();
    UnkPlayerColliFilter_80097E74 filter;
    filter.m_mask = 0x1A93;
    filter.m_exclude = 0x40000;
    filter.m_player = *player;
    UnkCopyVector3_800091EC point;
    fn_800091EC(reinterpret_cast<Vec3f *>(&point), position);
    float radius = World(player->px)->m_radius;
    float reach = radius;
    reach += 1.0f;
    float lift = radius + s_skin;
    PushOut(world, point, &filter, radius, reach, lift);
"""
    return [(HEAD, inl + HEAD), (ORIG, caller)]
REPL["po1"] = pushout("const UnkPlayerColliFilter_80097E74 *self", ["i", "object", "node", "hits", "touched", "clear"], False)
REPL["po1p"] = pushout("const UnkPlayerColliFilter_80097E74 *self", ["i", "object", "node", "hits", "touched", "clear"], True)
E1 = "            AssignVector(line.m_end, *fn_8001E9BC(touched));\n"
E0 = "            AssignVector(line.m_start, reinterpret_cast<Vec3f &>(point));\n"
for nm in ("m_w_addr", "m_w_inl", "m_r_inl"):
    REPL[nm + "_e1"] = mv(REPL[nm], E1, "            fn_800091D0(&line.m_end, fn_8001E9BC(touched));\n")
    REPL[nm + "_e0"] = mv(REPL[nm], E0, "            fn_800091D0(&line.m_start, reinterpret_cast<Vec3f *>(&point));\n")
    REPL[nm + "_e01"] = mv(REPL[nm + "_e1"], E0, "            fn_800091D0(&line.m_start, reinterpret_cast<Vec3f *>(&point));\n")
BRK = "        if (clear) {\n            break;\n        }\n"
for ty in ("int", "u32", "u8", "bool"):
    for pos in ("top", "afterclear", "first"):
        b = mv(REPL["m_w_inl"], BRK, "        done = clear;\n        if (done) {\n            break;\n        }\n")
        if pos == "top":
            b = mv(b, "    bool clear;\n", "    bool clear;\n    %s done;\n" % ty)
        elif pos == "first":
            b = mv(b, "    void *world;\n", "    %s done;\n    void *world;\n" % ty)
        else:
            b = mv(b, "    void *object;\n", "    %s done;\n    void *object;\n" % ty)
        REPL["done_%s_%s" % (ty, pos)] = b
FH = 'extern "C" UnkCopyVector3_800091EC fn_80098224('
FT = "    return point;\n}\n\n/* Looks for an edge"
def prag(b, name, val="off"):
    return mv(mv(b, "    return point;\n", "    return point;\n"), "", "") + [(FH, "#pragma %s %s\n" % (name, val) + FH), (FT, "    return point;\n}\n#pragma %s reset\n\n/* Looks for an edge" % name)]
for nm in ("mw_pxl", "mw_pxtop", "ma_pxl", "ma_pxtop"):
    for p in ("opt_propagation", "opt_dead_assignments", "opt_common_subs", "opt_lifetimes"):
        REPL[nm + "_" + p] = prag(REPL[nm], p)
REPL["mw_da"] = prag(REPL["m_w_inl"], "opt_dead_assignments")
REPL["ma_da"] = prag(REPL["m_w_addr"], "opt_dead_assignments")
REPL["mr_pxl_da"] = prag(mv(REPL["m_r_inl"], RADL, "    PlayerBase *px = player->px;\n    float radius = World(px)->m_radius;\n"), "opt_dead_assignments")
