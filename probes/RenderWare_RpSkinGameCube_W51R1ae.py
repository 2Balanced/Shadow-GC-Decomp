"""Wave 51 (R1): the list block as a later web of the instance-data pointer (fn_8044F9E4: retail
adds into a temporary and copies it back into instData's register; fn_80450938: the cursor's
strength-reduced copy coalesced with a declared variable)."""
import os
SCORE = ["fn_8044F9E4", "fn_80450938"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
def fn(sig):
    a = _src.index(sig)
    return _src[a:_src.index("\n}\n", a) + 3]
F9 = fn("R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n")
F09 = fn("R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n")
def sub(f, pairs):
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b)
    return f
LA = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)lists + listsSize;\n"
F9_inst = sub(F9, [(LA, "    instData += headerSize;\n    end = (u32)instData + listsSize;\n"),
                   ("(u8 *)&lists[i]", "(u8 *)&((R2DisplayList *)instData)[i]")])
F9_dead = sub(F9, [("    fn_8044EEAC(geometry, &vertexData, &meshData);\n", "    lists = NULL;\n    fn_8044EEAC(geometry, &vertexData, &meshData);\n")])
B9 = [("        fn_8046B0E0((u8 *)lists, i, listSize, data);\n", "        fn_8046B0E0((u8 *)&lists[i], i, listSize, data);\n"),
      ("        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n", "        fn_8046E594(desc, (u8 *)&lists[i], (u32 *)indices,\n"),
      ("        lists++;\n", "")]
F09_idx = sub(F09, B9)
F09_dead = sub(F09_idx, [("    skin = fn_8044CCAC(geometry);\n", "    lists = NULL;\n    skin = fn_8044CCAC(geometry);\n")])
F09_inst = sub(F09_idx, [(LA, "    instData += headerSize;\n    end = (u32)instData + listsSize;\n"), ("(u8 *)&lists[i]", "(u8 *)&((R2DisplayList *)instData)[i]")])
REPL = {
 "f9_inst": [(F9, F9_inst)],
 "f9_dead": [(F9, F9_dead)],
 "09_dead": [(F09, F09_dead)],
 "09_inst": [(F09, F09_inst)],
}
F9_cse = sub(F9, [(LA, "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n")])
F9_cse2 = sub(F9, [(LA, "    end = (u32)(instData + headerSize) + listsSize;\n    lists = (R2DisplayList *)(instData + headerSize);\n")])
REPL = {"f9_cse": [(F9, F9_cse)], "f9_cse2": [(F9, F9_cse2)]}
