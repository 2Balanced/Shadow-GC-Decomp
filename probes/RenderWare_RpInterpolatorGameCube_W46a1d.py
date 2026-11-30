"""Wave 46 (a1): fn_80464814 with one getter per normals' table: expansion order scales, sizes, types."""
OLD = ("            gqr = (NormalScale(desc->type[1]) << 8) | NormalType(desc->type[1]);\n"
       "            size = NormalSize(desc->type[1]);\n"
       "            extra = (size * 6) & -(desc->size[1] != 0);\n")
T = "desc->type[1]"
V = [
 "            u32 scaleBits = NormalScale(@T@);\n            size = NormalSize(@T@);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = NormalType(@T@) | (scaleBits << 8);\n",
 "            u32 scaleBits = NormalScale(@T@) << 8;\n            size = NormalSize(@T@);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = NormalType(@T@) | scaleBits;\n",
 "            u32 scaleBits = NormalScale(@T@);\n            size = NormalSize(@T@);\n            gqr = NormalType(@T@) | (scaleBits << 8);\n            extra = (size * 6) & -(desc->size[1] != 0);\n",
 "            u8 scaleBits = NormalScale(@T@);\n            size = NormalSize(@T@);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = NormalType(@T@) | (scaleBits << 8);\n",
 "            gqr = NormalScale(@T@) << 8;\n            size = NormalSize(@T@);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr |= NormalType(@T@);\n",
 "            gqr = NormalScale(@T@) << 8;\n            size = NormalSize(@T@);\n            gqr = NormalType(@T@) | gqr;\n            extra = (size * 6) & -(desc->size[1] != 0);\n",
 "            gqr = NormalScale(@T@) << 8;\n            size = NormalSize(@T@);\n            extra = (size * 6) & -(desc->size[1] != 0);\n            gqr = NormalType(@T@) | gqr;\n",
]
ALTS = {"uses": (OLD, [v.replace("@T@", T) for v in V])}
