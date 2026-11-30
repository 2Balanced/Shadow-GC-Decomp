"""SfdHdlRun declaration orders (sfd_hdl.c, wave 46 c7)."""
import itertools
OLD = """static inline s32 SfdHdlRun(SfdHdlList *list, s32 k) {
    s32 i;
    SfdHdlFn **p;
    s32 r;
"""
V=[]
for perm in itertools.permutations(["    s32 i;", "    SfdHdlFn **p;", "    s32 r;"]):
    V.append("static inline s32 SfdHdlRun(SfdHdlList *list, s32 k) {\n" + "\n".join(perm) + "\n")
ALTS = {"m": (OLD, V)}
