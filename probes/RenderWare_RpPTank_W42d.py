"""Wave 42, RenderWare/RpPTank.c: fn_804480C8 (create), the order of the defaults' stores."""
import os, itertools
SCORE = ["fn_804480C8"]
NL = chr(10)
F = '        fn_8045B270(*atomic->m_geometry->m_materials, NULL);\n        tank->m_constPivot = pivot;\n        tank->m_constSize = size;\n        tank->m_constRotate = 0.0f;\n        tank->m_constMatrix.right.x = tank->m_constMatrix.up.y = tank->m_constMatrix.at.z = 1.0f;\n        tank->m_constMatrix.pos.x = tank->m_constMatrix.pos.y = tank->m_constMatrix.pos.z =\n            tank->m_constMatrix.up.z = tank->m_constMatrix.at.x = tank->m_constMatrix.at.y =\n                tank->m_constMatrix.right.y = tank->m_constMatrix.right.z = tank->m_constMatrix.up.x = 0.0f;\n        tank->m_constMatrix.flags |= 0x20003;\n'  # the source snapshot this table was written against
I = "        "
G = {
 "p": I + "tank->m_constPivot = pivot;" + NL,
 "s": I + "tank->m_constSize = size;" + NL,
 "r": I + "tank->m_constRotate = 0.0f;" + NL,
 "c": I + "tank->m_constColor = colour;" + NL + "".join(I + "tank->m_constVtxColor[%d] = colour;" % k + NL for k in range(4)),
 "u": "".join(I + "tank->m_constUV[%d] = uvs[%d];" % (k, k) + NL for k in range(4)),
 "m": (I + "tank->m_constMatrix.right.x = tank->m_constMatrix.up.y = tank->m_constMatrix.at.z = 1.0f;" + NL +
       I + "tank->m_constMatrix.pos.x = tank->m_constMatrix.pos.y = tank->m_constMatrix.pos.z =" + NL +
       I + "    tank->m_constMatrix.up.z = tank->m_constMatrix.at.x = tank->m_constMatrix.at.y =" + NL +
       I + "        tank->m_constMatrix.right.y = tank->m_constMatrix.right.z = tank->m_constMatrix.up.x = 0.0f;" + NL +
       I + "tank->m_constMatrix.flags |= 0x20003;" + NL),
}
HEAD = I + "fn_8045B270(*atomic->m_geometry->m_materials, NULL);" + NL
REPL = {"base": []}
for o in ["srpmcu", "srpcmu", "srpcum", "srpumc", "psrmcu", "rspmcu", "spmrcu", "srmpcu"]:
    REPL[o] = [(F, HEAD + "".join(G[c] for c in o))]
