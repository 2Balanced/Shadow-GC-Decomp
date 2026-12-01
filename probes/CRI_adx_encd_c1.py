NL = chr(10)
OLD = "    w = 0x8001;" + NL + "    adxenc_put16(sjo, &w);" + NL
REPL = {
 "put": [(OLD, "    w = 0x8001;" + NL + "    adxenc_put(sjo, &w, 2);" + NL)],
 "put2": [(OLD, "    w = 0x8001;" + NL + "    adxenc_put(sjo, &w, sizeof(w));" + NL)],
}
SCORE = ["fn_803BE848"]
