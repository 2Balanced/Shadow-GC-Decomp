"""Wave 44: InitTextCast, which of the two indices (quad count * 4, vertex index) names the quad
and which the width read-back; the lead byte's type."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
SW = [("SVertexT *q = &v[nv];", "SVertexT *q = &v[n * 4];"), ("(v[n * 4 + 2].m_pos.m_x - v[n * 4].m_pos.m_x)", "(v[nv + 2].m_pos.m_x - v[nv].m_pos.m_x)")]
REPL = {
    "base": [],
    "swap_roles": SW,
    "c_u32": [("        u8 c = *p;\n", "        u32 c = *p;\n")],
    "c_int": [("        u8 c = *p;\n", "        int c = *p;\n")],
    "code_u8c": [("            code = (c << 8) | *++p;", "            code = ((u8)c << 8) | *++p;")],
    "code_or": [("            code = (c << 8) | *++p;", "            code = c << 8;\n            code |= *++p;")],
    "code_first": [("        u8 c = *p;\n        u32 code;\n        if (IsLeadByte(c)) {\n            code = (c << 8) | *++p;\n            i++;\n        } else {\n            code = c;\n        }\n",
                    "        u32 code = *p;\n        if (IsLeadByte(code)) {\n            code = (code << 8) | *++p;\n            i++;\n        }\n")],
    "code_first2": [("        u8 c = *p;\n        u32 code;\n        if (IsLeadByte(c)) {\n            code = (c << 8) | *++p;\n            i++;\n        } else {\n            code = c;\n        }\n",
                    "        u8 c = *p;\n        u32 code = c;\n        if (IsLeadByte(c)) {\n            code = (c << 8) | *++p;\n            i++;\n        }\n")],
    "code_u16": [("        u32 code;\n", "        u16 code;\n")],
    "code_s32": [("        u32 code;\n", "        s32 code;\n")],
    "lead_int": [("inline int IsLeadByte(u8 c) {\n    u8 x = c ^ 0x20;", "inline int IsLeadByte(int c) {\n    u8 x = c ^ 0x20;")],
    "next_var": [("            code = (c << 8) | *++p;", "            p++;\n            code = (c << 8) | *p;")],
}

REPL.update({
    "c_u32_u8": [("        u8 c = *p;\n", "        u32 c = *p;\n"), ("            code = (c << 8) | *++p;", "            code = ((u8)c << 8) | *++p;")],
    "c_int_u8": [("        u8 c = *p;\n", "        int c = *p;\n"), ("            code = (c << 8) | *++p;", "            code = ((u8)c << 8) | *++p;")],
    "c_u32_mask": [("        u8 c = *p;\n", "        u32 c = *p;\n"), ("            code = (c << 8) | *++p;", "            code = ((c << 8) & 0xFF00) | *++p;")],
    "c_u8_mask": [("            code = (c << 8) | *++p;", "            code = ((c << 8) & 0xFF00) | *++p;")],
    "c_u32_lead8": [("        u8 c = *p;\n", "        u32 c = *p;\n"), ("        if (IsLeadByte(c)) {", "        if (IsLeadByte((u8)c)) {"), ("            code = (c << 8) | *++p;", "            code = ((u8)c << 8) | *++p;")],
})
