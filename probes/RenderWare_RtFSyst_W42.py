# Wave 42: RtFSyst fopen (fn_8047A178): retail ORs 2 and 8 (2 and 4) into the flags with two ori.
R_OLD = """            flags |= 2;
            flags |= 8;
        }
    }"""
W_OLD = """        flags |= 2;
        flags |= 4;
        if (plus) {"""
A_OLD = """        flags |= 2;
        flags |= 8;
        if (plus) {
            flags |= 1;
        }
        if (binary) {"""
def allthree(fr, fw, fa):
    return [(R_OLD, fr), (W_OLD, fw), (A_OLD, fa)]
REPL = {"base": []}
# chained assignments
REPL["comma"] = allthree("""            flags |= 2, flags |= 8;
        }
    }""", """        flags |= 2, flags |= 4;
        if (plus) {""", """        flags |= 2, flags |= 8;
        if (plus) {
            flags |= 1;
        }
        if (binary) {""")
REPL["nested"] = allthree("""            flags |= (flags |= 2, 8);
        }
    }""", """        flags |= (flags |= 2, 4);
        if (plus) {""", """        flags |= (flags |= 2, 8);
        if (plus) {
            flags |= 1;
        }
        if (binary) {""")
REPL["assign"] = allthree("""            flags = flags | 2;
            flags = flags | 8;
        }
    }""", """        flags = flags | 2;
        flags = flags | 4;
        if (plus) {""", """        flags = flags | 2;
        flags = flags | 8;
        if (plus) {
            flags |= 1;
        }
        if (binary) {""")
for t in ["s32", "u8", "u16", "s16", "unsigned int", "int"]:
    REPL["type_" + t.replace(" ", "_")] = [("    u32 flags = 0;", "    %s flags = 0;" % t)]
REPL["enum"] = [("    u32 flags = 0;", "    enum { A1 = 1 } flags = 0;")]
REPL["volatile_like"] = allthree("""            flags |= 2;
            if (1) flags |= 8;
        }
    }""", """        flags |= 2;
        if (1) flags |= 4;
        if (plus) {""", """        flags |= 2;
        if (1) flags |= 8;
        if (plus) {
            flags |= 1;
        }
        if (binary) {""")
SCORE = ["fn_8047A178"]
