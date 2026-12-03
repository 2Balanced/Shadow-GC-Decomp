import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
OLD = """        do {
            type = SearchStartCode(sj);
            if (type == 0) {
                break;
            }
            if (type & mask) {
                err = 0;
                break;
            }
        } while (MoveBytes(sj, 1, 4) == 4);"""
W1 = """        for (;;) {
            type = SearchStartCode(sj);
            if (type == 0) {
                break;
            }
            if (type & mask) {
                err = 0;
                break;
            }
            if (MoveBytes(sj, 1, 4) != 4) {
                break;
            }
        }"""
W2 = """        while ((type = SearchStartCode(sj)) != 0) {
            if (type & mask) {
                err = 0;
                break;
            }
            if (MoveBytes(sj, 1, 4) != 4) {
                break;
            }
        }"""
W3 = """        while ((type = SearchStartCode(sj)) != 0 && !(type & mask)) {
            if (MoveBytes(sj, 1, 4) != 4) {
                goto done;
            }
        }
        if (type != 0) {
            err = 0;
        }"""
REPL = {}
for w, s in (("w1", W1), ("w2", W2), ("w3", W3)):
    REPL[w] = [(OLD, s)]
    for dn in ("d1", "d2"):
        REPL[w + dn] = [(OLD, s)] + B.REPL[dn]
SCORE = ["fn_803D9580"]
