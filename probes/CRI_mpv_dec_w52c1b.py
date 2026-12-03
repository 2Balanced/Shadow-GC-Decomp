import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
src = open('src/CRI/mpv_dec.c', newline='').read().replace('\r\n', '\n')
a = src.index("static s32 SearchStartCode(SjObj *sj) {")
b = src.index("\n}\n", a) + 3
SS = src[a:b]
SP = SS.replace("static s32 SearchStartCode(SjObj *sj) {\n    SjChunk ck;\n    SjChunk rest;\n", "static s32 SearchStartCodeP(SjObj *sj, SjChunk *ck, SjChunk *rest) {\n")
SP = SP.replace("&ck", "ck").replace("ck.", "ck->").replace("&rest", "rest")
assert "SjChunk ck;" not in SP
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
TOP = "            type = SearchStartCode(sj);\n            if (type == 0) {"
W = "static inline s32 SearchStartCodeW(SjObj *sj, SjChunk *ck, SjChunk *rest) {\n    return SearchStartCodeP(sj, ck, rest);\n}\n\n"
DECL = "    SjChunk ck;\n    SjChunk ck2;\n    SjChunk rest;\n    SjChunk rest2;\n"
lines = DECL.splitlines(True)
REPL = {}
for wn, call in (("w", "SearchStartCodeW(sj, &tck, &trest)"), ("p", "SearchStartCodeP(sj, &tck, &trest)")):
    for pos in range(5):
        for on, ins in (("a", "    SjChunk tck;\n    SjChunk trest;\n"), ("b", "    SjChunk trest;\n    SjChunk tck;\n")):
            d = "".join(lines[:pos]) + ins + "".join(lines[pos:])
            REPL["%s%d%s" % (wn, pos, on)] = [(B.OLD, B.CALL), (FN, B.body(B.D2) + SP + "\n" + W + FN), (DECL, d),
                                             (TOP, TOP.replace("SearchStartCode(sj)", call))]
SCORE = ["fn_803D9580"]
