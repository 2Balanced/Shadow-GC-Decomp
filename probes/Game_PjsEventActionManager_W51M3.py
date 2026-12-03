"""Wave 51 (M3): FindScenes. this has 29 neighbours, one of them physical r1, which comes from the
stack array's address (a global buffer drops it). Variants on how the array is addressed."""
SCORE = ["FindScenes__22TPjsEventActionManagerFv"]
NL = chr(10)
D = "    char fileName[0x40];" + NL
SP = "        sprintf(fileName, "
EX = "        if (FileExists(fileName)) {"
REPL = {
    "base": [],
    "ptr_top": [(D, D + "    char *name = fileName;" + NL), (SP, "        sprintf(name, "), (EX, "        if (FileExists(name)) {")],
    "in_loop": [(D, ""), (SP, "        char fileName[0x40];" + NL + SP)],
    "amp0": [(SP, "        sprintf(&fileName[0], "), (EX, "        if (FileExists(&fileName[0])) {")],
    "struct": [(D, "    struct { char s[0x40]; } fileName;" + NL), (SP, "        sprintf(fileName.s, "), (EX, "        if (FileExists(fileName.s)) {")],
    "static_buf": [(D, "    static char fileName[0x40];" + NL)],
}
