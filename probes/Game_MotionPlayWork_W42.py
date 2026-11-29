"""Wave 42: fn_8041CFB0, the weight scale's address (retail: the base in r4, the scaled index in
r5, the sum in the base's register): operand orders of the address."""
SCORE = ["fn_8041CFB0"]
A = "        weightScale = &model->m_weightScales[index];\n"
REPL = {
  "base": [],
  "idx_first": [(A, "        weightScale = index + model->m_weightScales;\n")],
  "idx_sub": [(A, "        weightScale = &index[model->m_weightScales];\n")],
  "bytes_idx_first": [(A, "        weightScale = (MotionWeightScale *)((u32)index * sizeof(MotionWeightScale) + (u32)model->m_weightScales);\n")],
  "bytes_base_first": [(A, "        weightScale = (MotionWeightScale *)((u32)model->m_weightScales + (u32)index * sizeof(MotionWeightScale));\n")],
}
SIG = 'extern "C" int fn_8041CFB0(const MotionModel *model, int index, u32 key, float scale, float offset) {'
DEC = "int fn_8041CFB0(const MotionModel *model, int index, u32 key, float scale, float offset);"
def ptype(t):
    return [(SIG, SIG.replace("int index", t + " index")), (DEC, DEC.replace("int index", t + " index"))]
REPL.update({
  "u32_index": ptype("u32"),
  "long_index": ptype("long"),
  "ulong_index": ptype("unsigned long"),
})
