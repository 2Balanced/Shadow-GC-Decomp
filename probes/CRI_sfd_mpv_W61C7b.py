# wave 61 C7: fn_803F770C, code = 0 in a basic block of its own between the c1.len check and the
# head search (so pass 0 cannot order it after mr r4 and code interferes with the check's c1.len
# load), hoping a later block merge puts its li back into the head block as retail has it.
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
HEAD0 = "    code = 0;\n    if (si.c1.len == 0) {\n        return 0;\n    }\n"
assert _T.count(HEAD0) == 1
REPL = {
    "else": [(HEAD0, "    if (si.c1.len == 0) {\n        return 0;\n    } else {\n        code = 0;\n    }\n")],
    "goto": [(HEAD0, "    if (si.c1.len == 0) {\n        return 0;\n    }\n    code = 0;\n    goto head;\nhead:\n")],
    "dowhile": [(HEAD0, "    if (si.c1.len == 0) {\n        return 0;\n    }\n    do {\n        code = 0;\n    } while (0);\n")],
    "ifnz": [(HEAD0, "    if (si.c1.len != 0) {\n        code = 0;\n    } else {\n        return 0;\n    }\n")],
}
# Results: else 15, goto 15, dowhile 15 (the block is merged into the head before pass 0); ifnz 4
# (475): `if (si.c1.len != 0) { code = 0; } else { return 0; }` keeps code's li in a block of its
# own (li r30,0; b head) and every register is retail's (code r30: the c1.len value is live across
# that block, the 27th neighbour), but the block stays apart to the end (no merge after colouring),
# so the layout differs: beq/li/b where retail has bne and the li in the head block.
