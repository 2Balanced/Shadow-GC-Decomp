"""Wave 49 (g3): fn_801BFFD8. colsim pair search: retail's r19/r18/r17 come from (a) &filter as a
back-end temporary numbered above AcceptHit's hoisted address (v61) plus one neighbour more on the
object, or (b) self numbered just above the parameters with two coalesced neighbours fewer."""
SCORE = ["fn_801BFFD8"]
NL = chr(10)
D = "    const UnkSweepFilter_801BFF9C *self;" + NL
SET = "    self = &filter;" + NL
CALL = "AcceptHit, self, 0)"
REPL = {
    "base": [],
    "noself": [(D, ""), (SET, ""), (CALL, "AcceptHit, &filter, 0)")],
    "noself_cast": [(D, ""), (SET, ""), (CALL, "AcceptHit, (const UnkSweepFilter_801BFF9C *)&filter, 0)")],
}
