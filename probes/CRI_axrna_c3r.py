SYMBOLS = {}
BODIES = {}
OLD = """            int top, end, cur;
            if (hn->vc[i] == 0) {
                continue;
            }
            top = hn->adr[i];
            cur = top + ofs;
            end = top + hn->size - 1;
            addr.loop_flag = 1;
            addr.format = 10;
            addr.loop_hi = top >> 16;
            addr.loop_lo = top;
            addr.end_hi = end >> 16;
            addr.end_lo = end;
            addr.cur_hi = cur >> 16;
            addr.cur_lo = cur;
"""
HELP = """static void axrna_set_addr(AxrnaAddr *addr, int top, int end, int cur) {
    addr->loop_flag = 1;
    addr->format = 10;
    addr->loop_hi = top >> 16;
    addr->loop_lo = top;
    addr->end_hi = end >> 16;
    addr->end_lo = end;
    addr->cur_hi = cur >> 16;
    addr->cur_lo = cur;
}

/* Play switch. */"""
REPL = {}
REPL["h1"] = [("/* Play switch. */", HELP), (OLD, """            if (hn->vc[i] == 0) {
                continue;
            }
            axrna_set_addr(&addr, hn->adr[i], hn->adr[i] + hn->size - 1, hn->adr[i] + ofs);
""")]
REPL["h2"] = [("/* Play switch. */", HELP), (OLD, """            int top;
            if (hn->vc[i] == 0) {
                continue;
            }
            top = hn->adr[i];
            axrna_set_addr(&addr, top, top + hn->size - 1, top + ofs);
""")]
REPL["h3"] = [("/* Play switch. */", HELP), (OLD, """            if (hn->vc[i] == 0) {
                continue;
            }
            axrna_set_addr(&addr, hn->adr[i], hn->adr[i] + (hn->size - 1), hn->adr[i] + ofs);
""")]
HELP2 = HELP.replace("AxrnaAddr *addr, int top, int end, int cur", "AxrnaAddr *addr, int top, int len, int ofs").replace("end >> 16", "(top + len - 1) >> 16").replace("addr->end_lo = end", "addr->end_lo = top + len - 1").replace("cur >> 16", "(top + ofs) >> 16").replace("addr->cur_lo = cur", "addr->cur_lo = top + ofs")
REPL["h4"] = [("/* Play switch. */", HELP2), (OLD, """            if (hn->vc[i] == 0) {
                continue;
            }
            axrna_set_addr(&addr, hn->adr[i], hn->size, ofs);
""")]
SCORE = ["fn_803CE600"]
