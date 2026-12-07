"""Wave 55 (R5): fn_80466194 - retail loads each link byte straight into the kept link register
(lbz r25) and sign-extends it at every use; ours keeps the extended value. Link types and reads."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
D0 = "                    s8 link = ((u8 *)descriptors + i * 0x18)[8];\n"
U1 = "rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4))"
W = "                    while (link >= 0) {\n"
O = "                        u8 *other = (u8 *)descriptors + link * 0x18;\n"
L9 = "                        link = walk[9];\n"
for s in (D0, W, O, L9):
    assert F.count(s) == 1, s
assert F.count(U1) == 2
def mk(decl, cast, rd9):
    f = F.replace(D0, decl).replace(U1, U1.replace("link", cast % "link"))
    f = f.replace(W, W.replace("link", cast % "link")).replace(O, O.replace("link", cast % "link"))
    f = f.replace(L9, rd9)
    return [(F, f)]
REPL = {"base": []}
for t in ("u8", "unsigned char", "char", "s32", "int", "u32"):
    k = t.replace(" ", "")
    REPL["%s_cast" % k] = mk("                    %s link = ((u8 *)descriptors + i * 0x18)[8];\n" % t, "(s8)%s", L9)
    REPL["%s_nocast" % k] = mk("                    %s link = ((u8 *)descriptors + i * 0x18)[8];\n" % t, "%s", L9)
REPL["s8ptr"] = mk("                    s8 link = ((s8 *)descriptors + i * 0x18)[8];\n", "%s",
                   "                        link = ((s8 *)walk)[9];\n")
REPL["s8ptr_cast"] = mk("                    s8 link = ((s8 *)descriptors + i * 0x18)[8];\n", "(s8)%s",
                   "                        link = ((s8 *)walk)[9];\n")
REPL["u8_cast_s8rd"] = mk("                    u8 link = ((s8 *)descriptors + i * 0x18)[8];\n", "(s8)%s",
                   "                        link = ((s8 *)walk)[9];\n")
