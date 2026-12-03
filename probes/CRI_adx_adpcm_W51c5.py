"""Wave 51 (C5): fn_803C4D3C, the mixed sample is clipped too (now in the source); history updates."""
SCORE = ["fn_803C4D3C"]
NL = chr(10)
C1R = "            CLIP16(v1R);" + NL + "            mix = (v1L + v1R) * 7 / 10;"
C1L = "            CLIP16(v1L);" + NL + "            v1R = (dR >> 4)"
END = "            s2L = v1L;" + NL + "            s1L = v2L;" + NL + "            s2R = v1R;" + NL + "            s1R = v2R;" + NL
REPL = {
 "base": [],
 "s2R": [(C1R, "            CLIP16(v1R);" + NL + "            s2R = v1R;" + NL + "            mix = (v1L + v1R) * 7 / 10;"), (END, "            s2L = v1L;" + NL + "            s1L = v2L;" + NL + "            s1R = v2R;" + NL)],
 "s2LR": [(C1R, "            CLIP16(v1R);" + NL + "            s2R = v1R;" + NL + "            mix = (v1L + v1R) * 7 / 10;"), (C1L, "            CLIP16(v1L);" + NL + "            s2L = v1L;" + NL + "            v1R = (dR >> 4)"), (END, "            s1L = v2L;" + NL + "            s1R = v2R;" + NL)],
 "s2L": [(C1L, "            CLIP16(v1L);" + NL + "            s2L = v1L;" + NL + "            v1R = (dR >> 4)"), (END, "            s1L = v2L;" + NL + "            s2R = v1R;" + NL + "            s1R = v2R;" + NL)],
 "end2": [(END, "            s2L = v1L;" + NL + "            s2R = v1R;" + NL + "            s1L = v2L;" + NL + "            s1R = v2R;" + NL)],
 "end3": [(END, "            s2R = v1R;" + NL + "            s1R = v2R;" + NL + "            s2L = v1L;" + NL + "            s1L = v2L;" + NL)],
}
