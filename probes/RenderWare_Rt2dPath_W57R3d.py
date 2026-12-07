"""Wave 57 (R3): EXPERIMENT ONLY (adds a store): does a dead clrlwi in fn_804754F4's halving block
(rescheduling it after allocation) give retail's float order there?"""
SCORE = ["fn_804754F4"]
FN = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
CALLS = "            fn_804754F4(sub, left, depth);\n"
A = "            left[1].x = 0.5f * (x0 + x1);\n"
REPL = {
 "end": [(FN, "extern u8 W57probe;\n" + FN), (CALLS, "            W57probe = (u8)depth;\n" + CALLS)],
 "start": [(FN, "extern u8 W57probe;\n" + FN), (A, "            W57probe = (u8)depth;\n" + A)],
 "end_int": [(FN, "extern u8 W57probe;\n" + FN), (CALLS, "            W57probe = depth;\n" + CALLS)],
}
