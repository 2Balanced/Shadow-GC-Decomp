SCORE = ["fn_803F5134"]
A0 = "    mbw = (pic->x00 + 15) / 16 * 16;\n"
N0 = "    nbuf = w->prm.nbuf;\n"
P0 = "    ph = (w->prm.x0c + 15) / 16 * 16;\n"
REPL = {
 "n1": [(N0, ""), (A0, N0 + A0)],
 "n2": [(N0, ""), ("    mbh = (pic->x04 + 15) / 16 * 16;\n", "    mbh = (pic->x04 + 15) / 16 * 16;\n" + N0)],
 "n3": [(N0, ""), ("    pw = (w->prm.x08 + 15) / 16 * 16;\n", "    pw = (w->prm.x08 + 15) / 16 * 16;\n" + N0)],
 "n4": [(N0, ""), ("    s32 nbuf;\n", "    s32 nbuf = w->prm.nbuf;\n")],
}
