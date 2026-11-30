# Wave 43: is the unreachable second error report after fn_8047A044's return needed?
SCORE = ["fn_8047A044", "fn_8047A178", "fn_8047A67C"]
DEAD = """    return 0;
    if (lbl_805E2A40.errorCallback != 0) {
        lbl_805E2A40.errorCallback(6);
    }
    return 0;
}

/* RtFSManagerSetDefaultFileSystem. */"""
REPL = {
    "asis": [],
    "nodead": [(DEAD, """    return 0;
}

/* RtFSManagerSetDefaultFileSystem. */""")],
}
