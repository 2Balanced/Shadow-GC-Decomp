# Wave 44: the memory close (fn_8048038C): retail loads the first free list ahead of the loop.
SCORE = ["fn_8048038C"]
OLD = """    while (lbl_805F1570.next != &lbl_805F1570) {
        fn_8047FCDC((R5FreeList *)((u8 *)lbl_805F1570.next - 0x1C));
    }
"""
C = "        fn_8047FCDC((R5FreeList *)((u8 *)link - 0x1C));\n"
REPL = {
 "for": [(OLD, "    R5Link *link;\n\n    for (link = lbl_805F1570.next; link != &lbl_805F1570; link = lbl_805F1570.next) {\n" + C + "    }\n")],
 "whileassign": [(OLD, "    R5Link *link;\n\n    while ((link = lbl_805F1570.next) != &lbl_805F1570) {\n" + C + "    }\n")],
 "endvar": [(OLD, "    R5Link *link;\n    R5Link *end;\n\n    end = &lbl_805F1570;\n    link = lbl_805F1570.next;\n    while (link != end) {\n" + C + "        link = lbl_805F1570.next;\n        end = &lbl_805F1570;\n    }\n")],
 "endvar2": [(OLD, "    R5Link *link;\n    R5Link *end;\n\n    link = lbl_805F1570.next;\n    end = &lbl_805F1570;\n    while (link != end) {\n" + C + "        link = lbl_805F1570.next;\n        end = &lbl_805F1570;\n    }\n")],
 "fl": [(OLD, "    R5Link *link;\n\n    for (link = lbl_805F1570.next; link != &lbl_805F1570; link = lbl_805F1570.next) {\n        R5FreeList *freeList = (R5FreeList *)((u8 *)link - 0x1C);\n\n        fn_8047FCDC(freeList);\n    }\n")],
}
# the dead `li r0,0` retail has ahead of the first load
L = "    for (link = lbl_805F1570.next; link != &lbl_805F1570; link = lbl_805F1570.next) {\n"
REPL["fl_fn0"] = [(OLD, "    R5Link *link;\n    R5FreeList *freeList = 0;\n\n" + L + "        freeList = (R5FreeList *)((u8 *)link - 0x1C);\n        fn_8047FCDC(freeList);\n    }\n")]
REPL["fl_fn"] = [(OLD, "    R5Link *link;\n    R5FreeList *freeList;\n\n" + L + "        freeList = (R5FreeList *)((u8 *)link - 0x1C);\n        fn_8047FCDC(freeList);\n    }\n")]
REPL["fl_res"] = [(OLD, "    R5Link *link;\n    RwBool result = 0;\n\n" + L + "        R5FreeList *freeList = (R5FreeList *)((u8 *)link - 0x1C);\n\n        result = fn_8047FCDC(freeList);\n    }\n")]
REPL["fl_while"] = [(OLD, "    R5Link *link;\n\n    link = lbl_805F1570.next;\n    while (link != &lbl_805F1570) {\n        R5FreeList *freeList = (R5FreeList *)((u8 *)link - 0x1C);\n\n        fn_8047FCDC(freeList);\n        link = lbl_805F1570.next;\n    }\n")]
FL = REPL["fl"][0][1]
TAIL = "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F156C = 0;\n    lbl_805F1568 = 0;\n"
REPL["z1"] = [(OLD, "    s32 zero = 0;\n" + FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F156C = (R5FreeList *)zero;\n    lbl_805F1568 = zero;\n")]
REPL["z2"] = [(OLD, FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F1568 = 0;\n    lbl_805F156C = 0;\n")]
REPL["z3"] = [(OLD, FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F1568 = (s32)(lbl_805F156C = 0);\n")]
REPL["z4"] = [(OLD, "    lbl_805F1568 = 0;\n" + FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F156C = 0;\n")]
REPL["z5"] = [(OLD, "    R5FreeList *freeLists = lbl_805F156C;\n" + FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F156C = 0;\n    lbl_805F1568 = 0;\n")]
REPL["z6"] = [(OLD, "    s32 open = 0;\n" + FL), (TAIL, "    fn_8047FCDC(lbl_805F156C);\n    lbl_805F156C = 0;\n    lbl_805F1568 = open;\n")]
H = "void fn_8048038C(void) {"
for _k in ("fl", "z1", "z6", "fl_res", "fl_fn0"):
    for _pn, _pl in (("da", ["opt_dead_assignments"]), ("prop", ["opt_propagation"]), ("both", ["opt_dead_assignments", "opt_propagation"]), ("dc", ["opt_dead_code"]), ("life", ["opt_lifetimes"])):
        REPL["%s_%s" % (_k, _pn)] = REPL[_k] + [(H, "".join("#pragma %s off\n" % p for p in _pl) + H)]
