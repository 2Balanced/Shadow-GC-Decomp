"""Wave 43: MemoryCard::PollOpen's request switch.  Retail's tree (test 3, then 2 below it, then 6
above it) needs the 2, 3, 6 and default arms to be separate blocks when the switch is lowered;
these variants give them statements that survive the front end but that the optimizer can remove
later (dead stores, a constant at the join), and the switch inside an inline predicate."""
F = "PollOpen__10MemoryCardFv"
SCORE = [F]
OLD = """        switch (m_request) {
        case 2:
        case 3:
        case 6:
        default:
            m_result = 2;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
"""
FN = "void MemoryCard::PollOpen() {\n    s32 result;\n"
REPL = {}

# a constant assigned in each arm, used after the fall-through
REPL["code_fall"] = [(FN, FN + "    s32 code;\n"), (OLD, """        switch (m_request) {
        case 2:
            code = 2;
        case 3:
            code = 2;
        case 6:
            code = 2;
        default:
            code = 2;
            m_result = code;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
REPL["code_break"] = [(FN, FN + "    s32 code;\n"), (OLD, """        switch (m_request) {
        case 2:
            code = 2;
            break;
        case 3:
            code = 2;
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            return;
        case 6:
            code = 2;
            break;
        default:
            code = 2;
            break;
        }
        m_result = code;
        Fail();
""")]
# a dead local store in each arm, falling through to the failure
REPL["dead_fall"] = [(FN, FN + "    s32 dead;\n"), (OLD, """        switch (m_request) {
        case 2:
            dead = 2;
        case 3:
            dead = 3;
        case 6:
            dead = 6;
        default:
            m_result = 2;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
REPL["dead_fall_res"] = [(OLD, """        switch (m_request) {
        case 2:
            result = 2;
        case 3:
            result = 3;
        case 6:
            result = 6;
        default:
            m_result = 2;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
# the code through a local assigned in the arms (separate blocks with a constant at the join)
REPL["code_arms"] = [(FN, FN + "    s32 code;\n"), (OLD, """        switch (m_request) {
        case 2:
            code = 2;
            goto fail;
        case 3:
            code = 2;
            goto fail;
        case 6:
            code = 2;
            goto fail;
        default:
            code = 2;
        fail:
            m_result = code;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
# the switch in an inline predicate
PRED = """inline bool MemoryCardIsStatusRequest_(s32 request) {
    switch (request) {
    case 2:
        return false;
    case 3:
        return false;
    case 4:
    case 5:
        return true;
    case 6:
        return false;
    }
    return false;
}
"""
REPL["pred"] = [("void MemoryCard::PollOpen() {", PRED + "void MemoryCard::PollOpen() {"), (OLD, """        if (!MemoryCardIsStatusRequest_(m_request)) {
            m_result = 2;
            Fail();
        } else {
            SetCommand(CMD_GET_STATUS);
        }
""")]
# the arms storing m_result each, Fail shared
REPL["store_each"] = [(OLD, """        switch (m_request) {
        case 2:
            m_result = 2;
            goto fail;
        case 3:
            m_result = 2;
            goto fail;
        case 6:
            m_result = 2;
            goto fail;
        default:
            m_result = 2;
        fail:
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
# the same with optimizer passes off for the function, so that the arms survive until lowering
FD = "void MemoryCard::PollOpen() {"
ND = "bool MemoryCard::StartGetStatus() {"
for base in ("code_fall", "dead_fall", "dead_fall_res", "code_arms", "code_break"):
    for prs in (["opt_dead_assignments"], ["opt_propagation"], ["opt_dead_code"], ["opt_dead_assignments", "opt_propagation"],
                ["opt_common_subs"], ["opt_lifetimes"]):
        pre = "".join("#pragma %s off\n" % p for p in prs)
        post = "".join("#pragma %s reset\n" % p for p in prs)
        REPL[base + "_" + "_".join(p[4:8] for p in prs)] = REPL[base] + [(FD, pre + FD), (ND, post + ND)]
PR = [(FD, "#pragma opt_dead_assignments off\n#pragma opt_propagation off\n" + FD), (ND, "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n" + ND)]
REPL["nat_plain"] = PR
REPL["nat_empty"] = PR + [(OLD, OLD.replace("        case 2:\n", "        case 2:\n            ;\n").replace("        case 3:\n", "        case 3:\n            ;\n").replace("        case 6:\n", "        case 6:\n            ;\n"))]
REPL["nat_sep"] = PR + [(OLD, """        switch (m_request) {
        case 2:
            m_result = 2;
            Fail();
            break;
        case 3:
            m_result = 2;
            Fail();
            break;
        case 6:
            m_result = 2;
            Fail();
            break;
        default:
            m_result = 2;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
REPL["res_self"] = PR + [(OLD, OLD.replace("        case 2:\n", "        case 2:\n            result = result;\n").replace("        case 3:\n", "        case 3:\n            result = result;\n").replace("        case 6:\n", "        case 6:\n            result = result;\n"))]
REPL["res_zero"] = PR + [(OLD, OLD.replace("        case 2:\n", "        case 2:\n            result = 0;\n").replace("        case 3:\n", "        case 3:\n            result = 0;\n").replace("        case 6:\n", "        case 6:\n            result = 0;\n"))]
REPL["code_init"] = PR + [(FN, FN + "    s32 code;\n"), (OLD, """        switch (m_request) {
        case 2:
            code = 2;
        case 3:
            code = 2;
        case 6:
            code = 2;
        default:
            m_result = 2;
            Fail();
            break;
        case 4:
        case 5:
            SetCommand(CMD_GET_STATUS);
            break;
        }
""")]
