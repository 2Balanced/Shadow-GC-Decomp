import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
E = _load('CRI_mpv_dec_w51c2e')
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
H = "static inline s32 MpvStartType(char *p) {\n    return fn_803D7224((u8 *)p);\n}\n\n"
REPL = {}
for k in ("t1d2", "t2d2", "t3d2", "t1d1"):
    r = list(E.REPL[k])
    r = [(a, b.replace("t = fn_803D7224((u8 *)p);", "t = MpvStartType(p);")) for a, b in r]
    REPL["s" + k] = r + [(FN, H + FN)]
SCORE = ["fn_803D9580"]
