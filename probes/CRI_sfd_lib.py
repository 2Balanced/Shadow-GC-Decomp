ALTS = {
    "cp": ("""    lbl_805CABA8.cprm.b = cprm[1];
    lbl_805CABA8.cprm.a = cprm[0];""", [
        """    lbl_805CABA8.cprm = *(SflibCprm *)cprm;""",
        """    lbl_805CABA8.cprm.a = ((SflibCprm *)cprm)->a;
    lbl_805CABA8.cprm.b = ((SflibCprm *)cprm)->b;""",
        """    {
        s32 b = cprm[1];
        s32 a = cprm[0];
        lbl_805CABA8.cprm.a = a;
        lbl_805CABA8.cprm.b = b;
    }""",
        """    {
        SflibCprm c = *(SflibCprm *)cprm;
        lbl_805CABA8.cprm = c;
    }""",
        """    lbl_805CABA8.cprm.a = *cprm;
    lbl_805CABA8.cprm.b = cprm[1];""",
        """    memcpy(&lbl_805CABA8.cprm, cprm, 8);""",
    ]),
}
ALTS["cp"][1].extend([
        """    {
        s32 a = cprm[0];
        s32 b = cprm[1];
        lbl_805CABA8.cprm.a = a;
        lbl_805CABA8.cprm.b = b;
    }""",
        """    {
        s32 b = cprm[1];
        s32 a = cprm[0];
        lbl_805CABA8.cprm.b = b;
        lbl_805CABA8.cprm.a = a;
    }""",
        """    {
        s32 a, b;
        b = cprm[1];
        a = cprm[0];
        lbl_805CABA8.cprm.a = a;
        lbl_805CABA8.cprm.b = b;
    }""",
        """    {
        s32 a, b;
        a = cprm[0];
        b = cprm[1];
        lbl_805CABA8.cprm.a = a;
        lbl_805CABA8.cprm.b = b;
    }""",
])
