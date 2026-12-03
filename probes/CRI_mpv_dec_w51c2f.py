import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
SS = "/* The start-code search of mpv_api.c's fn_803D841C"
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
REPL = {}
for dn, d in (("d1", B.D1), ("d2", B.D2)):
    body = B.body(d)
    REPL["k" + dn] = [(B.OLD, B.CALL), (SS, "static s32 SearchStartCode(SjObj *sj);\n\n" + body + SS)]
SCORE = ["fn_803D9580"]
