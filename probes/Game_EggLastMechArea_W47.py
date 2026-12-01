"""Wave 47 (g3): fn_803349A0 with the opposite row/column as declared locals (trace: retail colours
ten, player, boss before the two opposite values, so these must be numbered below them)."""
SCORE = ["fn_803349A0"]
HEAD = '''extern "C" int fn_803349A0(UnkPart_80334C78 *part) {
    int player = part->m_area[0];
    int boss = part->m_area[1];
'''
OPP = '''    if (player == (4 - bossRow) * 10 + (4 - bossColumn)) {'''
TAIL = '''    return rows + Gap(playerColumn, bossColumn);
}
'''
REPL = {}
for prag in ["", "opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments"]:
    for ten in [False, True]:
        for decl in ["inline", "top"]:
            for oppform in ["sep", "ten"]:
                pre = "#pragma %s off\n" % prag if prag else ""
                post = "#pragma %s reset\n" % prag if prag else ""
                head = pre + HEAD
                if ten:
                    head = head.replace("{\n", "{\n    int ten = 10;\n", 1)
                if decl == "top":
                    head += "    int oppRow;\n    int oppColumn;\n"
                    d = ""
                else:
                    d = "int "
                if oppform == "sep":
                    opp = "    %soppRow = 4 - bossRow;\n    %soppColumn = 4 - bossColumn;\n    if (player == oppRow * 10 + oppColumn) {" % (d, d)
                else:
                    opp = "    %soppRow = (4 - bossRow) * 10;\n    %soppColumn = 4 - bossColumn;\n    if (player == oppRow + oppColumn) {" % (d, d)
                r = [(HEAD, head), (OPP, opp), (TAIL, TAIL + post)]
                if ten:
                    for v in ["boss / 10", "boss % 10", "player / 10", "player % 10"]:
                        r.append((v, v.replace("10", "ten")))
                REPL["%s_%d_%s_%s" % (prag or "none", ten, decl, oppform)] = r
