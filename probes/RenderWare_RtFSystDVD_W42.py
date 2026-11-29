# Wave 42: RtFSystDVD read (fn_8047AC10): the file position passed to OSReport by value as an
# 8-byte structure (retail copies it with lfd/stfd and passes its address).
OLD = '            OSReport("File pointer offset not multiple of 32 %d\\n", file->position);'
TYPES = "typedef struct R5Int64 {\n    s64 value;\n} R5Int64;\n\n"
ANCH = "/* Reads from a file on the DVD: whole aligned blocks"
REPL = {
    "base": [],
    "struct": [(ANCH, TYPES + ANCH),
               (OLD, '            OSReport("File pointer offset not multiple of 32 %d\\n", *(R5Int64 *)&file->position);')],
    "double": [(OLD, '            OSReport("File pointer offset not multiple of 32 %d\\n", *(double *)&file->position);')],
}
SCORE = ["fn_8047AC10"]
