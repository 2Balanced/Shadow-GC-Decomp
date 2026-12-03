NL = chr(10)
O = "            mc = ((MpvMbFunc *)&h->skipFunc)[(flags >> 2) & 3];"
REPL = {
    "f": [(O, "            mc = ((MpvMbFunc *)h)[0xB5 + ((flags >> 2) & 3)];")],
    "f2": [(O, "            mc = ((MpvMbFunc *)h)[((flags >> 2) & 3) + 0xB5];")],
    "g": [(O, "            flags = (flags & 0xC) + 0x2D4;" + NL + "            mc = *(MpvMbFunc *)((u8 *)h + flags);")],
    "h": [(O, "            flags = ((flags >> 2) & 3) + 0xB5;" + NL + "            mc = ((MpvMbFunc *)h)[flags];")],
}
SCORE = ["fn_803D5DF0"]
