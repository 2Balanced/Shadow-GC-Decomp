"""cftcnv wave 59 (C5): fn_80408740's entry block: block boundaries before/inside the first loop
(retail's order needs the hoisted loads and the pointer addi in different first-pass blocks)."""
SCORE = ["fn_80408740"]
OLD = """    i = 0;
    while (i < 256) {
"""
CLOSE = """        i++;
    }
    j = 0;
"""
HEAD = """    CftEnt *cb = tbl + 0x100;
    CftEnt *cr = tbl + 0x200;
    Sint32 i, j, k, m;
    Float32 v, w;
"""
REPL = {"base": []}
REPL["label"] = [(OLD, "    i = 0;\ntop:\n    while (i < 256) {\n")]
REPL["label0"] = [(OLD, "top:\n    i = 0;\n    while (i < 256) {\n")]
REPL["labelh"] = [(HEAD, HEAD + "top:\n")]
REPL["dowhile0"] = [(OLD, "    do {\n" + OLD), (CLOSE, "        i++;\n    }\n    } while (0);\n    j = 0;\n")]
REPL["ptrdecl"] = [(HEAD, "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i, j, k, m;\n    Float32 v, w;\n"), (OLD, "    cb = tbl + 0x100;\n    cr = tbl + 0x200;\n" + OLD)]
REPL["ptrafteri"] = [(HEAD, "    CftEnt *cb;\n    CftEnt *cr;\n    Sint32 i, j, k, m;\n    Float32 v, w;\n"), (OLD, "    i = 0;\n    cb = tbl + 0x100;\n    cr = tbl + 0x200;\n    while (i < 256) {\n")]
REPL["blk"] = [(OLD, "    {\n" + OLD), (CLOSE, "        i++;\n    }\n    }\n    j = 0;\n")]
REPL["gotoin"] = [(OLD, "    i = 0;\n    goto test;\n    while (i < 256) {\n"), (CLOSE, "        i++;\n    test:;\n    }\n    j = 0;\n")]
