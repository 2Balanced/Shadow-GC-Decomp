exec(open("probes/CRI_sfd_hn_C4l.py").read())
N5 = "    case 5:\n        n = n;\n        break;\n"
N6 = "    case 6:\n        n = n;\n        break;\n"
ND = "    default:\n        n = n;\n        break;\n"
REPL = {"nn_cs": REPL["nn_opt_common_subs"],
 "nnall": S(N0, C1, C2, C3, C4, N5, N6, ND),
 "nnall_cs": S(N0, C1, C2, C3, C4, N5, N6, ND) + [(FH, "#pragma opt_common_subs off\n" + FH)],
 "nn0end": S(C1, C2, C3, C4, N0, C5, C6, D),
 "nnall0end": S(C1, C2, C3, C4, N0, N5, N6, ND),
}
