O = "    ztbl = out + 0x100;\n    ytbl = (unsigned char *)(ztbl + 0x100);\n"
REPL = {
 "a": [(O, "    ztbl = out + 0x100;\n    ytbl = (unsigned char *)((int)ztbl + 0x400);\n")],
 "b": [(O, "    ztbl = (unsigned long *)((int)out + 0x400);\n    ytbl = (unsigned char *)((int)ztbl + 0x400);\n")],
 "c": [(O, "    ztbl = (unsigned long *)((char *)out + 0x400);\n    ytbl = (unsigned char *)ztbl + 0x400;\n")],
 "d": [(O, "    ztbl = &out[0x100];\n    ytbl = (unsigned char *)&ztbl[0x100];\n")],
}
SCORE = ["fn_803D1C04"]
