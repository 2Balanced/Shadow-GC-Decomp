"""Wave 59 (agent G5): ParseEscape with a char * parameter (loads through text are then worst-case
aliased, as retail's schedule and loop need) and alpha read through an inline (its value is then a
temporary created before red's and coloured first). Rows are 0 except where noted. \nN numbers of
ParseEscape's floats / of everything from the conversion double on (retail: floats \n167-\n169,
double \n172, later \n179 \n180 \n181 \n203 \n244), relative to retail:
  base (the source: inline GetAlpha, static inline ParseHex(char *)) +1 / 0 (kept);
  cast, int, ga_ref, ga_idx the same; tern -2 / -3; hex_ns (ParseHex not static) -3 / -3;
  ga_static (static GetAlpha) +3 / +2; hex_const (ParseHex(const char *)) +2 / +1;
  ga_static_hex_const +5 / +4; ga_val 125 rows; ga_nc 67 rows (+1 / 0); no_ga (alpha read
  directly) 84 rows, 0 / -1; no_ga_hex_const 84 rows; restrict (`char *__restrict text`: GC/2.7
  gives the pointee an alias object, as for a const pointee) 38 rows, +1 / +1.
The +1 is GetAlpha's forced-load temporary (one IRO temporary more before the floats); the -1 in
no_ga is the alias object the old source's const parameter had (numbered after the floats)."""
SCORE = ['fn_803424B0__Q37AdvReal9StaffRoll16UnkFont_803424B0FPc']
H = "static inline u8 ParseHex(char *text) {\n"
GA = "inline u8 GetAlpha(const RwIm2DVertex *v) {\n    return v->emissiveColor.alpha;\n}\n"
A0 = "        u8 alpha = GetAlpha(m_vertices);\n"
A1 = "        u8 alpha = GetAlpha(m_vertices[0].emissiveColor);\n"
DEF = "char *UnkFont_803424B0::fn_803424B0(char *text) {\n"
SG = "            float sign;\n            if (*p == '+') {\n                sign = 1.0f;\n            } else {\n                sign = -1.0f;\n            }\n"
MS = "                m_scale = m_baseScale * (0.1f * (sign * (p[1] - '0')) + 1.0f);\n"
HC = (H, "static inline u8 ParseHex(const char *text) {\n")
GS = (GA, "static " + GA)
ND = (A0, "        u8 alpha = m_vertices[0].emissiveColor.alpha;\n")
REPL = {
    'base': [],
    'cast': [(MS, "                m_scale = m_baseScale * (0.1f * (sign * (float)(p[1] - '0')) + 1.0f);\n")],
    'int': [(MS, "                int digit = p[1] - '0';\n                m_scale = m_baseScale * (0.1f * (sign * digit) + 1.0f);\n")],
    'tern': [(SG, "            float sign = *p == '+' ? 1.0f : -1.0f;\n")],
    'ga_ref': [(GA, "inline u8 GetAlpha(const RwRGBA &c) {\n    return c.alpha;\n}\n"), (A0, A1)],
    'ga_idx': [(GA, "inline u8 GetAlpha(const RwIm2DVertex *v, int i) {\n    return v[i].emissiveColor.alpha;\n}\n"),
               (A0, "        u8 alpha = GetAlpha(m_vertices, 0);\n")],
    'ga_val': [(GA, "inline u8 GetAlpha(RwRGBA c) {\n    return c.alpha;\n}\n"), (A0, A1)],
    'ga_nc': [(GA, GA.replace("const RwIm2DVertex", "RwIm2DVertex"))],
    'hex_ns': [(H, "inline u8 ParseHex(char *text) {\n")],
    'ga_static': [GS],
    'hex_const': [HC],
    'ga_static_hex_const': [GS, HC],
    'no_ga': [ND],
    'no_ga_hex_const': [ND, HC],
    'restrict': [(DEF, "char *UnkFont_803424B0::fn_803424B0(char *__restrict text) {\n")],
}
