"""Wave 49 (t1, tools/schedtrace.py): the tiling copies with the pre-allocation scheduling pass off
(#pragma scheduling once); the row set-up's li offset,0 is placed last by pass 0's opcode-class rule."""
SCORE = ["fn_8049572C", "fn_804959C0"]
A = "void fn_8049572C(u8 *dst, u8 *src, RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 stride) {"
B = "void fn_804959C0(u8 *dst, u8 *src, RwInt32 width, RwInt32 height, RwInt32 depth, RwInt32 stride) {"
REPL = {
    "once_a": [(A, "#pragma scheduling once\n" + A), (B, "#pragma scheduling twice\n" + B)],
    "once_ab": [(A, "#pragma scheduling once\n" + A)],
}
