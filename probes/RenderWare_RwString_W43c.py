# Wave 43: _rwStringStreamFindAndRead (fn_80483060): the readers written in place in the chunk
# loop instead of as inline functions (one, the other or both).
import os
SCORE = ["fn_80483060"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwString.c"), encoding="utf-8").read()
def body(head):
    a = _src.index(head)
    b = _src.index("\n}\n", a) + 3
    return _src[a:b]
SREAD = body("static inline char *StringStreamRead(")
UREAD = body("static inline char *UnicodeStringStreamRead(")
def inner(fn):
    return fn[fn.index("{") + 1:fn.rindex("}")]
CALL_S = "            return StringStreamRead(string, stream, length);\n"
CALL_U = "            return UnicodeStringStreamRead(string, stream, length);\n"
def inplace(fn):
    # the reader's body as a block of the loop, with its parameters being the loop's variables
    txt = inner(fn).replace("\n    ", "\n            ")
    return "            {" + txt.rstrip() + "\n            }\n"
REPL = {
    "asis": [],
    "s_inplace": [(CALL_S, inplace(SREAD))],
    "u_inplace": [(CALL_U, inplace(UREAD))],
    "both_inplace": [(CALL_S, inplace(SREAD)), (CALL_U, inplace(UREAD))],
}
