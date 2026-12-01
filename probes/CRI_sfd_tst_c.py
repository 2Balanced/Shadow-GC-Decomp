SCORE = ["fn_803FEB30"]
REPL = {}
M = ("(s32)help & 0x7FFFFFFF", "(s32)(help & 0x7FFFFFFF)")
C = "        if (log->cur >= log->buf + (log->size - 0x400)) {"
CV = ["        if (log->cur >= &log->buf[log->size - 0x400]) {",
      "        if (log->cur >= log->buf + log->size - 0x400) {",
      "        if ((u32)log->cur >= (u32)log->buf + (log->size - 0x400)) {",
      "        if (log->cur >= log->size - 0x400 + log->buf) {"]
REPL["m"] = [M]
for i, c in enumerate(CV):
    REPL["c%d" % i] = [M, (C, c)]
