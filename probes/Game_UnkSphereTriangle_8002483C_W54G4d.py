"""Wave 54 (agent G4): fn_80024AC8: the plane loop's condition."""
SCORE = ["fn_80024AC8"]
C0 = "for (it = fn_80023AF0(planes); (plane = it.m_node) != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {"
REPL = {"cur": [],
        "swap": [(C0, "for (it = fn_80023AF0(planes); fn_80023AA0(planes).m_node != (plane = it.m_node); fn_80023ADC(&it, 0)) {")],
        "body": [(C0, "for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {\n            plane = it.m_node;")],
        "endvar": [(C0, "PlaneIter end;\n        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {")],
        "comma": [(C0, "for (it = fn_80023AF0(planes); plane = it.m_node, plane != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {")],
        "bodydecl": [(C0, "for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {\n            PlaneNode *plane = it.m_node;"), ("        PlaneNode *plane;\n        for", "        for")],
        }
