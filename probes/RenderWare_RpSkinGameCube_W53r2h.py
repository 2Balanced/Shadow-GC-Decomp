"""Wave 53 (R2): fn_8044F9E4's end sum: retail adds (instData + headerSize) + listsSize with the
list base as the first operand."""
import os
SCORE = ["fn_8044F9E4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
E0 = "    end = (u32)(instData + headerSize) + listsSize;\n"
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n"
assert E0 in _src and L0 in _src
REPL = {"cur": [],
 "e1": [(E0, "    end = listsSize + (u32)(instData + headerSize);\n")],
 "e2": [(E0, "    end = (u32)lists + listsSize;\n")],
 "e3": [(E0, "    end = listsSize + (u32)lists;\n")],
 "e4": [(L0 + E0, "    end = (u32)(instData + headerSize) + listsSize;\n" + L0)],
 "e5": [(L0 + E0, "    end = (u32)(lists = (R2DisplayList *)(instData + headerSize)) + listsSize;\n")],
 "e6": [(E0, "    end = (u32)(instData + headerSize);\n    end += listsSize;\n")],
}
