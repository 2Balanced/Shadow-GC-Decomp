"""Wave 42: StageRouteDisplay's constructor - the render pointer bound to a const reference (retail's
slots) with the member's address formed first."""
O = "    m_render = fn_8004E24C(fn_80046178()->field_0x54);\n"
T = "boost::shared_ptr<Render>"
C = "        const " + T + " &render = fn_8004E24C(fn_80046178()->field_0x54);\n"
REPL = {
 "dst_first": [(O, "    {\n        " + T + " *dst = &m_render;\n" + C + "        *dst = render;\n    }\n")],
 "dst_ref_first": [(O, "    {\n        " + T + " &dst = m_render;\n" + C + "        dst = render;\n    }\n")],
 "cref_assign_fn": [(O, "    {\n" + C + "        AssignRender42(m_render, render);\n    }\n"), ("StageRouteDisplay::StageRouteDisplay(int stageId)", "inline void AssignRender42(" + T + " &dst, const " + T + " &src) {\n    dst = src;\n}\n\nStageRouteDisplay::StageRouteDisplay(int stageId)")],
 "cref_this_ptr": [(O, "    {\n" + C + "        StageRouteDisplay *self = this;\n        self->m_render = render;\n    }\n")],
}
SCORE = ["__ct__17StageRouteDisplayFi"]
REPL = {
 "deref_addr": [(O, "    {\n" + C + "        m_render = *&render;\n    }\n")],
 "scast": [(O, "    {\n" + C + "        m_render = static_cast<const " + T + " &>(render);\n    }\n")],
 "if_bind": [(O, "    if (const " + T + " &render = fn_8004E24C(fn_80046178()->field_0x54)) {\n    }\n")],
 "cref_ptr_tmp": [(O, "    {\n        const " + T + " *render = &(const " + T + " &)fn_8004E24C(fn_80046178()->field_0x54);\n        m_render = *render;\n    }\n")],
 "cref_get": [(O, "    {\n" + C + "        m_render = render.get() ? render : render;\n    }\n")],
}
