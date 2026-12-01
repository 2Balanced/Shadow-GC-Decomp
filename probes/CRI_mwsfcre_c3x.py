NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
M0 = "static inline void *mwsfcre_Malloc(MwPly *ply, Sint32 size) {" + NL + "    void *p;" + NL
F0 = "static inline void mwsfcre_FreeAll(MwPly *ply) {" + NL
assert M0 in src and F0 in src
M1 = "static inline void *mwsfcre_Malloc(void *hn, Sint32 size) {" + NL + "    MwPly *ply = hn;" + NL + "    void *p;" + NL
M2 = "static inline void *mwsfcre_Malloc(void *hn, Sint32 size) {" + NL + "    void *p;" + NL + "    MwPly *ply = hn;" + NL
F1 = "static inline void mwsfcre_FreeAll(void *hn) {" + NL + "    MwPly *ply = hn;" + NL
REPL = {
 "x1": [(M0, M1)],
 "x2": [(F0, F1)],
 "x3": [(M0, M1), (F0, F1)],
 "x4": [(M0, M2)],
 "x5": [(M0, M2), (F0, F1)],
}
SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec", "MWSFCRE_DestroySfd"]
