NL = chr(10)
L481 = "    Sint32 wkSize = 0x4000;" + NL + "    Sint32 sz700 = 0x700;" + NL
TWO = "    wk4000 = mwsfcre_Malloc(ply, wkSize);" + NL + "    wk700 = mwsfcre_Malloc(ply, sz700);"
WRAP = "static inline void *mwsfcre_MallocWk(MwPly *ply, Sint32 size) {" + NL + "    return mwsfcre_Malloc(ply, size);" + NL + "}" + NL + NL + "/* The picture buffers of the frame pool"
REPL = {
 "n1": [(L481, ""), ("/* The picture buffers of the frame pool", WRAP), (TWO, "    wk4000 = mwsfcre_MallocWk(ply, 0x4000);" + NL + "    wk700 = mwsfcre_MallocWk(ply, 0x700);"), ("prm.wkSize = wkSize;", "prm.wkSize = 0x4000;")],
 "n2": [(L481, "    Sint32 sizes[2];" + NL), (TWO, "    sizes[0] = 0x4000;" + NL + "    sizes[1] = 0x700;" + NL + "    wk4000 = mwsfcre_Malloc(ply, sizes[0]);" + NL + "    wk700 = mwsfcre_Malloc(ply, sizes[1]);"), ("prm.wkSize = wkSize;", "prm.wkSize = 0x4000;")],
}
SCORE = ["fn_8040543C"]
USE = (TWO, "    wk4000 = mwsfcre_Malloc(ply, sizes[0]);" + NL + "    wk700 = mwsfcre_Malloc(ply, sizes[1]);")
FIX = ("prm.wkSize = wkSize;", "prm.wkSize = 0x4000;")
REPL = {
 "a1": [(L481, "    Sint32 sizes[2];" + NL), ("    if (n <= 0) {", "    sizes[0] = 0x4000;" + NL + "    sizes[1] = 0x700;" + NL + "    if (n <= 0) {"), USE, FIX],
 "a2": [(L481, "    Sint32 sizes[2];" + NL), ("    sfdWk = mwsfcre_Malloc(", "    sizes[0] = 0x4000;" + NL + "    sizes[1] = 0x700;" + NL + "    sfdWk = mwsfcre_Malloc("), USE, FIX],
 "a3": [(L481, "    Sint32 sizes[2];" + NL), ("    usrBuf = mwsfcre_Malloc(", "    sizes[0] = 0x4000;" + NL + "    sizes[1] = 0x700;" + NL + "    usrBuf = mwsfcre_Malloc("), USE, FIX],
 "a4": [(L481, "    Sint32 sizes[2];" + NL), ("    sfdWk = mwsfcre_Malloc(", "    sizes[0] = 0x4000;" + NL + "    sizes[1] = 0x700;" + NL + "    sfdWk = mwsfcre_Malloc("), USE, ("prm.wkSize = wkSize;", "prm.wkSize = sizes[0];")],
}
USE2 = (TWO, "    wk4000 = mwsfcre_Malloc(ply, sizes[1]);" + NL + "    wk700 = mwsfcre_Malloc(ply, sizes[2]);")
REPL = {
 "b1": [(L481, "    Sint32 sizes[3];" + NL), ("    sfdWk = mwsfcre_Malloc(", "    sizes[1] = 0x4000;" + NL + "    sizes[2] = 0x700;" + NL + "    sfdWk = mwsfcre_Malloc("), USE2, FIX],
 "b2": [(L481, "    Sint32 sizes[3];" + NL), ("    usrBuf = mwsfcre_Malloc(ply, 0x800);", "    sizes[0] = 0x800;" + NL + "    sizes[1] = 0x4000;" + NL + "    sizes[2] = 0x700;" + NL + "    usrBuf = mwsfcre_Malloc(ply, sizes[0]);"), USE2, FIX],
}
