L = [(0x200, "lbl_805CA8EC", "lbl_805C9CC8", "0x20"), (0x100, "lbl_805CA8FC", "lbl_805CA208", "0x40"),
     (0xC0, "lbl_805CA8F8", "lbl_805CA1C8", "0x10"), (0x80, "lbl_805CA904", "lbl_805CA388", "0x10"),
     (0x0, "lbl_805CA900", "lbl_805CA308", "0x20")]
def blk(f):
    s = ""
    for o, g, src, n in L:
        s += "        %s = %s;\n        fn_80402208(%s, %s, %s);\n" % (g, f(0x300 - o, o), g, src, n)
    return s
OLD = blk(lambda k, o: "work + 0x%X" % o if o else "work + 0x0")
F = {
 "c1": lambda k, o: "(u8 *)((u32)work + 0x300) - 0x%X" % k,
 "c2": lambda k, o: "(u8 *)((u32)work + 0x300 - 0x%X)" % k,
 "c3": lambda k, o: "&work[0x300] - 0x%X" % k,
 "c4": lambda k, o: "&(work + 0x300)[-0x%X]" % k,
 "c5": lambda k, o: "(work + 0x300) + -0x%X" % k,
 "c6": lambda k, o: "(u8 *)(u32 *)(work + 0x300) - 0x%X" % k,
 "c7": lambda k, o: "(u8 *)((s32)work + 0x300) - 0x%X" % k,
 "c8": lambda k, o: "(work - -0x300) - 0x%X" % k,
 "c9": lambda k, o: "(work + 0x300) - (u32)0x%X" % k,
}
REPL = {"base": []}
for n, f in F.items():
    REPL[n] = [(OLD, blk(f))]
SCORE = ["fn_803DE34C"]
