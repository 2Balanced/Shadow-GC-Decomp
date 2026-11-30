"""Wave 43: StageRouteDisplay's constructor - the cursor position as a temporary bound to a
reference parameter (retail's slots: a temporary made after the render pointer's), and the render
pointer's assignment."""
P = "            UnkCsdPosition_8036AE98 position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), &position);\n"
D = "void fn_8036AE70(CNode *node, const UnkCsdPosition_8036AE98 *position);\n"
DR = "void fn_8036AE70(CNode *node, const UnkCsdPosition_8036AE98 &position);\n"
DV = "void fn_8036AE70(CNode *node, UnkCsdPosition_8036AE98 position);\n"
REPL = {
 "ref_param": [(D, DR), (P, "            fn_8036AE70(cursor.Get(), fn_8036AE98(node.Get()));\n")],
 "ref_param_cur": [(D, DR), (P, "            CNode *target = cursor.Get();\n            fn_8036AE70(target, fn_8036AE98(node.Get()));\n")],
 "ref_param_named": [(D, DR), (P, "            UnkCsdPosition_8036AE98 position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), position);\n")],
 "val_param": [(D, DV), (P, "            fn_8036AE70(cursor.Get(), fn_8036AE98(node.Get()));\n")],
}
SCORE = ["__ct__17StageRouteDisplayFi"]
H = "    stageId = (stageId % 100) / 10;\n"
REPL.update({
 "pos_top": [(H, H + "    UnkCsdPosition_8036AE98 position;\n"), (P, "            position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), &position);\n")],
 "pos_first": [("    if (stageId >= 700) {\n        return;\n    }\n    stageId", "    UnkCsdPosition_8036AE98 position;\n    if (stageId >= 700) {\n        return;\n    }\n    stageId"), (P, "            position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), &position);\n")],
 "pos_loop": [("    while (i <= save->m_route.m_length) {\n", "    while (i <= save->m_route.m_length) {\n        UnkCsdPosition_8036AE98 position;\n"), (P, "            position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), &position);\n")],
 "pos_before_save": [("    UnkSaveData_800BB74C *save = fn_800BB74C();\n", "    UnkCsdPosition_8036AE98 position;\n    UnkSaveData_800BB74C *save = fn_800BB74C();\n"), (P, "            position = fn_8036AE98(node.Get());\n            fn_8036AE70(cursor.Get(), &position);\n")],
})
# The optimizer pragmas other wave 43 units closed with (scoped to the constructor), alone and on
# top of the two 2-row shapes (the render pointer as a const reference, the position as a
# temporary bound to a reference parameter).
CT = "StageRouteDisplay::StageRouteDisplay(int stageId) : StageBase::Base(0), m_project(0) {\n"
NX = "/* Not called anywhere (stripped by the linker): retail compiled the CSD header's inline RCPtr code\n"
O = "    m_render = fn_8004E24C(fn_80046178()->field_0x54);\n"
TR = "boost::shared_ptr<Render>"
CREF = [(O, "    {\n        const " + TR + " &render = fn_8004E24C(fn_80046178()->field_0x54);\n        m_render = render;\n    }\n")]
RPOS = [(D, DR), (P, "            fn_8036AE70(cursor.Get(), fn_8036AE98(node.Get()));\n")]


def prag(names=(), on=()):
    pre = "".join("#pragma %s off\n" % n for n in names) + "".join("#pragma %s on\n" % n for n in on)
    post = "".join("#pragma %s reset\n" % n for n in list(names) + list(on))
    return [(CT, pre + CT), (NX, post + NX)]


for base_name, base in (("", []), ("cref_", CREF), ("rpos_", RPOS)):
    for pname, p in (("cse", prag(["opt_common_subs"])), ("loopinv", prag(["opt_loop_invariants"])),
                     ("lifetimes", prag(["opt_lifetimes"])), ("ptr", prag(on=["opt_pointer_analysis"])),
                     ("prop", prag(["opt_propagation"])), ("cse_life", prag(["opt_common_subs", "opt_lifetimes"]))):
        REPL[base_name + pname] = base + p
