"""Wave 46 (a1): fn_804A6CDC with v1/v2 as other kinds (array, swapped names, if-chains)."""
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpMultiTextureGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("void fn_804A6CDC(")
_e = _src.index("\n}\n", _a) + 3
REGION = _src[_a:_e]
alts = []
# 1: a/b swapped declaration with the swap written via v2 temp
alts.append(REGION.replace("            u8 swap = v1;\n            v1 = v2;\n            v2 = swap;\n",
                           "            u8 swap = v2;\n            v2 = v1;\n            v1 = swap;\n"))
# 2: both i<2 arms written in v1, v2 order
alts.append(REGION.replace("            v2 = INDEX(0);\n            v1 = INDEX(2);\n", "            v1 = INDEX(2);\n            v2 = INDEX(0);\n"))
# 3: u32 v1/v2 and casts at the use
r = REGION.replace("    u8 v2;\n    u8 v1;\n", "    u32 v2;\n    u32 v1;\n")
alts.append(r)
# 4: restart in a helper with pointers
helper = """static inline void StripRestart8(const u8 *indices, u32 stride, u32 v0, s32 *i, u8 *v1, u8 *v2) {
    u8 next = indices[stride * (*i + 1)];
    if (v0 == next) {
        *v1 = indices[stride * (*i + 2)];
        (*i)++;
        if (v0 == *v1) {
            *v1 = indices[stride * (*i + 2)];
            (*i)++;
        }
        *v2 = indices[stride * (*i + 2)];
    } else {
        *v1 = *v2;
        *v2 = next;
    }
}

"""
body_old = REGION[REGION.index("        if (v2 == v1) {\n"):REGION.index("        if (i & 1) {")]
alts.append(helper + REGION.replace(body_old, "        if (v2 == v1) {\n            StripRestart8(indices, stride, v0, &i, &v1, &v2);\n        }\n"))
alts.append(helper + REGION.replace(body_old, "        if (v1 == v2) {\n            StripRestart8(indices, stride, v0, &i, &v1, &v2);\n        }\n"))
# 5: compare order
alts.append(REGION.replace("        if (v2 == v1) {\n", "        if (v1 == v2) {\n"))
ALTS = {"region": (REGION, alts)}
