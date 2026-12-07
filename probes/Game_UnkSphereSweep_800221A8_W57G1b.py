"""Wave 57 (agent G1): fn_800221A8 (125 rows). Its sibling fn_80024AC8 (Game/UnkSphereTriangle,
the sphere at rest; matched in wave 54) has the same planes and results loops: those loops written
as fn_80024AC8 has them. Results: pl1 (the planes loop as fn_80024AC8's: plane and end as loop
variables, the normal and point read into locals inside the test) 112 rows, the loop's r3/r4 now
retail's, @N 4 fewer (kept); pl1rl1 (also the results loop's node local) 112; pl3 120; pl2, rl1
125."""
SCORE = ["fn_800221A8"]
PL = """        PlaneIter it;
        for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {
            PlaneNode *plane = it.m_node;
            /* the plane's point, y first (the order the float registers give) */
            float py = plane->m_point.y;
            float px = plane->m_point.x;
            float pz = plane->m_point.z;
            if (plane->m_normal.x * (v[0]->x - px) + plane->m_normal.y * (v[0]->y - py) +
                        plane->m_normal.z * (v[0]->z - pz) <
                    0.0001f &&
                plane->m_normal.x * (v[1]->x - px) + plane->m_normal.y * (v[1]->y - py) +
                        plane->m_normal.z * (v[1]->z - pz) <
                    0.0001f &&
                plane->m_normal.x * (v[2]->x - px) + plane->m_normal.y * (v[2]->y - py) +
                        plane->m_normal.z * (v[2]->z - pz) <
                    0.0001f) {
                return false;
            }
        }
"""
PL1 = """        PlaneIter it;
        PlaneNode *plane;
        PlaneIter end;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {
            float ny;
            float nx;
            float nz;
            float py;
            float px;
            float pz;
            if ((nx = plane->m_normal.x) * (v[0]->x - (px = plane->m_point.x)) + (ny = plane->m_normal.y) * (v[0]->y - (py = plane->m_point.y)) +
                        (nz = plane->m_normal.z) * (v[0]->z - (pz = plane->m_point.z)) < 0.0001f &&
                nx * (v[1]->x - px) + ny * (v[1]->y - py) + nz * (v[1]->z - pz) < 0.0001f &&
                nx * (v[2]->x - px) + ny * (v[2]->y - py) + nz * (v[2]->z - pz) < 0.0001f) {
                return false;
            }
        }
"""
PL2 = PL1.replace("""        PlaneIter it;
        PlaneNode *plane;
        PlaneIter end;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {
""", """        PlaneIter it;
        for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {
            PlaneNode *plane = it.m_node;
""")
PL3 = PL.replace("""        PlaneIter it;
        for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {
            PlaneNode *plane = it.m_node;
""", """        PlaneIter it;
        PlaneNode *plane;
        PlaneIter end;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {
""")
RL = """        ResultIter it;
        for (it = fn_8001EDFC(fn_8001EE04(results)); it.m_node != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = it.m_node->m_shape;
            if (shape->m_priority == -1) {
                if (it.m_node->m_hit != 0) {
                    const Vec3f *p = fn_8001E9BC(it.m_node->m_hit);
"""
RL1 = """        ResultIter it;
        CollisionResult *node;
        for (it = fn_8001EDFC(fn_8001EE04(results)); (node = it.m_node) != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = node->m_shape;
            if (shape->m_priority == -1) {
                if (node->m_hit != 0) {
                    const Vec3f *p = fn_8001E9BC(node->m_hit);
"""
RC = """                UnkColliHit_8002686C *hit = it.m_node->m_hit;"""
RC1 = """                UnkColliHit_8002686C *hit = node->m_hit;"""
REPL = {"cur": []}
REPL["pl1"] = [(PL, PL1)]
REPL["pl2"] = [(PL, PL2)]
REPL["pl3"] = [(PL, PL3)]
REPL["rl1"] = [(RL, RL1), (RC, RC1)]
REPL["pl1rl1"] = [(PL, PL1), (RL, RL1), (RC, RC1)]
REPL["pl3rl1"] = [(PL, PL3), (RL, RL1), (RC, RC1)]
