"""Wave 44, RenderWare/RpUserData: fn_80452434 (the list copy). Retail's registers read as: the
inlined destroy's array and counter first (r31, r30), then to, from/j, source, i, dest, the string
cursors, and the two byte offsets LAST (r29 in the first loop, r28 in the second, the leftovers).
Shapes that might colour the offsets last."""
SYMBOLS = {"fn_80452434": "void fn_80452434(UserDataList *dest, const UserDataList *source) {"}
DECL = """    UserDataArray *fromArrays;
    UserDataArray *from;
    UserDataArray *to;
    s32 i;
    s32 j;
    char **fromStrings;
    char **toStrings;
    u32 size;

"""
COPY = """    dest->numElements = source->numElements;
    if (dest->numElements > 0) {
        dest->userData = (UserDataArray *)rwAlloc(dest->numElements * sizeof(UserDataArray), 0x3011F);
        %(src)s
        for (i = 0; i < dest->numElements; i++) {
            from = %(from)s;
            to = &dest->userData[i];
            to->format = from->format;
            to->numElements = from->numElements;
            if (from->name != NULL) {
                USERDATA_STRING_COPY(to->name, from->name);
            }
            if (from->data != NULL) {
                size = to->numElements * fn_80452C98(to->format);
                to->data = rwAlloc(size, 0x3011F);
                if (to->format == 3) {
                    fromStrings = (char **)from->data;
                    toStrings = (char **)to->data;
                    for (j = 0; j < to->numElements; j++) {
                        if (fromStrings[j] == NULL) {
                            toStrings[j] = NULL;
                        } else {
                            USERDATA_STRING_COPY(toStrings[j], fromStrings[j]);
                        }
                    }
                } else {
                    memcpy(to->data, from->data, size);
                }
            }
        }
    }
"""
STD = {"src": "", "from": "&source->userData[i]"}
FA = {"src": "fromArrays = source->userData;", "from": "&fromArrays[i]"}
DESTROY_INPLACE = """    if (dest->userData != NULL) {
        for (i = 0; i < dest->numElements; i++) {
            to = &dest->userData[i];
            if (to->name != NULL) {
                rwFree(to->name);
                to->name = NULL;
            }
            if (to->format == 3) {
                toStrings = (char **)to->data;
                for (j = 0; j < to->numElements; j++) {
                    if (toStrings[j] != NULL) {
                        rwFree(toStrings[j]);
                    }
                }
            }
            if (to->data != NULL) {
                rwFree(to->data);
                to->data = NULL;
            }
        }
        rwFree(dest->userData);
    }
    dest->userData = NULL;
    dest->numElements = 0;
"""
DESTROY_HALF = """    if (dest->userData != NULL) {
        for (i = 0; i < dest->numElements; i++) {
            UserDataArrayDestroy(&dest->userData[i]);
        }
        rwFree(dest->userData);
    }
    dest->userData = NULL;
    dest->numElements = 0;
"""
B = {}
B["cur"] = DECL + "    UserDataListDestroy(dest);\n" + COPY % STD
B["inplace"] = DECL + DESTROY_INPLACE + COPY % STD
B["half"] = DECL + DESTROY_HALF + COPY % STD
B["nofromarr"] = DECL + "    UserDataListDestroy(dest);\n" + COPY % {"src": "", "from": "&source->userData[i]"}
B["half_nofromarr"] = DECL + DESTROY_HALF + COPY % {"src": "", "from": "&source->userData[i]"}
BODIES = {"fn_80452434": B}
# the destroy written in place with locals of its own, declared ahead of the copy's
def inplace(arr="array", k="k", strs="strings", loopi="i"):
    return DESTROY_INPLACE.replace("to->", arr + "->").replace("to = ", arr + " = ").replace("toStrings", strs).replace("(j = 0; j <", "(%s = 0; %s <" % (k, k)).replace("[j]", "[%s]" % k).replace("j++", k + "++").replace("(i = 0; i <", "(%s = 0; %s <" % (loopi, loopi)).replace("[i]", "[%s]" % loopi).replace("i++", loopi + "++")
OWN = "    UserDataArray *array;\n    s32 k;\n    char **strings;\n"
B["own_first"] = OWN + DECL + inplace() + COPY % STD
B["own_last"] = DECL.rstrip("\n") + "\n" + OWN + "\n" + inplace() + COPY % STD
B["own_first_i2"] = OWN + "    s32 n;\n" + DECL + inplace(loopi="n") + COPY % STD
B["own_arr_k_first"] = "    UserDataArray *array;\n    s32 k;\n" + DECL.rstrip("\n") + "\n    char **strings;\n\n" + inplace() + COPY % STD
B["own_block"] = DECL + "    {\n    UserDataArray *array;\n    s32 k;\n    char **strings;\n" + inplace() + "    }\n" + COPY % STD
