"""Wave 45 (w1), RpUserData fn_80452434: inner string loop and from's offset."""
SCORE = ["fn_80452434"]
INNER = """                    for (j = 0; j < to->numElements; j++) {
                        if (fromStrings[j] == NULL) {
                            toStrings[j] = NULL;
                        } else {
                            USERDATA_STRING_COPY(toStrings[j], fromStrings[j]);
                        }
                    }"""
PTR = """                    for (j = 0; j < to->numElements; j++, fromStrings++, toStrings++) {
                        if (*fromStrings == NULL) {
                            *toStrings = NULL;
                        } else {
                            USERDATA_STRING_COPY(*toStrings, *fromStrings);
                        }
                    }"""
PTR2 = """                    for (j = 0; j < to->numElements; j++) {
                        if (*fromStrings == NULL) {
                            *toStrings = NULL;
                        } else {
                            USERDATA_STRING_COPY(*toStrings, *fromStrings);
                        }
                        fromStrings++;
                        toStrings++;
                    }"""
F = "            from = &source->userData[i];\n"
FO = "            from = (UserDataArray *)((u8 *)source->userData + i * sizeof(UserDataArray));\n"
HELPF = "static inline UserDataArray *UserDataListArray("
REPL = {
 "ptr": [(INNER, PTR)],
 "ptr2": [(INNER, PTR2)],
 "fo": [(F, FO)],
 "ptr_fo": [(INNER, PTR), (F, FO)],
 "cfrom": [(F, "            from = (UserDataArray *)&source->userData[i];\n")],
 "fromconst": [("    UserDataArray *from;\n    UserDataArray *to;\n    s32 i;\n    s32 j;\n    char **fromStrings;", "    const UserDataArray *from;\n    UserDataArray *to;\n    s32 i;\n    s32 j;\n    char **fromStrings;")],
 "srcnc": [("void fn_80452434(UserDataList *dest, const UserDataList *source) {", "void fn_80452434(UserDataList *dest, UserDataList *source) {")],
}
