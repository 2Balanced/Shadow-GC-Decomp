SCORE = ["fn_803FB4C0"]
A = "        found = PtsFind(recs, rd, SFD_PTS(hn, idx).f_28, cap, pos, base, size, end);\n"
B = """        n = SFD_PTS(hn, idx).f_28;
        j = rd;
        for (found = 0; found < n; found++) {
            u32 s = recs[j].pos;
            u32 e = s + recs[j].len;

            if (e <= end) {
                if (s <= pos && pos < e) {
                    break;
                }
            } else if ((s <= pos && pos < end) || (base <= pos && pos < e - size)) {
                break;
            }
            j = (j + 1 < cap) ? j + 1 : j + 1 - cap;
        }
        if (found == n) {
            found = -1;
        }
"""
REPL = {}
REPL["a"] = [(A, B), ("    u32 size;\n\n    out->t = -1;", "    u32 size;\n    s32 n;\n    s32 j;\n\n    out->t = -1;")]
B2 = B.replace("        if (found == n) {\n            found = -1;\n        }\n", "")
B2 = B2.replace("        for (found = 0; found < n; found++) {", "        for (i = 0; i < n; i++) {").replace("                    break;", "                    goto hit;")
B2 = B2.replace("            j = (j + 1 < cap) ? j + 1 : j + 1 - cap;\n        }\n", "            j = (j + 1 < cap) ? j + 1 : j + 1 - cap;\n        }\n        i = -1;\n    hit:\n        found = i;\n")
REPL["b"] = [(A, B2), ("    u32 size;\n\n    out->t = -1;", "    u32 size;\n    s32 n;\n    s32 j;\n    s32 i;\n\n    out->t = -1;")]
