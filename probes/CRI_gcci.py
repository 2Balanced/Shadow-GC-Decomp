O="            if (hn->pos * hn->sct_len > hn->fsize) {\r\n                over = hn->pos * hn->sct_len - hn->fsize;\r\n                p = (char *)hn->buf + hn->tr_size - over;\r\n                memset(p, 0, over);\r\n                DCStoreRange(p, over);\r\n            }\r\n"
ALTS = {
    "o": (O, [
        "            gcci_pad(hn);\r\n",
        "            gcci_pad2(hn);\r\n",
    ]),
}
