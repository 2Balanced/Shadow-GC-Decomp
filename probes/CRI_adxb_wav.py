NL = chr(10)
F = "}" + NL + NL + "s32 fn_803B8428(u8 *hdr, s32 len,"
OLD = "    size = *(u32 *)((u8 *)(i + (s32)hdr) + 4);" + NL
V = {
 "a": "    data = (u8 *)(i + (s32)hdr);" + NL + "    size = *(u32 *)(data + 4);" + NL,
 "b": "    data = hdr + i;" + NL + "    size = *(u32 *)(data + 4);" + NL,
 "c": "    data = (u8 *)(i + (s32)hdr);" + NL + "    size = ((AdxbWavChunk *)data)->size;" + NL,
 "d": "    data = hdr + i;" + NL + "    size = ((AdxbWavChunk *)data)->size;" + NL,
}
MV = "    *hdrlen = i + 8;" + NL + "    *hdrtype = -1;" + NL
REPL = {}
for k, v in V.items():
    for mv in (0, 1):
        for combo in [(), ("opt_propagation",), ("opt_common_subs",), ("opt_lifetimes",), ("opt_dead_assignments",), ("opt_propagation", "opt_common_subs")]:
            r = [(OLD, v)]
            if mv:
                r = [(MV + OLD, v + MV)]
            if combo:
                r.append((F, "}" + NL + NL + "".join("#pragma %s off" % p + NL for p in combo) + F[3:]))
            REPL["%s%d_%s" % (k, mv, "_".join(p[4:] for p in combo))] = r
SCORE = ["fn_803B8428"]
W = {
 "e": MV.replace("*hdrlen = i + 8;", "*hdrlen = (data = hdr + i) + 8 - hdr;") + "    size = *(u32 *)(data + 4);" + NL,
 "e2": "    data = hdr + i;" + NL + MV.replace("*hdrlen = i + 8;", "*hdrlen = data - hdr + 8;") + "    size = *(u32 *)(data + 4);" + NL,
 "i": MV + "    size = ((u32 *)(hdr + i))[1];" + NL,
 "j": MV + "    size = *(u32 *)&hdr[i + 4];" + NL,
 "i2": MV + "    size = ((u32 *)(i + (s32)hdr))[1];" + NL,
 "k": MV + "    size = ((AdxbWavChunk *)(i + (s32)hdr))->size;" + NL,
 "l": MV + "    size = ((AdxbWavChunk *)&hdr[i])->size;" + NL,
 "m": MV + "    data = &hdr[i];" + NL + "    size = ((AdxbWavChunk *)data)->size;" + NL,
 "n": MV + "    size = *(u32 *)((s32)hdr + i + 4);" + NL,
 "o": MV + "    size = *(u32 *)(i + (s32)hdr + 4);" + NL,
 "p": MV + "    size = *(u32 *)(i + 4 + (s32)hdr);" + NL,
 "q": MV + "    size = *(u32 *)(hdr + (i + 4));" + NL,
}
REPL = {}
for k, v in W.items():
    REPL["w" + k] = [(MV + OLD, v)]
import itertools
D = ["    s32 i;" + NL, "    u8 *fmt;" + NL, "    u8 *data;" + NL, "    u32 size;" + NL]
REPL = {}
for perm in itertools.permutations(range(4)):
    for vk in ("a", "c"):
        for combo in [("opt_propagation",), ("opt_propagation", "opt_dead_assignments"), ("opt_propagation", "opt_lifetimes")]:
            r = [("".join(D), "".join(D[j] for j in perm)), (OLD, V[vk])]
            r.append((F, "}" + NL + NL + "".join("#pragma %s off" % p + NL for p in combo) + F[3:]))
            REPL["%s_%s_%s" % ("".join(map(str, perm)), vk, "_".join(p[4:] for p in combo))] = r
OLD2 = OLD + "    size = ADXB_SWAP32(size);" + NL
X = {
 "r": "    size = ADXB_SWAP32(*(u32 *)((u8 *)(i + (s32)hdr) + 4));" + NL,
 "r2": "    size = ADXB_SWAP32(((AdxbWavChunk *)(i + (s32)hdr))->size);" + NL,
 "r3": "    data = (u8 *)(i + (s32)hdr);" + NL + "    size = ADXB_SWAP32(*(u32 *)(data + 4));" + NL,
 "r4": "    data = (u8 *)(i + (s32)hdr);" + NL + "    size = ADXB_SWAP32(((AdxbWavChunk *)data)->size);" + NL,
 "r5": "    size = ADXB_SWAP32(*(u32 *)(hdr + i + 4));" + NL,
 "r6": "    data = hdr + i;" + NL + "    size = ADXB_SWAP32(*(u32 *)(data + 4));" + NL,
}
REPL = {}
for k, v in X.items():
    for combo in [(), ("opt_propagation",), ("opt_common_subs",)]:
        r = [(OLD2, v)]
        if combo:
            r.append((F, "}" + NL + NL + "".join("#pragma %s off" % p + NL for p in combo) + F[3:]))
        REPL[k + "_" + "_".join(p[4:] for p in combo)] = r
SW = "    size = ADXB_SWAP32(size);" + NL
FORMS = {
 "o": OLD + SW,
 "a": V["a"] + SW,
 "c": V["c"] + SW,
 "r3": X["r3"],
 "r4": X["r4"],
 "b": V["b"] + SW,
 "r6": X["r6"],
}
REPL = {}
for fk, fv in FORMS.items():
    for mv in (0, 1, 2):
        for combo in [(), ("opt_common_subs",), ("opt_propagation",), ("opt_common_subs", "opt_propagation"), ("opt_common_subs", "opt_dead_assignments"), ("opt_propagation", "opt_dead_assignments"), ("opt_common_subs", "opt_lifetimes"), ("opt_lifetimes",)]:
            if mv == 0:
                r = [(MV + OLD2, MV + fv)]
            elif mv == 1:
                r = [(MV + OLD2, fv + MV)]
            else:
                lines = fv.split(NL)
                r = [(MV + OLD2, lines[0] + NL + MV + NL.join(lines[1:]))]
            if combo:
                r.append((F, "}" + NL + NL + "".join("#pragma %s off" % p + NL for p in combo) + F[3:]))
            REPL["%s%d_%s" % (fk, mv, "_".join(p[4:] for p in combo))] = r
