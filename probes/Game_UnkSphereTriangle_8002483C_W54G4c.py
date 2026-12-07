"""Wave 54 (agent G4): fn_80024AC8: the result node taken in the loop condition, the plane's
normal as &point + 1, the plane loop's compare."""
SCORE = ["fn_80024AC8"]
NODE = [("""        for (it = ResultIter(fn_8001EE04(results)); it.m_node != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = it.m_node->m_shape;""", """        CollisionResult *node;
        for (it = ResultIter(fn_8001EE04(results)); (node = it.m_node) != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = node->m_shape;"""),
        ("if (it.m_node->m_hit != 0) {\n                        const Vec3f *p = fn_8001E9BC(it.m_node->m_hit);",
         "if (node->m_hit != 0) {\n                        const Vec3f *p = fn_8001E9BC(node->m_hit);")] + \
       [("UnkColliHit_8002686C *hit = it.m_node->m_hit;", "UnkColliHit_8002686C *hit = node->m_hit;")]
PP1 = [("fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_normal)", "fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_point + 1)")]
PPL = [("""            } else if (fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_normal)) {""",
        """            } else {
                const Vec3f *pp = &plane->m_point;
                if (fn_8002483C(v[0], &normal, pp, pp + 1)) {
                    return false;
                }
            }
            if (0) {""")]
REPL = {"cur": [], "node": NODE, "pp1": PP1, "ppl": PPL, "node_pp1": NODE + PP1}
