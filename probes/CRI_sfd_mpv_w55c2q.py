SCORE = ["fn_803F7368", "fn_803F770C", "fn_803F42F4"]
NL = chr(10)
_L = open("src/CRI/sfd_mpv.c").read().split(NL)
_n = [i for i, l in enumerate(_L) if l.startswith("    lim = n1 + n2 - 3;")][0]
O = _L[_n] + NL
REPL = {"base": [], "l1": [(O, O.replace("n1 + n2 - 3;", "n2 + n1 - 3;"))], "l2": [(O, O.replace("n1 + n2 - 3;", "n1 + (n2 - 3);"))]}
