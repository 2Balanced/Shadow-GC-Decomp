NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
OLD = """    if (fn_803FC04C(hn, 3, &MWSFCRE_PLYX(ply)->f044) != 0) {
        MWSFCRE_PLYX(ply)->f044 = 0;
    }"""
assert OLD in src
V = {
 "s1": """    if (fn_803FC04C(hn, 3, (Sint32 *)((char *)ply + 0x44)) != 0) {
        MWSFCRE_PLYX(ply)->f044 = 0;
    }""",
 "s2": """    if (fn_803FC04C(hn, 3, (Sint32 *)&MWSFCRE_PLYX(ply)->f044) != 0) {
        MWSFCRE_PLYX(ply)->f044 = 0;
    }""",
 "s3": """    if (fn_803FC04C(hn, 3, &MWSFCRE_PLYX(ply)->f044) != 0) {
        ((MwsfcrePlyExt *)ply)->f044 = 0;
    }""",
 "s4": """    if (fn_803FC04C(hn, 3, (void *)&MWSFCRE_PLYX(ply)->f044) != 0) {
        MWSFCRE_PLYX(ply)->f044 = 0;
    }""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
REPL["s5"] = [(OLD, V["s1"].replace("(Sint32 *)((char *)ply + 0x44)", "&MWSFCRE_PLYX(ply)->f044")), ("Sint32 fn_803FC04C(void *sfd, Sint32 idx, Sint32 *v);", "Sint32 fn_803FC04C(void *sfd, Sint32 idx, void *v);")]
SCORE = ["mwPlyCreateSofdec"]
