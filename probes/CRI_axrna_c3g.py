SYMBOLS = {"fn_803CDEC0": "void fn_803CDEC0(AxrnaHn *hn) {"}
def mk(ntype="int", trexpr="n / 2", dataDecl="            AxrnaCk rest_out, ck_out, rest_in, ck_in;\n", flashDecl="            AxrnaCk rest, ck;\n", topdecl=""):
    return """    int i;
    %s n;
%s    if (hn == 0) {
        return;
    }
    if (axrna_get_play(hn) == 1) {
        fn_803CE3B8(hn);
    }
    if (axrna_get_tr(hn) == 1) {
        for (i = 0; i < hn->nch_tr; i++) {
%s            if (hn->vc[i] == 0 || hn->dma_data[i] != 0) {
                continue;
            }
            hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck_out);
            hn->sji[i]->vtbl->getChunk(hn->sji[i], 1, ck_out.len, &ck_in);
            n = MIN(ck_in.len, ck_out.len) / 32 * 32;
            fn_803CAEE4(&ck_out, n, &ck_out, &rest_out);
            hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest_out);
            fn_803CAEE4(&ck_in, n, &ck_in, &rest_in);
            hn->sji[i]->vtbl->ungetChunk(hn->sji[i], 1, &rest_in);
            if (n == 0) {
                return;
            }
            if (ck_in.len != ck_out.len) {
                for (;;) {
                }
            }
            hn->ck_in[i] = ck_in;
            hn->ck_out[i] = ck_out;
            hn->tr_data = %s;
            DCFlushRange(hn->ck_in[i].data, hn->ck_in[i].len);
            hn->dma_data[i] = 1;
            fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)ck_in.data,
                        (unsigned long)ck_out.data, n, fn_803CE2DC);
            while (hn->dma_data[i] != 0) {
            }
        }
    } else if (axrna_get_play(hn) == 1 && hn->total_flash < hn->size) {
        for (i = 0; i < hn->nch_tr; i++) {
%s            if (hn->dma_flash[i] != 0) {
                continue;
            }
            hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck);
            n = ck.len / 32 * 32;
            fn_803CAEE4(&ck, n, &ck, &rest);
            hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest);
            if (n == 0) {
                return;
            }
            hn->ck_out[i] = ck;
            hn->tr_flash = %s;
            DCFlushRange(axrna_zero, 0x1000);
            hn->dma_flash[i] = 1;
            fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)axrna_zero,
                        (unsigned long)ck.data, n, fn_803CE210);
            while (hn->dma_flash[i] != 0) {
            }
        }
    }
""" % (ntype, topdecl, dataDecl, trexpr, flashDecl, trexpr)
V = {}
V["a"] = mk(trexpr="(unsigned long)n >> 1")
V["b"] = mk(trexpr="(unsigned long)n / 2")
V["c"] = mk(trexpr="n >> 1")
V["d"] = mk(ntype="unsigned long", trexpr="n >> 1")
BODIES = {"fn_803CDEC0": V}
import re
def mk2(order_top, dataDecl, flashDecl, trexpr="(unsigned long)n >> 1"):
    s = mk(trexpr=trexpr, dataDecl=dataDecl, flashDecl=flashDecl)
    s = s.replace("    int i;\n    int n;\n", order_top)
    return s
V2 = {}
V2["n_in"] = mk2("    int i;\n", "            int n;\n            AxrnaCk rest_out, ck_out, rest_in, ck_in;\n", "            int n;\n            AxrnaCk rest, ck;\n")
V2["n_in2"] = mk2("    int i;\n", "            AxrnaCk rest_out, ck_out, rest_in, ck_in;\n            int n;\n", "            AxrnaCk rest, ck;\n            int n;\n")
V2["ni"] = mk2("    int n;\n    int i;\n", "            AxrnaCk rest_out, ck_out, rest_in, ck_in;\n", "            AxrnaCk rest, ck;\n")
BODIES = {"fn_803CDEC0": V2}
V3 = {}
base = mk(trexpr="(unsigned long)n >> 1")
def ifblock(s):
    s = s.replace("""            if (hn->vc[i] == 0 || hn->dma_data[i] != 0) {
                continue;
            }
""", """            if (hn->vc[i] != 0 && hn->dma_data[i] == 0) {
""")
    s = s.replace("""            while (hn->dma_data[i] != 0) {
            }
""", """            while (hn->dma_data[i] != 0) {
            }
            }
""")
    s = s.replace("""            if (hn->dma_flash[i] != 0) {
                continue;
            }
""", """            if (hn->dma_flash[i] == 0) {
""")
    s = s.replace("""            while (hn->dma_flash[i] != 0) {
            }
""", """            while (hn->dma_flash[i] != 0) {
            }
            }
""")
    return s
V3["ifb"] = ifblock(base)
V3["ifb_nest"] = ifblock(base).replace("if (hn->vc[i] != 0 && hn->dma_data[i] == 0) {", "if (hn->vc[i] != 0) if (hn->dma_data[i] == 0) {")
BODIES = {"fn_803CDEC0": V3}
