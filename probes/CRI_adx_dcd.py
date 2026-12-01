N = chr(10)
OLD = ("    p = (u8 *)((s32)hdr + ofs);" + N +
       "    if (((p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3]) != 0x41494E46) {" + N +
       "        return -2;" + N + "    }" + N +
       "    *ainflen = *(s32 *)(p + 4);" + N +
       "    memcpy(dataid, p + 8, 0x10);" + N)
def blk(*lines):
    return "".join("    " + l + N for l in lines)
V = {
 "a": blk("if (((hdr[ofs] << 24) | (hdr[ofs + 1] << 16) | (hdr[ofs + 2] << 8) | hdr[ofs + 3]) != 0x41494E46) {",
          "    return -2;", "}", "*ainflen = *(s32 *)(hdr + ofs + 4);", "memcpy(dataid, hdr + ofs + 8, 0x10);"),
 "b": blk("if (((((u8 *)(ofs + (s32)hdr))[0] << 24) | (((u8 *)(ofs + (s32)hdr))[1] << 16) | (((u8 *)(ofs + (s32)hdr))[2] << 8) | ((u8 *)(ofs + (s32)hdr))[3]) != 0x41494E46) {",
          "    return -2;", "}", "*ainflen = *(s32 *)((u8 *)(ofs + (s32)hdr) + 4);", "memcpy(dataid, (u8 *)(ofs + (s32)hdr) + 8, 0x10);"),
 "c": blk("p = (u8 *)((s32)hdr + ofs);", "if (adx_rd32(p) != 0x41494E46) {",
          "    return -2;", "}", "*ainflen = *(s32 *)(p + 4);", "memcpy(dataid, p + 8, 0x10);"),
 "d": blk("if (adx_rd32((u8 *)((s32)hdr + ofs)) != 0x41494E46) {",
          "    return -2;", "}", "p = (u8 *)((s32)hdr + ofs);", "*ainflen = *(s32 *)(p + 4);", "memcpy(dataid, p + 8, 0x10);"),
 "e": blk("p = (u8 *)((s32)hdr + ofs);", "{", "    u8 *q = p;", "    if (((q[0] << 24) | (q[1] << 16) | (q[2] << 8) | q[3]) != 0x41494E46) {",
          "        return -2;", "    }", "}", "*ainflen = *(s32 *)(p + 4);", "memcpy(dataid, p + 8, 0x10);"),
 "f": blk("p = (u8 *)((s32)hdr + ofs);", "if (((p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3]) != 0x41494E46) {",
          "    return -2;", "}", "*ainflen = *(s32 *)(p + 4);", "p += 8;", "memcpy(dataid, p, 0x10);"),
}
RD = ("static inline u32 adx_rd32(u8 *p) {" + N + "    return (p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3];" + N + "}" + N + N)
ANCH = "s32 fn_803BC374("
REPL = {}
for k, v in V.items():
    r = [(OLD, v)]
    if "adx_rd32" in v:
        r.append((ANCH, RD + ANCH))
    REPL[k] = r
SCORE = ["fn_803BC374"]
V2 = {
 "g": blk("{", "u32 b0 = hdr[ofs], b1 = hdr[ofs + 1], b2 = hdr[ofs + 2], b3 = hdr[ofs + 3];",
          "if (((b0 << 24) | (b1 << 16) | (b2 << 8) | b3) != 0x41494E46) {", "    return -2;", "}", "}",
          "*ainflen = *(s32 *)(hdr + ofs + 4);", "memcpy(dataid, hdr + ofs + 8, 0x10);"),
 "h": blk("{", "u32 b3 = hdr[ofs + 3], b2 = hdr[ofs + 2], b1 = hdr[ofs + 1], b0 = hdr[ofs];",
          "if (((b0 << 24) | (b1 << 16) | (b2 << 8) | b3) != 0x41494E46) {", "    return -2;", "}", "}",
          "*ainflen = *(s32 *)(hdr + ofs + 4);", "memcpy(dataid, hdr + ofs + 8, 0x10);"),
 "i": blk("p = (u8 *)((s32)hdr + ofs);", "{", "u32 b0 = p[0], b1 = p[1], b2 = p[2], b3 = p[3];",
          "if (((b0 << 24) | (b1 << 16) | (b2 << 8) | b3) != 0x41494E46) {", "    return -2;", "}", "}",
          "*ainflen = *(s32 *)(p + 4);", "memcpy(dataid, p + 8, 0x10);"),
 "j": blk("if (adx_rd32(hdr + ofs) != 0x41494E46) {",
          "    return -2;", "}", "*ainflen = *(s32 *)(hdr + ofs + 4);", "memcpy(dataid, hdr + ofs + 8, 0x10);"),
}
REPL = {}
for k, v in V2.items():
    r = [(OLD, v)]
    if "adx_rd32" in v:
        r.append((ANCH, RD + ANCH))
    REPL[k] = r
PR = "s32 fn_803BC374("
REPL = {}
for k in ("g", "h", "i"):
    for prag in ("opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes"):
        REPL[k + "_" + prag] = [(OLD, V2[k]), (PR, "#pragma " + prag + " off\n" + PR), ("s32 fn_803BC4F4(", "#pragma " + prag + " reset\ns32 fn_803BC4F4(")]
