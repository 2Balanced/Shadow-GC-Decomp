"""Wave 51 (R1): fn_8044DE74's used-bone loop: types of i and id, the flag as a block local."""
import itertools
SCORE = ["fn_8044DE74"]
OLD = """        u32 i;
        u32 id;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
"""
REPL = {}
for ti, td in itertools.product(("u32", "s32", "int"), ("u32", "s32", "int")):
    REPL["%s_%s" % (ti, td)] = [(OLD, OLD.replace("        u32 i;\n        u32 id;\n", "        %s i;\n        %s id;\n" % (ti, td)))]
REPL["flagvar"] = [(OLD, OLD.replace("        u32 id;\n", "        u32 id;\n        s32 flag;\n").replace("            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n", "            flag = (node->flags >> 4) & 1;\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id, flag);\n"))]
REPL["flagvar2"] = [(OLD, OLD.replace("        u32 i;\n", "        s32 flag;\n        u32 i;\n").replace("            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n", "            flag = (node->flags >> 4) & 1;\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id, flag);\n"))]
