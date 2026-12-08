"""Wave 58 (R2): more @N costs on build/t/m0_nod8.c (@579): switch forms of the copy and of the
no-split path, early returns in the no-split path (W58R2l: the copy's `else if` as an early return
-5, the split paths' early return -1 each, rwToF32's direct return -1).
Results: switch forms change the code (cpsw 32 rows, nssw 8, iasw 88); cpnoelse2 (else { if (!= 3)
return; }) changes nothing; daret2 (both paths with early returns) @577 (-2).
"""
SCORE = ["fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
src = open("build/t/m0_nod8.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def V(*pairs, s=None):
    s = src if s is None else s
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s
CPSW = ("""    if (indexType == 2) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u8 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
        }
    } else if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
        }
    }
}""", """    switch (indexType) {
    case 2: {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u8 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
        }
        break;
    }
    case 3: {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
        }
        break;
    }
    }
}""")
CPNOELSE = ("""            dst = (u8 *)dst + vertexSize;
        }
    } else if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;""", """            dst = (u8 *)dst + vertexSize;
        }
        return;
    }
    if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;""")
CPNOELSE2 = ("""            dst = (u8 *)dst + vertexSize;
        }
    } else if (indexType == 3) {
        u32 k;

        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;""", """            dst = (u8 *)dst + vertexSize;
        }
    } else {
        u32 k;

        if (indexType != 3) {
            return;
        }
        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;""")
DARET = ("""        if (run != 0) {
            COPY_STRIP();
        }
    } else {
        void *dst = out;

        if (indexType == 2) {
            for (i = 0; i < numIndices; i++) {
                *(u8 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
        } else if (indexType == 3) {
            for (i = 0; i < numIndices; i++) {
                *(u16 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
        }
    }
}""", """        if (run != 0) {
            COPY_STRIP();
        }
        return;
    }
    {
        void *dst = out;

        if (indexType == 2) {
            for (i = 0; i < numIndices; i++) {
                *(u8 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
            return;
        }
        if (indexType == 3) {
            for (i = 0; i < numIndices; i++) {
                *(u16 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
        }
    }
}""")
NSSW = ("""        if (indexType == 2) {
            for (i = 0; i < numIndices; i++) {
                *(u8 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
        } else if (indexType == 3) {
            for (i = 0; i < numIndices; i++) {
                *(u16 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
        }""", """        switch (indexType) {
        case 2:
            for (i = 0; i < numIndices; i++) {
                *(u8 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
            break;
        case 3:
            for (i = 0; i < numIndices; i++) {
                *(u16 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
            }
            break;
        }""")
IA = (r"""        if ((type) == GX_INDEX8) {                                                             \
            vtxOffset += 1;                                                                    \
        } else if ((type) == GX_INDEX16) {                                                     \
            vtxOffset += 2;                                                                    \
        }                                                                                      \
""",
r"""        switch (type) {                                                                        \
        case GX_INDEX8:                                                                        \
            vtxOffset += 1;                                                                    \
            break;                                                                             \
        case GX_INDEX16:                                                                       \
            vtxOffset += 2;                                                                    \
            break;                                                                             \
        }                                                                                      \
""")
REPL = {
    "base": [(orig, src)],
    "cpsw": [(orig, V(CPSW))],
    "cpnoelse": [(orig, V(CPNOELSE))],
    "cpnoelse2": [(orig, V(CPNOELSE2))],
    "daret2": [(orig, V(DARET))],
    "nssw": [(orig, V(NSSW))],
    "iasw": [(orig, V(IA))],
    "cpsw_nssw": [(orig, V(CPSW, NSSW))],
}
