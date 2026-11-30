"""Wave 43: fn_8043F70C, loop body shapes (retail: result r31, base r30, count r29, command r28,
loader r27; status pre-set to -1 in r4)."""
import itertools
SCORE = ["fn_8043F70C"]
SRC = open("src/Game/gcaxSnd.c", encoding="utf-8").read()
s = SRC.index("int fn_8043F70C(GcaxLoader *loader) {")
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
DECL = {
    "cur": "    int error;\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result;\n    int count;\n",
    "o0": "    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n",
}
CALLS = """        switch ((command[0] >> 24) & 0xF) {
        case 1:
            status = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
            break;
        case 4:
            status = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
            break;
        }
"""
def body(cont, stat, tail):
    b = "        int status;\n        int bank;\n"
    inner = ""
    if stat == "before_bank":
        inner += "        status = -1;\n        bank = (command[1] >> 24) & 0xF;\n"
    else:
        inner += "        bank = (command[1] >> 24) & 0xF;\n        status = -1;\n"
    inner += CALLS
    if tail == "break":
        inner += "        if (status < 0) {\n            result = 0x9000101;\n            break;\n        }\n        command += 4;\n"
    elif tail == "goto":
        inner += "        if (status < 0) {\n            result = 0x9000101;\n            goto done;\n        }\n        command += 4;\n"
    else:  # else-advance
        inner += "        if (status < 0) {\n            result = 0x9000101;\n            break;\n        } else {\n            command += 4;\n        }\n"
    if cont == "continue":
        return b + "        if (command[1] == 0xFFFFFFFF) {\n            continue;\n        }\n" + inner
    return b + "        if (command[1] != 0xFFFFFFFF) {\n" + "".join("    " + l + "\n" for l in inner.splitlines()) + "        }\n"
def make(decl, loop, cont, stat, tail):
    head = "int fn_8043F70C(GcaxLoader *loader) {\n" + DECL[decl]
    pre = FN[FN.index("    if (lbl_805F1404 == NULL) {"):FN.index("    result = 0;\n")]
    if loop == "while":
        lp = "    result = 0;\n    count = file[7] >> 4;\n    while (count-- > 0) {\n"
    else:
        lp = "    result = 0;\n    for (count = file[7] >> 4; count-- > 0;) {\n"
    end = "    }\n" + ("done:\n" if tail == "goto" else "") + "    return result;\n}\n"
    return head + pre + lp + body(cont, stat, tail) + end
REPL = {}
for decl, loop, cont, stat, tail in itertools.product(DECL, ("while", "for"), ("continue", "wrap"), ("before_bank", "after_bank"), ("break", "goto", "else")):
    REPL["_".join((decl, loop, cont, stat, tail))] = [(FN, make(decl, loop, cont, stat, tail))]
