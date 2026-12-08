"""cftcnv wave 59 (C5): the three key-table builders take the table as void * and copy it into a
typed local first (W59C5h 'void': fn_80408740 0 rows)."""
SCORE = ["fn_80408740", "fn_80408BB8", "fn_80408F2C"]
REPL = {"base": []}
A = [
 ("void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, CftEnt *tbl);\nvoid fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2);\nvoid fn_80408BB8(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2);\n",
  "void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, void *p);\nvoid fn_80408740(void *p, Uint8 a0, Uint8 a1, Uint8 a2);\nvoid fn_80408BB8(void *p, Uint8 a0, Uint8 a1, Uint8 a2);\n"),
 ("void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n    CftEnt *cb", "void fn_80408740(void *p, Uint8 a0, Uint8 a1, Uint8 a2) {\n    CftEnt *tbl = p;\n    CftEnt *cb"),
 ("void fn_80408BB8(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {\n    CftEnt *cb", "void fn_80408BB8(void *p, Uint8 a0, Uint8 a1, Uint8 a2) {\n    CftEnt *tbl = p;\n    CftEnt *cb"),
 ("void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, CftEnt *tbl) {\n    CftEnt *y", "void fn_80408F2C(Sint32 mode, Sint32 lo, Sint32 hi, void *p) {\n    CftEnt *tbl = p;\n    CftEnt *y"),
]
REPL["all"] = A
