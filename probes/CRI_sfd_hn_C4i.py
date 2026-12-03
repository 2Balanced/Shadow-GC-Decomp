exec(open("probes/CRI_sfd_hn_C4f.py").read())
G0 = "    case 0:\n        goto join;\n"
G5 = "    case 5:\n        goto join;\n"
G6 = "    case 6:\n        goto join;\n"
GD = "    default:\n        goto join;\n"
J = [("    hn->f_0048 = n;\n    fn_803FE8A8(", "join:\n    hn->f_0048 = n;\n    fn_803FE8A8(")]
REPL = {
 "g0": S(G0, C1, C2, C3, C4, C5, C6, D) + J,
 "g056": S(G0, C1, C2, C3, C4, G5, G6, D) + J,
 "g056d": S(G0, C1, C2, C3, C4, G5, G6, GD) + J,
 "g0end": S(C1, C2, C3, C4, G0, C5, C6, D) + J,
}
