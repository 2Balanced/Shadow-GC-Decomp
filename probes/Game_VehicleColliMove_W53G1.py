"""Wave 53 (agent G1): Settle's inner AcceptHit address as a declared local, in forms that might
let GC/2.7 coalesce the lis/addi into it."""
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
TOP = "    void *world;\n    int i;\n"
IT = "        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(&list)); (node"
CALL = "fn_80021E24(world, &line, 1, 2, AcceptHit, self)"
CALLA = "fn_80021E24(world, &line, 1, 2, accept, self)"
D_AFTER = (TOP, "    void *world;\n    UnkCollisionFilter_80021934 accept;\n    int i;\n")
D_BEFORE = (TOP, "    UnkCollisionFilter_80021934 accept;\n    void *world;\n    int i;\n")
CLR = "        clear = true;\n"
def v(decl, where):
    r = [decl, (CALL, CALLA)]
    if where == "it":
        r.append((IT, "        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));\n        accept = AcceptHit;\n        for (; (node"))
    elif where == "clr":
        r.append((CLR, "        accept = AcceptHit;\n        clear = true;\n"))
    elif where == "clr2":
        r.append((CLR, "        clear = true;\n        accept = AcceptHit;\n"))
    elif where == "forinit":
        r.append((IT, "        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));\n        for (accept = AcceptHit; (node"))
    elif where == "top":
        r.append(("        UnkHitList_800270CC list;\n", "        accept = AcceptHit;\n        UnkHitList_800270CC list;\n"))
    return r
REPL = {"base": []}
for dn, d in (("a", D_AFTER), ("b", D_BEFORE)):
    for w in ("it", "clr", "clr2", "forinit", "top"):
        REPL[dn + "_" + w] = v(d, w)
BODY = "            touched = node->m_object;\n"
for dn, d in (("a", D_AFTER), ("b", D_BEFORE)):
    REPL[dn + "_body"] = [d, (CALL, CALLA), (BODY, "            accept = AcceptHit;\n" + BODY)]
    REPL[dn + "_body2"] = [d, (CALL, CALLA), (BODY, BODY + "            accept = AcceptHit;\n")]
    REPL[dn + "_arg"] = [d, (CALL, "fn_80021E24(world, &line, 1, 2, accept = AcceptHit, self)")]
    REPL[dn + "_it_cs"] = v(d, "it") + [("static UnkCopyVector3_800091EC Settle(", "#pragma opt_common_subs off\nstatic UnkCopyVector3_800091EC Settle("), ("    return point;\n}\n\nUnkVehicleColliMove_8033377C::UnkVehicleColliMove_8033377C", "    return point;\n}\n#pragma opt_common_subs reset\n\nUnkVehicleColliMove_8033377C::UnkVehicleColliMove_8033377C")]
    REPL[dn + "_it_li"] = v(d, "it") + [("static UnkCopyVector3_800091EC Settle(", "#pragma opt_loop_invariants off\nstatic UnkCopyVector3_800091EC Settle("), ("    return point;\n}\n\nUnkVehicleColliMove_8033377C::UnkVehicleColliMove_8033377C", "    return point;\n}\n#pragma opt_loop_invariants reset\n\nUnkVehicleColliMove_8033377C::UnkVehicleColliMove_8033377C")]
OUTER = "fn_80021CA4(world, &sphere, 1, 2, AcceptHit, self, &list)"
for dn, d in (("a", D_AFTER), ("b", D_BEFORE)):
    # two webs of one variable: the outer call's address first, the inner loop's second
    REPL[dn + "_2w_top"] = v(d, "it") + [("    self = SettleFilter(&filter);\n", "    self = SettleFilter(&filter);\n    accept = AcceptHit;\n"), (OUTER, "fn_80021CA4(world, &sphere, 1, 2, accept, self, &list)")]
    REPL[dn + "_2w_loop"] = v(d, "it") + [("        UnkSphere_80021C04 sphere;\n", "        UnkSphere_80021C04 sphere;\n        accept = AcceptHit;\n"), (OUTER, "fn_80021CA4(world, &sphere, 1, 2, accept, self, &list)")]
# the object variable reused for the address
REPL["obj"] = [(IT, "        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));\n        object = (void *)AcceptHit;\n        for (; (node"), (CALL, "fn_80021E24(world, &line, 1, 2, (UnkCollisionFilter_80021934)object, self)")]
REPL["touched"] = [(IT, "        UnkColliContactIter_8001EDFC it(fn_8001EE04(&list));\n        touched = (void *)AcceptHit;\n        for (; (node"), (CALL, "fn_80021E24(world, &line, 1, 2, (UnkCollisionFilter_80021934)touched, self)")]
