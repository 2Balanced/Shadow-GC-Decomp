"""Wave 58 (R3): fn_804754F4 with the halving before the flat case's line in the source (the
0.5f constant's @N: retail's is 15 lower than ours, one line expansion)."""
SCORE = ["fn_804754F4"]
import re
SRC = open("src/RenderWare/Rt2dPath.c").read()
i = SRC.index("        if (flat) {\n            SubPathLinetoFlat(sub, &p[3]);\n        } else {\n")
j = SRC.index("            fn_804754F4(sub, right, depth);\n        }\n", i) + len("            fn_804754F4(sub, right, depth);\n        }\n")
OLD = SRC[i:j]
body = OLD[OLD.index("        } else {\n") + len("        } else {\n"):OLD.rindex("        }\n")]
NEW1 = "        if (!flat) {\n" + body + "        } else {\n            SubPathLinetoFlat(sub, &p[3]);\n        }\n"
REPL = {
    "notflat": [(OLD, NEW1)],
}
