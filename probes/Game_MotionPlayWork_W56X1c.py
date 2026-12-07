"""Wave 56 (X1): fn_804175C8 on top of W56X1b ixA_f1_o0 (21 rows: &s_done and index*4 swapped, and
the first loop's offset): &s_done as an inline local, the offset as a declared local."""
exec(open("probes/Game_MotionPlayWork_W56X1b.py", encoding="utf-8").read().split("REPL = {")[0])
DECL_LAST = "    Vec3f rootMove;\n    Vec3f position;\n"
assert SRC.index(DECL_LAST, a) > a
BASE = [(DECL_HEAD, heads["ixA"]), (FINAL_OLD, FINAL_NEW)]
SIG = "MotionPlayWork *work, int &index, Vec3f &root"
CALL = (LOOP, "            BlendRootMoves(work, ix, root);\n")
REPL = {"base": [CALL, (ANCH, inl(D1, loop2, SIG) + ANCH)] + BASE}
def done_loop(lp, var):
    return lp.replace("s_done[index]", var + "[index]")
for pos in ("first", "last", "afteri"):
    for ty in ("s32 *done = s_done;", "s32 *done;"):
        if pos == "first":
            d = "    " + ty + "\n" + D1
        elif pos == "last":
            d = D1 + "    " + ty + "\n"
        else:
            d = D1.replace("    int i;\n", "    int i;\n    " + ty + "\n")
        body = done_loop(loop2, "done")
        if ty == "s32 *done;":
            body = body.replace("    for (i = 0;", "    done = s_done;\n    for (i = 0;", 1)
        nm = "done_%s_%s" % (pos, "init" if "=" in ty else "asg")
        REPL[nm] = [CALL, (ANCH, inl(d, body, SIG) + ANCH)] + BASE
for nm in list(REPL):
    REPL[nm + "_off"] = REPL[nm] + [(FIRST, FIRST_OFF), (DECL_LAST, DECL_LAST + "    int off;\n")]
