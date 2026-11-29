"""Wave 42, RenderWare/RpCollision.c: fn_80441188 (line query), the sector descent's reciprocal."""
SCORE = ["fn_80441188"]
NL = chr(10)
RD = "                    float recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL
RX = "*(float *)((u8 *)&sectors.line.recip + plane->type)"
LEFT = "            float left = plane->leftValue + epsilon;" + NL
def unnamed(s):
    return s
REPL = {
    "base": [],
    "unnamed": [(RD, ""), ("sectors.top->t1 += recip * (left - p1);", "sectors.top->t1 += " + RX + " * (left - p1);"),
                ("sectors.top[-1].t0 += recip * (right - p0);", "sectors.top[-1].t0 += " + RX + " * (right - p0);"),
                (RD, ""), ("sectors.top->t1 += recip * (right - p1);", "sectors.top->t1 += " + RX + " * (right - p1);"),
                ("sectors.top[-1].t0 += recip * (left - p0);", "sectors.top[-1].t0 += " + RX + " * (left - p0);")],
    "top": [(LEFT, LEFT + "            float recip;" + NL), (RD, "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL),
            (RD, "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL)],
    "topfirst": [("            float start = *(float *)((u8 *)&sectors.line.start + plane->type);" + NL,
                  "            float recip;" + NL + "            float start = *(float *)((u8 *)&sectors.line.start + plane->type);" + NL),
                 (RD, "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL),
                 (RD, "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL)],
    "after": [(RD, "                    float recip;" + NL + "                    sectors.top++;" + NL + "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL),
              ("                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL + "                    sectors.top++;" + NL, "XX"),
             ],
}
# 'after': move the load below sectors.top++ in both pushes
REPL["after"] = [(RD + "                    sectors.top++;" + NL, "                    float recip;" + NL + "                    sectors.top++;" + NL + "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL),
                 (RD + "                    sectors.top++;" + NL, "                    float recip;" + NL + "                    sectors.top++;" + NL + "                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);" + NL)]
