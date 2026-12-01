OLD = "    MPS_BIT_INIT(buf + 4);\n    MPS_GET_BITS(2, kind);\n"
A = """    MPS_BIT_INIT(buf + 4);
    if (pos >= 30) {
        pos -= 30;
        if (pos != 0) {
            cur |= next >> 1;
            kind = cur >> 30;
            cur = next << 1;
        } else {
            kind = cur >> 30;
            cur = next;
        }
        next = *p++;
    } else {
        kind = cur >> 30;
        cur <<= 2;
        pos += 2;
    }
"""
B = A.replace("        pos -= 30;\n        if (pos != 0) {", "        if (pos == 31) {\n            pos = 1;").replace("        } else {\n            kind = cur >> 30;\n            cur = next;\n        }", "        } else {\n            pos = 0;\n            kind = cur >> 30;\n            cur = next;\n        }")
REPL = {"a": [(OLD, A)], "b": [(OLD, B)]}
SCORE = ["fn_803D42D4"]
