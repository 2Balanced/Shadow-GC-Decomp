# Wave 44: RwFreeListFree (fn_8047FF50): W44c's declaration order (first, heapSize, block, end) with
# the used count in an inline helper (retail's `mr` of the count's zero into the index): the
# helper's parameter forms and declaration orders.
import os, itertools, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwFreeList_W44c.py")
_s = importlib.util.spec_from_file_location("w44c", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_8047FF50"]
base = _m.fn("fhbe", None, "iu", "sep", "init")
CNT = "                u32 i;\n                u32 used;\n\n                used = 0;\n                for (i = 0; i < heapSize; i++) {\n                    used += heap[i];\n                }\n                if (used == 0) {\n"
assert CNT in base
def helper(params, decl, loop, ret):
    P = {"hs": "const u8 *heap, u32 heapSize", "sh": "u32 heapSize, const u8 *heap", "bs": "const R5Link *block, u32 heapSize", "fl": "const R5FreeList *freeList, const R5Link *block"}[params]
    pre = {"hs": "", "sh": "", "bs": "    const u8 *heap = (const u8 *)(block + 1);\n", "fl": "    const u8 *heap = (const u8 *)(block + 1);\n    u32 heapSize = freeList->heapSize;\n"}[params]
    D = {"u": "    u32 used = 0;\n", "i": "    u32 i;\n"}
    L = {"idx": "    for (i = 0; i < heapSize; i++) {\n        used += heap[i];\n    }\n", "ptr": "    for (i = 0; i < heapSize; i++) {\n        used += *heap++;\n    }\n",
         "cnt": "    for (i = heapSize; i != 0; i--) {\n        used += *heap++;\n    }\n"}[loop]
    R = {"u32": ("u32", "    return used;\n"), "bool": ("RwBool", "    return used == 0;\n")}[ret]
    return "static %s BlockUsedBytes(%s) {\n" % (R[0], P) + pre + "".join(D[k] for k in decl) + "\n" + L + R[1] + "}\n\n"
CALL = {"hs": "heap, heapSize", "sh": "heapSize, heap", "bs": "block, heapSize", "fl": "freeList, block"}
REPL = {}
for params, decl, loop, ret in itertools.product(CALL, ("ui", "iu"), ("idx", "ptr", "cnt"), ("u32", "bool")):
    test = "                if (BlockUsedBytes(%s)%s) {\n" % (CALL[params], " == 0" if ret == "u32" else "")
    REPL["%s_%s_%s_%s" % (params, decl, loop, ret)] = [(_m.OLD, helper(params, decl, loop, ret) + base.replace(CNT, test))]
# strength reduction off around the helper and the function (retail indexes the bitmap by the
# counter in the unrolled loop)
for _k in ("hs_iu_idx_u32", "hs_iu_idx_bool", "sh_iu_idx_u32"):
    _o, _n = REPL[_k][0]
    REPL[_k + "_sr"] = [(_o, "#pragma opt_strength_reduction off\n" + _n + "#pragma opt_strength_reduction reset\n")]
