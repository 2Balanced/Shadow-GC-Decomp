SCORE = ['fn_803BE848']
O = "        *(s16 *)ck.data = *(s16 *)v;\n"
V = {"f": "        *(s16 *)ck.data = *(s16 *)v & 0xFFFF;\n",
     "d": "        *(s16 *)ck.data = (s16)(u16)*(s16 *)v;\n",
     "h": "        *(u16 *)ck.data = *(s16 *)v;\n",
     "i": "        *(s16 *)ck.data = (u8)(*(s16 *)v >> 8) << 8 | (u8)*(s16 *)v;\n",
     "j": "        *(s16 *)ck.data = (s32)*(s16 *)v;\n",
     "k": "        *(s16 *)ck.data = (u16)*(s16 *)v;\n",
     "l": "        *(s8 *)ck.data = *(s16 *)v >> 8;\n        *((s8 *)ck.data + 1) = *(s16 *)v;\n"}
REPL = {k: [(O, v)] for k, v in V.items()}
REPL["m"] = [(O, "        s16 *d = (s16 *)ck.data;\n        *d = *(s16 *)v;\n")]
REPL["m2"] = [(O, "        s16 *d;\n        d = (s16 *)ck.data;\n        *d = *(s16 *)v;\n")]
REPL["m3"] = [(O, "        *(s16 *)(d = ck.data) = *(s16 *)v;\n"), ("    SjChunk ck;\n\n    sj->vtbl->f18(sj, 0, 2, &ck);", "    SjChunk ck;\n    void *d;\n\n    sj->vtbl->f18(sj, 0, 2, &ck);")]
