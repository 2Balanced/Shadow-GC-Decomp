"""Wave 61 (agent G4): Draw, relative to src after W61G4b o_col1 and W61G4c pl_both2 (81 rows).
(2) v[1]: colsim on the traced float graph (state: v[1] f1, retail f2) gives retail's colours for
v[1] and case 0's uEnd/vEnd (32 values off instead of 49) when case 0's waveX, uEnd and vEnd are
numbered above v[1]'s common subexpression (v74), waveX highest (anywhere in 75-77 or ~150: the
CSE band or the back-end temporaries), or when v[1] is numbered among the inner blocks' locals
(32.5-46.5) or above 222. As declared locals the three are v46-v48. Written in place they become
loop invariants the optimizer hoists into the loops' preheaders (where retail computes them)."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

I8 = " " * 8
I16 = " " * 16
I24 = " " * 24
DECL = I8 + "float waveX;\n" + I8 + "float uEnd = u[0] + u[1];\n" + I8 + "float vEnd = v[0] + v[1];\n"
UE0 = I24 + "m_vertices[vertex].u = uEnd;\n"
VE0 = I24 + "m_vertices[vertex].v = vEnd;\n"
WX = I16 + "waveX = m_waveX[column];\n" + I16 + "waveX *= scale;\n"
WY = I24 + "m_vertices[vertex].y = falloff * waveX + py;\n"
REPL = {
    "ip_uv": [(DECL, I8 + "float waveX;\n"), (UE0, I24 + "m_vertices[vertex].u = u[0] + u[1];\n"),
              (VE0, I24 + "m_vertices[vertex].v = v[0] + v[1];\n")],
    "ip_all": [(DECL, ""), (UE0, I24 + "m_vertices[vertex].u = u[0] + u[1];\n"),
               (VE0, I24 + "m_vertices[vertex].v = v[0] + v[1];\n"), (WX, ""),
               (WY, I24 + "m_vertices[vertex].y = falloff * (m_waveX[column] * scale) + py;\n")],
}

# Results: ip_uv 84 rows and Draw's optimizer gap +6 (u[0] + u[1] and v[0] + v[1] become common
# subexpressions of both cases, v80/v82, numbered above v[1]; waveX, still declared, would have to
# be numbered above them too); ip_all 287 (waveX in place is not hoisted out of the i loop: it is
# read in a conditional arm). Neither applied.
