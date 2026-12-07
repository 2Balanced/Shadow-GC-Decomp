import itertools
SCORE = ["fn_803F770C"]
SRC = open("src/CRI/sfd_mpv.c", newline="").read().replace(chr(13), "")
a = SRC.index("#define SFD_MPV_FINDB(si")
b = SRC.index("found:\n", a) + len("found:\n")
FB = SRC[a:b]
FB2 = FB.replace("#define SFD_MPV_FINDB(si", "#define SFD_MPV_FINDB2(si").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLIT2(si")
CALLS = ["    SFD_MPV_FIND(si, 0xCE, tmp1,", "            SFD_MPV_FINDB(si, 0xCC, tmp2,", "            SFD_MPV_FIND(si, 8, tmp3,", "            SFD_MPV_FIND(si, 4, tmp4,"]
C770 = "    if (si.c1.len == 0) {\n        return 0;\n    }\n    code = 0;\n"
EARLY = "    n1 = si.c1.len;\n    if (n1 == 0) {\n        return 0;\n    }\n    code = 0;\n"
REPL = {}
for bits in itertools.product((0, 1), repeat=4):
    for e in (0, 1):
        r = [(FB, FB + "\n" + FB2)]
        for k, bit in enumerate(bits):
            if bit:
                c = CALLS[k]
                r.append((c, c.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDB2(").replace("SFD_MPV_FIND(", "SFD_MPV_FIND2(")))
        if e:
            r.append((C770, EARLY))
        REPL["x" + "".join(map(str, bits)) + "e%d" % e] = r
