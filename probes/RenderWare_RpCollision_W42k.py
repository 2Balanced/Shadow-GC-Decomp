"""Wave 42, RenderWare/RpCollision.c: fn_80441BF8 (box query), the normal's temporaries and the
leaf loop's locals."""
SCORE = ["fn_80441BF8"]
NL = chr(10)
I = "                    "
FD = I + "float ax, ay, az, bx, by, bz, scale;" + NL
SUB = (I + "ax = v1->x - v0->x;" + NL + I + "ay = v1->y - v0->y;" + NL + I + "az = v1->z - v0->z;" + NL +
       I + "bx = v2->x - v0->x;" + NL + I + "by = v2->y - v0->y;" + NL + I + "bz = v2->z - v0->z;" + NL)
CR = (I + "triangle.normal.x = ay * bz - az * by;" + NL + I + "triangle.normal.y = az * bx - ax * bz;" + NL +
      I + "triangle.normal.z = ax * by - ay * bx;" + NL)
VD = I + "R1V3d a;" + NL + I + "R1V3d b;" + NL + I + "float scale;" + NL
VSUB = (I + "a.x = v1->x - v0->x;" + NL + I + "a.y = v1->y - v0->y;" + NL + I + "a.z = v1->z - v0->z;" + NL +
        I + "b.x = v2->x - v0->x;" + NL + I + "b.y = v2->y - v0->y;" + NL + I + "b.z = v2->z - v0->z;" + NL)
VCR = (I + "triangle.normal.x = a.y * b.z - a.z * b.y;" + NL + I + "triangle.normal.y = a.z * b.x - a.x * b.z;" + NL +
       I + "triangle.normal.z = a.x * b.y - a.y * b.x;" + NL)
VSUB2 = (I + "a.x = v1->x - v0->x;" + NL + I + "b.x = v2->x - v0->x;" + NL + I + "a.y = v1->y - v0->y;" + NL +
         I + "b.y = v2->y - v0->y;" + NL + I + "a.z = v1->z - v0->z;" + NL + I + "b.z = v2->z - v0->z;" + NL)
V = [(FD, VD), (SUB, VSUB), (CR, VCR)]
REPL = {
    "base": [],
    "v3d": V,
    "v3d2": [(FD, VD), (SUB, VSUB2), (CR, VCR)],
    "fd2": [(FD, I + "float ax, bx, ay, by, az, bz, scale;" + NL)],
    "fd3": [(FD, I + "float scale, ax, ay, az, bx, by, bz;" + NL)],
}
