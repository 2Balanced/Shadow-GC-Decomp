import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
TOP = "            type = SearchStartCode(sj);\n            if (type == 0) {"
W = "static inline s32 SearchStartCodeW(SjObj *sj) {\n    return SearchStartCode(sj);\n}\n\n"
W2 = "static inline s32 SearchStartCodeW(SjObj *sj) {\n    s32 t = SearchStartCode(sj);\n    return t;\n}\n\n"
REPL = {}
for dn in ("1", "2", "3", "4"):
    d = getattr(B, "D" + dn)
    for wn, w in (("a", W), ("b", W2)):
        REPL["w" + wn + dn] = [(B.OLD, B.CALL), (FN, B.body(d) + w + FN), (TOP, TOP.replace("SearchStartCode(", "SearchStartCodeW("))]
        REPL["v" + wn + dn] = [(B.OLD, B.CALL), (FN, w + B.body(d) + FN), (TOP, TOP.replace("SearchStartCode(", "SearchStartCodeW("))]
    REPL["n" + dn] = [(TOP, TOP.replace("SearchStartCode(", "SearchStartCodeW(")), (FN, W + FN)]
SCORE = ["fn_803D9580"]
