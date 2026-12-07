SCORE = ["fn_803EE000"]
REPL = {"base": []}
D = ("    SfdAdxWork *work;\n    *out = 0;", "    SfdAdxWork *work;\n    s32 r;\n    *out = 0;")
D2 = ("    SfdAdxWork *work;\n    *out = 0;", "    s32 r;\n    SfdAdxWork *work;\n    *out = 0;")
C = "fn_803C0E40(buf, len, &pos) != 0"
F = "fn_803F0924(hn) >= 108) {\n        n = 0;"
V = {
 "a1": [D, (C, "(r = SfdAdxR(fn_803C0E40(buf, len, &pos))) != 0")],
 "a2": [D, (C, "(r = fn_803C0E40(buf, len, &pos)) != 0")],
 "a3": [D2, (C, "(r = SfdAdxR(fn_803C0E40(buf, len, &pos))) != 0")],
 "b1": [D, (F, "(r = SfdAdxR(fn_803F0924(hn))) >= 108) {\n        n = 0;")],
 "b2": [D, (F, "(r = fn_803F0924(hn)) >= 108) {\n        n = 0;")],
 "b3": [D2, (F, "(r = SfdAdxR(fn_803F0924(hn))) >= 108) {\n        n = 0;")],
 "ab": [D, (C, "(r = SfdAdxR(fn_803C0E40(buf, len, &pos))) != 0"), (F, "(r = SfdAdxR(fn_803F0924(hn))) >= 108) {\n        n = 0;")],
}
V["c1"] = [("    s32 found;\n    u8 *p;\n    found = 0;", "    s32 found;\n    u8 *p;\n    s32 r;\n    found = 0;"), ("fn_803C0E10(q, 18, &pos2) != 0 && best < q", "(r = SfdAdxR(fn_803C0E10(q, 18, &pos2))) != 0 && best < q")]
V["c2"] = [("    s32 pos2;\n", "    s32 r;\n    s32 pos2;\n"), ("fn_803C0E10(q, 18, &pos2) != 0 && best < q", "(r = SfdAdxR(fn_803C0E10(q, 18, &pos2))) != 0 && best < q")]
REPL.update(V)
