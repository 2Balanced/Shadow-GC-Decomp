# Wave 59 (C6): fn_8040A0E0. W59c6b's r2 (row-end term as the named local `next`, pitch declared
# between bh and out) gives retail's preamble registers; the loop's band of declared locals is
# coloured in descending index (one push pass), so retail's s3 r4, src r6, s2 r7, y r8, bw r9, bh r10,
# pitch r11, out r12, s1 r31, next r30 asks for that declaration order.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W59c6b.py")).read())
V.update({"s1": "    Sint32 s1;\n", "s2": "    Sint32 s2;\n", "s3": "    Sint32 s3;\n", "s4": "    Sint32 s4;\n",
          "x": "    Sint32 x;\n", "skip": "    Sint32 skip;\n", "a": "    Uint32 a;\n", "b": "    Uint32 b;\n"})
REPL = {"base": []}
ORD = {
 "o1": "s3 src s2 y bw bh pitch out s1 R s4 width xs ab",
 "o2": "s3 src s2 y bw bh pitch out s1 s4 R width xs ab",
 "o3": "s3 src s2 y bw bh pitch out s1 s4 width xs ab R",
 "o4": "s3 src s2 y bw bh pitch out s1 R width xs ab s4",
 "o5": "s4 s3 src s2 y bw bh pitch out s1 R width xs ab",
 "o6": "s3 src s2 y bw bh pitch out s1 width xs ab R s4",
}
for k, o in ORD.items():
    REPL[k] = mk(o)
