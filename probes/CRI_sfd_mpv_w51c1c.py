SCORE = ["fn_803F7368", "fn_803F5134"]
_src = open("src/CRI/sfd_mpv.c").read().split("\n")
_i = [k for k, l in enumerate(_src) if l.startswith("    p = tmp;")][0]
OLD = "\n".join(_src[_i:_i + 3]) + "\n"
NL = " " + chr(92) + "\n"
def v(*lines):
    return [(OLD, "".join(l + NL for l in lines))]
REPL = {
 "idx": v("    for (i = 0; i < lim; i++) {", "        if ((code = fn_803D7224(&tmp[i])) & (mask)) {"),
 "idx2": v("    for (i = 0; i < lim; i++) {", "        if ((code = fn_803D7224(tmp + i)) & (mask)) {"),
 "pin": v("    p = tmp;", "    for (i = 0; i < lim; i++) {", "        if ((code = fn_803D7224(p++)) & (mask)) {"),
}
