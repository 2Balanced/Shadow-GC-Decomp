SCORE = ["fn_803F770C"]
_L = open("src/CRI/sfd_mpv.c", newline="").read().replace(chr(13), "").splitlines(True)
LIMM = [l for l in _L if l.startswith("    lim = n2 + n1 - 3;")][0]
REPL = {"L": [(LIMM, LIMM.replace("n2 + n1", "n1 + n2"))]}
