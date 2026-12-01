NL = chr(10)
OLD = """        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {
            ret = -1;
            out->a = NULL;
            out->b = NULL;
        } else {
            out->a = mwsfcre_usrBuf[0];
            out->b = mwsfcre_usrBuf[1];
        }"""
FAIL = """            ret = -1;
            out->a = NULL;
            out->b = NULL;"""
OK = """            out->a = mwsfcre_usrBuf[0];
            out->b = mwsfcre_usrBuf[1];"""
V = {
 "q1": "        if (mwsfcre_nUsrBuf < 2) {" + NL + FAIL + NL + "        } else if (mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else {" + NL + OK + NL + "        }",
 "q2": "        if (mwsfcre_nUsrBuf >= 2 && mwsfcre_usrBufSize >= size) {" + NL + OK + NL + "        } else {" + NL + FAIL + NL + "        }",
 "q3": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else if (mwsfcre_usrBufSize >= size) {" + NL + OK + NL + "        }",
 "q4": "        if (!(mwsfcre_nUsrBuf >= 2 && mwsfcre_usrBufSize >= size)) {" + NL + FAIL + NL + "        } else {" + NL + OK + NL + "        }",
 "q5": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size || 0) {" + NL + FAIL + NL + "        } else {" + NL + OK + NL + "        }",
 "q6": "        if ((mwsfcre_nUsrBuf < 2) | (mwsfcre_usrBufSize < size)) {" + NL + FAIL + NL + "        } else {" + NL + OK + NL + "        }",
 "q7": "        if (mwsfcre_nUsrBuf < 2 || (mwsfcre_usrBufSize < size ? 1 : 0)) {" + NL + FAIL + NL + "        } else {" + NL + OK + NL + "        }",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["fn_8040629C"]
V = {
 "q8": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else if (mwsfcre_nUsrBuf >= 2) {" + NL + OK + NL + "        }",
 "q9": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else if (size <= mwsfcre_usrBufSize) {" + NL + OK + NL + "        }",
 "q10": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        }" + NL + "        if (mwsfcre_nUsrBuf >= 2 && mwsfcre_usrBufSize >= size) {" + NL + OK + NL + "        }",
 "q11": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else if (mwsfcre_nUsrBuf >= 2 && mwsfcre_usrBufSize >= size) {" + NL + OK + NL + "        }",
 "q12": "        if (mwsfcre_nUsrBuf < 2 || mwsfcre_usrBufSize < size) {" + NL + FAIL + NL + "        } else if (mwsfcre_usrBufSize >= size) {" + NL + OK + NL + "        } else {" + NL + FAIL + NL + "        }",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
