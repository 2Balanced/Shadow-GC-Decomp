import importlib.util, os, re
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
src = open('src/CRI/mpv_dec.c', newline='').read().replace('\r\n', '\n')
a = src.index("static s32 SearchStartCode(SjObj *sj) {")
b = src.index("\n}\n", a) + 3
SS = src[a:b]
SS2 = SS.replace("SearchStartCode", "SearchStartCodeTop")
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
TOP = "            type = SearchStartCode(sj);\n            if (type == 0) {"
TOP2 = "            type = SearchStartCodeTop(sj);\n            if (type == 0) {"
REPL = {}
for dn, d in (("d1", B.D1), ("d2", B.D2)):
    body = B.body(d)
    REPL["x1" + dn] = [(B.OLD, B.CALL), (FN, body + SS2 + "\n" + FN), (TOP, TOP2)]
    REPL["x2" + dn] = [(B.OLD, B.CALL), (FN, SS2 + "\n" + body + FN), (TOP, TOP2)]
SCORE = ["fn_803D9580"]
