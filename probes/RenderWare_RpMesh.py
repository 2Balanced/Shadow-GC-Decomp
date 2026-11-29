"""_rpMeshRead (fn_8045C770) of RenderWare/RpMesh.c (wave 42): retail runs the unrolled index
copy on the chunk count itself (andi. r24,r24,7); GC/2.7 copies the count to r3 first. The wave 40
table (probes/Game_RwCpp22.py) was measured on the C++ draft; this one re-measures in C."""
L = """                    remaining -= count;
                    while (count != 0) {
                        *indices++ = *source++;
                        count--;
                    }
"""
LOOPHEAD = """                while (remaining != 0) {
                    source = buffer;
                    count = 256;
                    if (remaining < 256) {
                        count = remaining;
                    }
"""
DECL = "    u32 count;\n    u32 numMeshes;"
REPL = {
    "base": [],
    "postdec": [(L, "                    remaining -= count;\n                    while (count--) {\n                        *indices++ = *source++;\n                    }\n")],
    "for_ne": [(L, "                    remaining -= count;\n                    for (; count != 0; count--) {\n                        *indices++ = *source++;\n                    }\n")],
    "i_loop": [(L, "                    remaining -= count;\n                    {\n                        u32 i;\n                        for (i = 0; i < count; i++) {\n                            *indices++ = *source++;\n                        }\n                    }\n")],
    "i_loop_buf": [(L, "                    remaining -= count;\n                    {\n                        u32 i;\n                        for (i = 0; i < count; i++) {\n                            *indices++ = buffer[i];\n                        }\n                    }\n")],
    "i_loop_after": [(L, "                    {\n                        u32 i;\n                        for (i = 0; i < count; i++) {\n                            *indices++ = *source++;\n                        }\n                    }\n                    remaining -= count;\n")],
    "i_decl_top": [(DECL, "    u32 count;\n    u32 i;\n    u32 numMeshes;"),
                   (L, "                    remaining -= count;\n                    for (i = 0; i < count; i++) {\n                        *indices++ = *source++;\n                    }\n")],
    "i_decl_top_buf": [(DECL, "    u32 count;\n    u32 i;\n    u32 numMeshes;"),
                       (L, "                    remaining -= count;\n                    for (i = 0; i < count; i++) {\n                        *indices++ = (u16)buffer[i];\n                    }\n")],
    "ternary": [(LOOPHEAD, "                while (remaining != 0) {\n                    source = buffer;\n                    count = (remaining < 256) ? remaining : 256;\n")],
    "ternary_i": [(LOOPHEAD, "                while (remaining != 0) {\n                    source = buffer;\n                    count = (remaining < 256) ? remaining : 256;\n"),
                  (L, "                    remaining -= count;\n                    {\n                        u32 i;\n                        for (i = 0; i < count; i++) {\n                            *indices++ = *source++;\n                        }\n                    }\n")],
    "dec_first": [(L, "                    remaining -= count;\n                    while (count != 0) {\n                        count--;\n                        *indices++ = *source++;\n                    }\n")],
}
SCORE = ["fn_8045C770"]
