# wave 59 C2: clean-up checks on fn_803F5F78 (dead nw store), then fn_803F770C.
SCORE = ["fn_803F5F78", "fn_803F770C"]
REPL = {"base": [],
        "nonw": [("    fn_803F5AA8(hn, pic, w->x110);\n    nw = w->x110;\n", "    fn_803F5AA8(hn, pic, w->x110);\n")]}
