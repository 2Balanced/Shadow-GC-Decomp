"""Wave 54 (R1): fn_8049C1E0: the block-size loop's node definition as a LATER web of a
function-scope `def` (first web: the entry point's definition in the entry test), so it is
numbered just above the declared locals, after the temporary size's web (colsim: v39 -> 44.5+)."""
SCORE = ["fn_8049C1E0"]
D = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;\n"
E = "                pipeline->nodes[pipeline->entryPoint].nodeDef == NULL) {\n"
E2 = "                (def = pipeline->nodes[pipeline->entryPoint].nodeDef) == NULL) {\n"
SS = "            RwUInt32 sortSize;\n"
TOP = "            RwDlTopSortData *sortDst;\n"
DD = "            RwDlNodeDefinition *def;\n"
REPL = {
 "e_last": [(SS, SS + DD), (E, E2), (D, "                def = pipeline->nodes[i].nodeDef;\n")],
 "e_first": [(TOP, DD + TOP), (E, E2), (D, "                def = pipeline->nodes[i].nodeDef;\n")],
 "e_mid": [("            RwUInt32 tempSize;\n", "            RwUInt32 tempSize;\n" + DD), (E, E2), (D, "                def = pipeline->nodes[i].nodeDef;\n")],
}
