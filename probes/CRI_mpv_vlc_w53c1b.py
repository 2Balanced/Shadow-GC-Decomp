import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280 = W.A280 + W.C280
TAIL = W.OLD
NEWP = W.NEW.replace("work - ", "p - ")
FN = "/* Builds the VLC tables"
def ind(s):
    return s.replace("        ", "    ")
def mk(body, sig, call, w=""):
    inl = "static inline void VlcCopyTail(%s) {\n%s%s}\n\n" % (sig, ind(body), w)
    return [(A280 + TAIL, call), (FN, inl + FN)]
REPL = {
 "p1": mk(A280 + NEWP, "u8 *work, u8 *p", "        VlcCopyTail(work, work + 0x300);\n", "    p = 0;\n"),
 "p2": mk(A280 + NEWP, "u8 *work, u8 *p", "        VlcCopyTail(work, work + 0x300);\n"),
 "p3": mk(NEWP, "u8 *p", W.A280 + "        VlcCopyTail(work + 0x300);\n".replace("VlcCopyTail(work + 0x300);\n", "VlcCopyTail(work + 0x300);\n"), "    p = 0;\n"),
 "p4": mk(A280 + NEWP, "u8 *p, u8 *work", "        VlcCopyTail(work + 0x300, work);\n", "    p = 0;\n"),
 "p5": mk(A280 + NEWP, "u8 *work, u8 *p", "        VlcCopyTail(work, work + 0x300);\n", "    p++;\n"),
}
# p3: the 0x280 copy stays outside: put its call before the inline call
REPL["p3"] = [(A280 + TAIL, A280 + "        VlcCopyTail(work + 0x300);\n"), (FN, "static inline void VlcCopyTail(u8 *p) {\n" + ind(NEWP) + "    p = 0;\n}\n\n" + FN)]
SCORE = ["fn_803DE34C"]
