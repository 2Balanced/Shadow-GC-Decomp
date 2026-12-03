"""Wave 52 (R5): fn_80466194 rewrite - the index fill's address x the header size's spelling."""
import itertools
SCORE = ["fn_80466194"]
F = "        result[streams * 2 + i] = 0xFFFFFFFF;\n"
H = "    u32 headerBytes = streams * 8;\n"
V = {
 "bytes2": "        *(u32 *)((u8 *)result + streams * 8 + i * 4) = 0xFFFFFFFF;\n",
 "ptr": "        (result + streams * 2)[i] = 0xFFFFFFFF;\n",
 "idx": F,
 "ptr2": "        *(result + streams * 2 + i) = 0xFFFFFFFF;\n",
 "ptr3": "        result[streams * 2 + i] = 0xFFFFFFFF;\n".replace("result[streams * 2 + i]", "(&result[streams * 2])[i]"),
}
HB = {"x8": H, "sh3": "    u32 headerBytes = streams << 3;\n", "x2x4": "    u32 headerBytes = streams * 2 * sizeof(u32);\n",
      "x2x4b": "    u32 headerBytes = sizeof(u32) * 2 * streams;\n", "x4x2": "    u32 headerBytes = streams * sizeof(u32) * 2;\n"}
REPL = {}
for (k, v), (hk, hv) in itertools.product(V.items(), HB.items()):
    REPL[k + "_" + hk] = [(F, v), (H, hv)]
