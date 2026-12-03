import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
H = """static inline u32 *BsAlign(void *p) { return (u32 *)((u32)p & ~3); }
static inline s32 BsBits(void *p, u32 *ptr) { return ((u32)p - (u32)ptr) << 3; }

"""
def case(decl, pa, ba):
    return """        case 0x20: {
""" + decl + """
            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            ptr = """ + pa + """;
            bits = """ + ba + """;
            fn_803D86FC(h, h->ck.data, h->ck.len);
            fn_803CAEE4(&h->ck, (u8 *)(ptr + 1) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest2);
            sj->vtbl->unget(sj, 0, &h->ck);
            sj->vtbl->put(sj, 1, &rest2);
            SearchStartCode(sj);
            break;
        }"""
PD = "            u32 *ptr;\n            s32 bits;\n"
BD = "            s32 bits;\n            u32 *ptr;\n"
PA = ["BsAlign(h->ck.data)", "(u32 *)((u32)h->ck.data & ~3)"]
BA = ["BsBits(h->ck.data, ptr)", "((u32)h->ck.data - (u32)ptr) << 3"]
REPL = {}
for i, d in enumerate((PD, BD)):
    for j, pa in enumerate(PA):
        for k, ba in enumerate(BA):
            REPL["r%d%d%d" % (i, j, k)] = [(B.OLD, case(d, pa, ba)), (FN, H + FN)]
SCORE = ["fn_803D9580"]
