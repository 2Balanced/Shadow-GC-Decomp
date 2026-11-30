# Wave 44: the DVD read (fn_8047AC10): with the refill's rounded length formed first (W44, retail's
# instructions), spellings of the loop's position test, of the aligned read's size and of the
# refill's operands.
import itertools, importlib.util, os
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtFSystDVD_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_8047AC10"]
H = "        fn_80377BC0();\n"
T = {
 "t1": H + "        if (file->position < 0 || !(file->position < file->length)) {\n            return 0;\n        }\n",
 "t3": H + "        if (file->position < 0 || file->position >= file->length) {\n            return 0;\n        }\n",
 "t6": H + "        if (!(file->position >= 0 && file->position < file->length)) {\n            return 0;\n        }\n",
 "t7": H + "        if (file->position < 0) {\n            return 0;\n        }\n        if (!(file->position < file->length)) {\n            return 0;\n        }\n",
 "t8": H + "        if (0 > file->position || !(file->length > file->position)) {\n            return 0;\n        }\n",
 "t9": H + "        if (file->position < 0LL || !(file->position < file->length)) {\n            return 0;\n        }\n",
 "ta": H + "        if (file->position >= 0 && file->position < file->length) {\n        } else {\n            return 0;\n        }\n",
}
R = {
 "r1": _m.R["r1"],
 "r6": "            s32 end = (file->length + 31) & ~31;\n            s32 offset = (s32)file->position - fileMisalign;\n            s32 count = file->bufferSize;\n",
 "r7": "            s32 end = ((s32)file->length + 31) & ~31;\n            s32 offset = file->position - fileMisalign;\n            s32 count = file->bufferSize;\n",
 "r8": "            s32 end = (file->length + 31) & ~31LL;\n            s32 offset = file->position - fileMisalign;\n            s32 count = file->bufferSize;\n",
 "r9": "            s32 end = (file->length + 31) & ~31;\n            s32 offset = file->position - (s64)fileMisalign;\n            s32 count = file->bufferSize;\n",
}
COLD = "            s32 count = fn_8047A978(file, buffer, remaining & ~31, (u32)file->position, file->field_0x18);\n"
C = {
 "c0": COLD,
 "c1": "            s32 count = remaining & ~31;\n\n            count = fn_8047A978(file, buffer, count, (u32)file->position, file->field_0x18);\n",
 "c2": "            s32 count;\n\n            bytes = remaining & ~31;\n            count = fn_8047A978(file, buffer, bytes, (u32)file->position, file->field_0x18);\n",
}
REPL = {}
for tk, rk, ck in itertools.product(T, R, C):
    rep = [(_m.TOLD, T[tk]), (_m.ROLD, R[rk])]
    if ck != "c0": rep.append((COLD, C[ck]))
    REPL["%s_%s_%s" % (tk, rk, ck)] = rep
