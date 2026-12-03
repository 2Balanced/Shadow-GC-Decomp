SCORE = ["fn_803EE000"]
DECL = "    s32 pos2;\n    SfdAdxWork *work = hn->work;\n"
def V(decl, *pairs):
    return [(DECL, "    s32 pos2;\n" + decl + "    SfdAdxWork *work = hn->work;\n")] + list(pairs)
A = "    if (fn_803C0E40(buf, len, &pos) != 0) {"
B = "    } else if (fn_803F0924(hn) >= 108) {"
C = "                    if (fn_803C0E10(q, 18, &pos2) != 0 && best < q) {"
REPL = {
 "hdr": V("    s32 hdr;\n", (A, "    hdr = fn_803C0E40(buf, len, &pos);\n    if (hdr != 0) {")),
 "ver": V("    s32 ver;\n", (B, "    } else if ((ver = fn_803F0924(hn)) >= 108) {")),
 "chk": V("    s32 ok;\n", (C, "                    ok = fn_803C0E10(q, 18, &pos2);\n                    if (ok != 0 && best < q) {")),
 "hdr2": V("    s32 hdr;\n", (A, "    if ((hdr = fn_803C0E40(buf, len, &pos)) != 0) {")),
 "endfirst": [("        found = 0;\n        best = NULL;\n        end = buf + len;\n        bestp = NULL;\n", "        end = buf + len;\n        found = 0;\n        best = NULL;\n        bestp = NULL;\n")],
 "lim": V("    u8 *lim;\n", ("        for (p = buf; p < buf + 0x24; p += 2) {", "        lim = buf + 0x24;\n        for (p = buf; p < lim; p += 2) {")),
}
