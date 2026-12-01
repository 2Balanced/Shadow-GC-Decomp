O = "                over = hn->pos * hn->sct_len - hn->fsize;\n                p = (char *)hn->buf + hn->tr_size - over;\n"
D = "    long len;\n    long over;\n    char *p;\n    if (hn->used == 1 && hn->stat == 2) {\n"
REPL = {
 "x1": [("    void *buf;              /* 0x08 */", "    char *buf;              /* 0x08 */"), (O, O.replace("(char *)hn->buf", "hn->buf"))],
 "x2": [(D, D.replace("long over;", "unsigned long over;"))],
 "x3": [(D, "    char *p;\n    long over;\n    long len;\n    if (hn->used == 1 && hn->stat == 2) {\n")],
 "x4": [(D, D.replace("long over;", "int over;"))],
 "x5": [(O, "                over = hn->pos * hn->sct_len - hn->fsize;\n                p = (char *)hn->buf + hn->tr_size;\n                p = p - over;\n")],
 "x6": [(O, "                over = hn->pos * hn->sct_len - hn->fsize;\n                p = (char *)hn->buf - over + hn->tr_size;\n")],
}
SCORE = ["fn_803CD8D4", "gcCiReqRd"]
