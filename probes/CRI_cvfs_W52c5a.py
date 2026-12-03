NL = chr(10)
OLD = """    if (found == NULL) {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
    }
"""
BODY = """        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
"""
REPL = {
 "emptythen": [(OLD, "    if (found != NULL) {\n    } else {\n" + BODY + "    }\n")],
 "gotoskip": [(OLD, "    if (found != NULL) {\n        goto skip;\n    }\n" + BODY + "skip:\n")],
 "gotoskip2": [(OLD, "    if (found == NULL) {\n" + BODY + "    } else {\n        goto skip;\n    }\nskip:\n")],
 "dowhile": [(OLD, "    do {\n        if (found != NULL) {\n            break;\n        }\n" + BODY.replace("\n        ", "\n            ").replace("        i =", "            i =", 1) + "    } while (0);\n")],
 "not": [(OLD, OLD.replace("if (found == NULL)", "if (!found)"))],
 "elseempty": [(OLD, OLD[:-6] + "    } else {\n    }\n")],
 "elsesemi": [(OLD, OLD[:-6] + "    } else {\n        ;\n    }\n")],
 "switch": [(OLD, "    switch (found == NULL) {\n    case 1:\n" + BODY + "        break;\n    default:\n        break;\n    }\n")],
 "switch0": [(OLD, "    switch ((s32)found) {\n    case 0:\n" + BODY + "        break;\n    default:\n        break;\n    }\n")],
}
SCORE = ["cvFsAddDev"]
REPL = {k: v for k, v in REPL.items() if k.startswith("switch0")}
for t in ["u32", "unsigned long", "unsigned int", "size_t"]:
    REPL["sw_" + t.replace(" ", "_")] = [(OLD, "    switch ((%s)found) {\n    case 0:\n" % t + BODY + "        break;\n    default:\n        break;\n    }\n")]
    REPL["swnd_" + t.replace(" ", "_")] = [(OLD, "    switch ((%s)found) {\n    case 0:\n" % t + BODY + "        break;\n    }\n")]
REPL = {}
REPL["g1"] = [(OLD, "    if (found == NULL) {\n        goto add;\n    }\n    goto check;\nadd:\n" + BODY + "check:\n")]
REPL["g2"] = [(OLD, "    if (found == NULL) {\n        goto add;\n    } else {\n        goto check;\n    }\nadd:\n" + BODY + "check:\n")]
REPL["g3"] = [(OLD, "    if (found != NULL) {\n        goto check;\n    } else {\n        goto add;\n    }\nadd:\n" + BODY + "check:\n")]
REPL["tern"] = [(OLD, "    if (found == NULL ? 1 : 0) {\n" + BODY + "    }\n")]
REPL["while"] = [(OLD, "    while (found == NULL) {\n" + BODY + "        break;\n    }\n")]
REPL["for"] = [(OLD, "    for (; found == NULL; ) {\n" + BODY + "        break;\n    }\n")]
REPL = {}
REPL["sw2"] = [(OLD, "    switch ((u32)found) {\n    case 0:\n" + BODY + "        break;\n    case 0xFFFFFFFF:\n        break;\n    }\n")]
REPL["sw_bool"] = [(OLD, "    switch (found == NULL) {\n    case 1:\n" + BODY + "        break;\n    }\n")]
REPL["sw_not"] = [(OLD, "    switch (!found) {\n    case 1:\n" + BODY + "        break;\n    }\n")]
REPL["sw_u16"] = [(OLD, "    switch ((u32)found != 0) {\n    case 0:\n" + BODY + "        break;\n    }\n")]
