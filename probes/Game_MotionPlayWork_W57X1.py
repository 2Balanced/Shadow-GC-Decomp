"""Wave 57 (X1): fn_804175C8 matched with retail's @N count.

Wave 56's shape (ClearRootFlags, BlendRootMoves, OrderAt, LayerAt in the last root loop) was 3 rows
off and 12 temporaries short (the clearing loop as an inline -3, the root loop -10, OrderAt +1).
Measured on it (rows, then the shift of the unit's later @N names):
  every fn_80411700(lbl_805F13A8) of the function through StackTop()   0 rows, -6  (each +1)
  + every loop bound of the function through LayerCount(work)          0 rows, -1  (each +1)
  + case 1's weight scale through WeightScaleAt(work, index)           0 rows,  0  (kept)
Other +1 candidates that also gave 0 rows: ParentAt() for one m_parents read that is not an
assignment to a reused local, a void PushMatrix() wrapper for one push; an accessor whose result
replaces an assignment to a reused local (Header(work), LayerAt in the first loop) costs 0 (the
local's web goes, the inline's result comes). LayerCount() inside ClearRootFlags/BlendRootMoves
stops them being expanded (339 rows): an inline whose body calls another inline is not expanded.
The variants below undo one lever of the kept source each.
"""
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
_e = SRC.index("\n}\n", _a) + 3
FN = SRC[_a:_e]
REPL = {"base": []}
REPL["stack_direct"] = [(FN, FN.replace("StackTop()", "fn_80411700(lbl_805F13A8)"))]  # 3 rows, -6
REPL["count_direct"] = [(FN, FN.replace("< LayerCount(work);", "< work->m_layerCount;"))]  # 0 rows, -5
REPL["scale_direct"] = [(FN, FN.replace("scale = WeightScaleAt(work, index);",
                                        "scale = &work->m_model->m_weightScales[index];"))]  # 0 rows, -1
