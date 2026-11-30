"""Wave 43: fn_8043F70C morphed toward the shape that gives retail's registers in a scratch test
(result r31, base r30, count r29, command r28, loader r27)."""
SCORE = ["fn_8043F70C"]
HEAD = 'int fn_8043F70C(GcaxLoader *loader) {\n    int error;\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result;\n    int count;\n'
O0 = 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n'
O0SB = 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n    int status;\n    int bank;\n'
LOOPHEAD = "        int status;\n        int bank;\n"
SW = """        switch ((command[0] >> 24) & 0xF) {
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
IFS = """        if (((command[0] >> 24) & 0xF) == 1) {
            status = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
        } else if (((command[0] >> 24) & 0xF) == 4) {
            status = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
        }
"""
CHK = "    error = GcaxCheckLoader(loader);\n    if (error != 0) {\n        return error;\n    }\n"
REPL = {
    "o0": [(HEAD, O0)],
    "o0_sb_top": [(HEAD, O0SB), (LOOPHEAD, "")],
    "o0_ifs": [(HEAD, O0), (SW, IFS)],
    "o0_nochk": [(HEAD, O0), (CHK, "")],
    "o0_nosw": [(HEAD, O0), (SW, "        status = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,\n                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);\n")],
}
STAT = "        status = -1;\n"
SWH = "        switch ((command[0] >> 24) & 0xF) {\n"
CASE4 = """        case 4:
            status = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
            break;
        }
"""
REPL["o0_default"] = [(HEAD, O0), (STAT, ""), (CASE4, CASE4[:-10] + "        default:\n            status = -1;\n            break;\n        }\n")]
REPL["o0_type"] = [(HEAD, O0), (LOOPHEAD, "        int status;\n        int bank;\n        int type;\n"), (SWH, "        type = (command[0] >> 24) & 0xF;\n        switch (type) {\n")]
REPL["o0_cases41"] = [(HEAD, O0), (SW, """        switch ((command[0] >> 24) & 0xF) {
        case 4:
            status = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
            break;
        case 1:
            status = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
            break;
        }
""")]
REPL["o0_more_cases"] = [(HEAD, O0), (CASE4, CASE4[:-10] + "        case 0:\n        case 2:\n        case 3:\n            break;\n        }\n")]
REPL["o0_ifelse"] = [(HEAD, O0), (SW, """        if (((command[0] >> 24) & 0xF) == 4) {
            status = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
        } else if (((command[0] >> 24) & 0xF) == 1) {
            status = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                                 loader->m_callbackData, lbl_805F1404->m_loaderWait);
        }
""")]
BANK = "        bank = (command[1] >> 24) & 0xF;\n"
REPL["o0_stat_after_bank"] = [(HEAD, O0), (STAT, ""), (BANK, BANK + STAT)]
REPL["o0_default_break"] = [(HEAD, O0), (CASE4, CASE4[:-10] + "        default:\n            break;\n        }\n")]
REPL["o0_default_both"] = [(HEAD, O0), (CASE4, CASE4[:-10] + "        default:\n            status = -1;\n            break;\n        }\n")]
REPL["o0_stat_init"] = [(HEAD, O0), (STAT, ""), (LOOPHEAD, "        int status = -1;\n        int bank;\n")]
REPL["o0_default_first"] = [(HEAD, O0), (STAT, ""), (SWH, SWH + "        default:\n            status = -1;\n            break;\n")]
REPL["cur_default"] = [(STAT, ""), (CASE4, CASE4[:-10] + "        default:\n            status = -1;\n            break;\n        }\n")]
REPL["o0_bank_first"] = [(HEAD, O0), (LOOPHEAD, "        int bank;\n        int status;\n")]
REPL["o0_stat_err"] = [(HEAD, O0), (STAT, "        status = error - 1;\n")]
REPL["o0_default_stat_err"] = [(HEAD, O0), (STAT, "        status = error - 1;\n"), (CASE4, CASE4[:-10] + "        default:\n            break;\n        }\n")]
REPL["o0_goto_check"] = [(HEAD, O0), (SW, SW.replace("            break;\n        case 4", "            goto check;\n        case 4").replace("            break;\n        }\n", "            goto check;\n        }\n") + "    check:\n")]
SWR = """        switch ((command[0] >> 24) & 0xF) {
        case 1: {
            int ret = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                                  loader->m_callbackData, lbl_805F1404->m_loaderWait);
            status = ret;
            break;
        }
        case 4: {
            int ret = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                                  loader->m_callbackData, lbl_805F1404->m_loaderWait);
            status = ret;
            break;
        }
        }
"""
REPL["o0_ret"] = [(HEAD, O0), (SW, SWR)]
REPL["cur_ret"] = [(SW, SWR)]
SWR2 = """        switch ((command[0] >> 24) & 0xF) {
        case 1:
            ret = fn_8043B05C(bank, (u8 *)base + command[2], loader->m_callback,
                              loader->m_callbackData, lbl_805F1404->m_loaderWait);
            status = ret;
            break;
        case 4:
            ret = fn_8043AF64(bank, (GcaxChunk *)((u8 *)base + command[2]), loader->m_callback,
                              loader->m_callbackData, lbl_805F1404->m_loaderWait);
            status = ret;
            break;
        }
"""
REPL["o0_ret_body"] = [(HEAD, O0), (LOOPHEAD, "        int status;\n        int bank;\n        int ret;\n"), (SW, SWR2)]
REPL["o0_ret_body2"] = [(HEAD, O0), (LOOPHEAD, "        int ret;\n        int status;\n        int bank;\n"), (SW, SWR2)]
REPL["o0_ret_chain"] = [(HEAD, O0), (LOOPHEAD, "        int status;\n        int bank;\n        int ret;\n"), (SW, SWR2.replace("            ret = fn_8043B05C(", "            status = ret = fn_8043B05C(").replace("            ret = fn_8043AF64(", "            status = ret = fn_8043AF64(").replace("            status = ret;\n", ""))]
