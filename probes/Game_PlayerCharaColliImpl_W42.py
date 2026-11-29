"""Wave 42: AcceptHit - retail filter r31, candidate r30, collider r29 (GC/2.7 gives the parameter r31)."""
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088"]
H = "static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {\n    const UnkPlayerColliFilter_80097E74 *filter = candidate->m_filter;\n"
E = "    return (candidate->m_attributes & filter->m_mask) != 0;\n}\n"
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
HC = "static bool AcceptHit(UnkPlayerColliCandidate_80099088 *param) {\n"
REPL = {
  "copy_after_prag": [(H, P0 + HC + "    const UnkPlayerColliFilter_80097E74 *filter = param->m_filter;\n    UnkPlayerColliCandidate_80099088 *candidate = param;\n"), (E, E + P1)],
  "copy_first_prag": [(H, P0 + HC + "    UnkPlayerColliCandidate_80099088 *candidate = param;\n    const UnkPlayerColliFilter_80097E74 *filter = candidate->m_filter;\n"), (E, E + P1)],
  "copy_after": [(H, HC + "    const UnkPlayerColliFilter_80097E74 *filter = param->m_filter;\n    UnkPlayerColliCandidate_80099088 *candidate = param;\n")],
  "constcopy_after": [(H, HC + "    const UnkPlayerColliFilter_80097E74 *filter = param->m_filter;\n    UnkPlayerColliCandidate_80099088 *const candidate = param;\n")],
  "constcopy_after_prag": [(H, P0 + HC + "    const UnkPlayerColliFilter_80097E74 *filter = param->m_filter;\n    UnkPlayerColliCandidate_80099088 *const candidate = param;\n"), (E, E + P1)],
  "prag_only": [(H, P0 + H), (E, E + P1)],
  "filter_nc": [(H, H.replace("const UnkPlayerColliFilter_80097E74 *filter", "UnkPlayerColliFilter_80097E74 *filter"))],
  "filter_constptr": [(H, H.replace("const UnkPlayerColliFilter_80097E74 *filter", "const UnkPlayerColliFilter_80097E74 *const filter"))],
  "cand_const": [(H, H.replace("(UnkPlayerColliCandidate_80099088 *candidate)", "(const UnkPlayerColliCandidate_80099088 *candidate)"))],
}
