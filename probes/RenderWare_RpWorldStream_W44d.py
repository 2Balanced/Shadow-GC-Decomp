"""Wave 44, RenderWare/RpWorldStream: fn_804556F4, the zero that the object header's stores and
the set-up call's third argument share in retail (r5)."""
SCORE = ["fn_804556F4"]
import os, re
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpWorldStream.c"), encoding="utf-8").read()
PROTO = re.search(r"^[^\n]*fn_8045FCFC\([^\n]*;\n", _src, re.M).group(0)
OBJ = """    ((u8 *)object)[0] = 7;
    ((u8 *)object)[1] = 0;
    ((u8 *)object)[2] = 0;
    ((u8 *)object)[3] = 0;
    object[1] = 0;
    ((u8 *)object)[3] = 1;
    fn_8045FCFC(object, size, 0);
"""
REPL = {"cur": []}
for t in ("u32", "s32", "void *", "u8", "u8 *", "u32 *"):
    REPL["proto_" + t.replace(" ", "").replace("*", "p")] = [(PROTO, "void fn_8045FCFC(u32 *, u32, %s);\n" % t)]
    REPL["proto_ret_" + t.replace(" ", "").replace("*", "p")] = [(PROTO, "u32 *fn_8045FCFC(u32 *, u32, %s);\n" % t)]
REPL["arg_null"] = [(OBJ, OBJ.replace("size, 0);", "size, NULL);"))]
REPL["arg_obj1"] = [(OBJ, OBJ.replace("    object[1] = 0;\n", "").replace("size, 0);", "size, object[1] = 0);"))]
REPL["store_after"] = [(OBJ, OBJ.replace("    object[1] = 0;\n", "    object[1] = (u32)NULL;\n"))]
