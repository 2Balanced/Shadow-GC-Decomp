SCORE = ["fn_8040102C"]
B = "    *out = SfhSwap32(data->f_C0);\n    return 1;\n}"
REPL = {}
REPL["vol"] = [(B, "    *(volatile s32 *)out = SfhSwap32(data->f_C0);\n    return 1;\n}")]
REPL["un"] = [(B, "    {\n        union { u32 w; u8 b[4]; } s, d;\n        s.w = data->f_C0;\n        d.b[0] = s.b[3];\n        d.b[1] = s.b[2];\n        d.b[2] = s.b[1];\n        d.b[3] = s.b[0];\n        *out = d.w;\n    }\n    return 1;\n}")]
REPL["tmp"] = [(B, "    {\n        u32 v = SfhSwap32(data->f_C0);\n        s32 *o = out;\n        o[0] = v;\n    }\n    return 1;\n}")]
REPL["u8p"] = [(B, "    *(s32 *)((u8 *)out + 0) = SfhSwap32(data->f_C0);\n    return 1;\n}")]
REPL["pk"] = [(B, "    {\n        __packed s32 *o = out;\n        *o = SfhSwap32(data->f_C0);\n    }\n    return 1;\n}")]
