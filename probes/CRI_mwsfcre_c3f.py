NL = chr(10)
OLD = """    switch (ftype) {
    case 1:
        fn_803EE9B0(&lbl_80569E10);
        break;
    }"""
CALL = "        fn_803EE9B0(&lbl_80569E10);" + NL
V = {
 "v1": "    switch (ftype) {" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    default:" + NL + "        break;" + NL + "    }",
 "v2": "    switch (ftype) {" + NL + "    case 0:" + NL + "        break;" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    }",
 "v3": "    switch (ftype) {" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    case 2:" + NL + "    case 3:" + NL + "        break;" + NL + "    }",
 "v4": "    switch (ftype) {" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    case 2:" + NL + "        break;" + NL + "    case 3:" + NL + "        break;" + NL + "    default:" + NL + "        break;" + NL + "    }",
 "v5": "    switch (ftype) {" + NL + "    case 2:" + NL + "    case 3:" + NL + "        break;" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    }",
 "v6": "    switch (ftype) {" + NL + "    case 1:" + NL + CALL + "        break;" + NL + "    case 2:" + NL + "        break;" + NL + "    }",
 "v7": "    switch (ftype) {" + NL + "    case 1:" + NL + CALL + "    case 2:" + NL + "    case 3:" + NL + "        break;" + NL + "    }",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8040543C"]
