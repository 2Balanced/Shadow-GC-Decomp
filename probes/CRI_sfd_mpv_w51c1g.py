SCORE = ["fn_803F3BA0"]
OLD = """s32 fn_803F3BA0(SfdMpvHn *hn) {
    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;
"""
BODY_DECLS = {
    "mlw": "    void *mpv;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = hn->work;\n",
    "wm": "    SfdMpvLib *lib = &lbl_805CB5E8;\n    SfdMpvWork *w = hn->work;\n    void *mpv;\n",
    "lwm": "    SfdMpvWork *w = hn->work;\n    void *mpv;\n    SfdMpvLib *lib = &lbl_805CB5E8;\n",
}
REPL = {}
for k, d in BODY_DECLS.items():
    REPL["plain_" + k] = [(OLD, "s32 fn_803F3BA0(SfdMpvHn *hn) {\n" + d)]
    # whole body as an inline: rename the function, add a wrapper after it
    REPL["inl_" + k] = [(OLD, "static inline s32 SfdMpvDestroyX(SfdMpvHn *hn) {\n" + d),
                        ("""    w->mpv = NULL;
    return 0;
}

s32 fn_803F3B98(void) {""", """    w->mpv = NULL;
    return 0;
}

s32 fn_803F3BA0(SfdMpvHn *hn) {
    return SfdMpvDestroyX(hn);
}

s32 fn_803F3B98(void) {""")]
