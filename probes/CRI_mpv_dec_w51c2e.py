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
            if (type & mask) {"""
def new(outer, inner, tv="t"):
    return """        do {
""" + outer + """            {
""" + inner + """                for (;;) {
                    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &sck);
                    if (sck.len < 4) {
                        sj->vtbl->put(sj, 1, &sck);
                        TV = 0;
                        goto found;
                    }
                    p = fn_803D7038((char *)sck.data, sck.len, 0xFFFFFFFF);
                    if (p != NULL) {
                        break;
                    }
                    fn_803CAEE4(&sck, sck.len - 3, &sck, &srest);
                    sj->vtbl->unget(sj, 0, &sck);
                    sj->vtbl->put(sj, 1, &srest);
                }
                TV = fn_803D7224((u8 *)p);
                fn_803CAEE4(&sck, p - (char *)sck.data, &sck, &srest);
                sj->vtbl->unget(sj, 0, &sck);
                sj->vtbl->put(sj, 1, &srest);
            }
        found:
            if (TV == 0) {
                break;
            }
            if (TV & mask) {""".replace("TV", tv)
IN2 = "                SjChunk srest;\n                SjChunk sck;\n                char *p;\n"
IN3 = "                SjChunk srest;\n                SjChunk sck;\n"
REPL = {}
for dn in ('d1', 'd2', 'd3', 'd4'):
    REPL["t1" + dn] = [(OLD, new("            s32 t;\n", IN2))] + B.REPL[dn]
    REPL["t2" + dn] = [(OLD, new("            char *p;\n            s32 t;\n", IN3))] + B.REPL[dn]
    REPL["t3" + dn] = [(OLD, new("            s32 t;\n            char *p;\n", IN3))] + B.REPL[dn]
    REPL["t4" + dn] = [(OLD, new("", IN2.replace("char *p;\n", "char *p;\n                s32 t;\n")))] + B.REPL[dn]
SCORE = ["fn_803D9580"]
