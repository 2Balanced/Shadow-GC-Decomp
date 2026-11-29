"""Wave 42: fn_8043F70C (retail: loader r27, command r28, count r29, base r30, result r31) with
`#pragma opt_propagation off`, over the declaration orders of probes/Game_gcaxSnd_R4.py and the
statement shapes of _R5.py, plus a struct for the bank entries."""
import os
_r4 = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_gcaxSnd_R4.py"), encoding="utf-8").read(), _r4)
_r5 = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_gcaxSnd_R5.py"), encoding="utf-8").read(), _r5)
SCORE = ["fn_8043F70C"]
F = "int fn_8043F70C(GcaxLoader *loader) {\n"
END = "/* Takes a free player. */\n"
PRAG = [(F, "#pragma opt_propagation off\n" + F), (END, "#pragma opt_propagation reset\n" + END)]
REPL = {}
for k, v in list(_r4["REPL"].items()) + [("r5_" + k, v) for k, v in _r5["REPL"].items()]:
    REPL["p_" + k] = list(v) + PRAG
CONSTS = "    count = file[7] >> 4;\n"
REPL["const_file"] = [("    u32 *file;\n", "    const u32 *file;\n"), ("    u32 *command;\n", "    const u32 *command;\n"), ("    u32 *base;\n", "    const u32 *base;\n")]
REPL["p_const_file"] = REPL["const_file"] + PRAG
REPL["u8base"] = [("    u32 *base;\n", "    u8 *base;\n"), ("    base = command;\n", "    base = (u8 *)command;\n"),
                  ("(u8 *)base + command[2]", "base + command[2]"), ("(GcaxChunk *)((u8 *)base + command[2])", "(GcaxChunk *)(base + command[2])")]
CHK = "    error = GcaxCheckLoader(loader);\n"
BODY = """    if (loader == NULL) {
        error = 0x7000103;
    } else {
        for (i = 0; i < 64; i++) {
            if (loader == &lbl_805F1404->m_loaders[i]) {
                if (loader->m_used != 0) {
                    error = 0;
                    goto done;
                }
                break;
            }
        }
        error = 0x7000102;
    }
done:
"""
HEAD = _r4["HEAD"]
ORD = {
    "cur": HEAD,
    "o0": 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n',
    "o0i": 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n    int i;\n',
    "io0": 'int fn_8043F70C(GcaxLoader *loader) {\n    int i;\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n',
}
for k, h in ORD.items():
    hh = h if h.endswith("int i;\n") or "int i;\n" in h else h + "    int i;\n"
    REPL["paste_" + k] = [(HEAD, hh), (CHK, BODY)]
