"""Wave 56 (R3): fn_80476510: count spellings that might be frontend temporaries."""
SCORE = ["fn_80476510"]
exec(open("probes/RenderWare_Rt2dPath_W56R3.py").read().split("REPL = {}")[0])
DC = "        s32 count;\n"
REPL = {
 "register": [(DC, "        register s32 count;\n")],
 "const_tern": [(DC, ""), (COUNT, "            {\n            const s32 count = (path->numSegment == -1) ? fn_8047E03C(path->segments) : path->numSegment;\n"),
                ("            path->numSegment = -1;\n            path->segments = list;\n", "            }\n            path->numSegment = -1;\n            path->segments = list;\n")],
}
