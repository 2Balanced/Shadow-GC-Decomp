import re
src = open('src/CRI/mpv_vlctbl.c', newline='').read().replace('\r\n', '\n')
a = src.index("void fn_803DD014(void) {")
b = src.index("\n}\n", a) + 3
F = src[a:b]
def sub(pos, neg):
    s = re.sub(r"\| \(i & 0xFF\)", "| " + pos, F)
    s = re.sub(r"\| \(-i & 0xFF\)", "| " + neg, s)
    return s
REPL = {
  "u8": [(F, sub("(u8)i", "(u8)-i"))],
  "u8p": [(F, sub("(u8)i", "(-i & 0xFF)"))],
  "u8n": [(F, sub("(i & 0xFF)", "(u8)-i"))],
  "u32m": [(F, sub("((u32)i & 0xFF)", "((u32)-i & 0xFF)"))],
  "u8c": [(F, sub("(u8)(i)", "(u8)(-i)"))],
  "s8": [(F, sub("(u8)(s8)i", "(u8)(s8)-i"))],
  "nm": [(F, sub("((i) & 0xFF)", "((0 - i) & 0xFF)"))],
}
SCORE = ["fn_803DD014"]
