# Wave 43: RwStreamOpen (fn_80481368): shapes of the inlined initialiser's result.
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwStreamIo.c"), encoding="utf-8").read()
_a = _src.index("static inline RwStream *StreamInitialize(")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
SIG = OLD[:OLD.index("{") + 1]
SCORE = ["fn_80481368"]

CASES_RET = """
    stream->type = type;
    stream->accessType = accessType;
    stream->rwOwned = rwOwned;
    switch (type) {
    case 1:
        if (fn_8047A7C0((void *)data) == -1) {
            return NULL;
        }
        stream->Type.fpFile = (void *)data;
        return stream;
    case 2: {
        void *file = StreamOpenFile((const char *)data, accessType);
        if (file) {
            stream->Type.fpFile = file;
            return stream;
        }
        RWERROR((0x80000002, data));
        return NULL;
    }
    case 3:
        return StreamOpenMemory(stream, accessType, (const RwMemory *)data);
    case 4:
        memcpy(&stream->Type.custom, data, sizeof(RwStreamCustom));
        return stream;
    default:
        RWERROR((0xE));
        return NULL;
    }
"""
REPL = {
    "asis": [],
    "ret_direct": [(OLD, SIG + """
    if (!stream) {
        return NULL;
    }""" + CASES_RET + "}\n")],
    "ret_direct2": [(OLD, SIG + """
    if (stream == NULL) {
        return NULL;
    }""" + CASES_RET + "    return NULL;\n}\n")],
    "res_late": [(OLD, OLD.replace("    RwStream *result = NULL;\n\n    if (!stream) {\n        return result;\n    }",
                                   "    RwStream *result;\n\n    if (!stream) {\n        return NULL;\n    }\n    result = NULL;"))],
    "res_nostream": [(OLD, OLD.replace("    RwStream *result = NULL;\n\n    if (!stream) {\n        return result;\n    }",
                                   "    RwStream *result = NULL;\n\n    if (!stream) {\n        return NULL;\n    }"))],
}
