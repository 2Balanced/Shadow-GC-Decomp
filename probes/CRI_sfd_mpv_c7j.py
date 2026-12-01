SCORE = ["fn_803F4084", "fn_803F83FC"]
REPL = {}
REPL["a"] = [("    n = count - 1;\n    for (i = 0; i < ((n < 16) ? n : 16); i++) {", "    for (i = 0; i < ((count - 1 < 16) ? count - 1 : 16); i++) {")]
REPL["b"] = [("    n = count - 1;\n    for (i = 0; i < ((n < 16) ? n : 16); i++) {", "    for (i = 0; i < ((--count < 16) ? count : 16); i++) {")]
REPL["c"] = [("    n = count - 1;\n    for (i = 0; i < ((n < 16) ? n : 16); i++) {", "    count--;\n    for (i = 0; i < ((count < 16) ? count : 16); i++) {")]
REPL["d"] = [("        b->pair[i + 1].p = buf;\n        buf += size;\n        b->pair[i + 1].len = 0;", "        b->pair[i + 1].p = buf;\n        b->pair[i + 1].len = 0;\n        buf += size;")]
