SYMBOLS = {}
BODIES = {}
OLDLOOP = """            for (j = 0; j < 200; j++) {
                if (hn->dma_data[i] == 0) {
                    break;
                }
                axrna_wait(100000);
            }
            if (j == 200) {"""
OLDLOOP2 = """            for (j = 0; j < 200; j++) {
                if (hn->dma_flash[i] == 0) {
                    break;
                }
                axrna_wait(100000);
            }
            if (j == 200) {"""
HB = """static int axrna_wait_busy(int *busy) {
    int j;
    int k;
    for (j = 0; j < 200; j++) {
        if (*busy == 0) {
            break;
        }
        for (k = 0; k < 100000; k++) {
        }
    }
    return j;
}

/* Transfer switch: on resets"""
HB2 = """static int axrna_wait_busy(int *busy) {
    int j;
    for (j = 0; j < 200; j++) {
        if (*busy == 0) {
            break;
        }
        axrna_wait(100000);
    }
    return j;
}

/* Transfer switch: on resets"""
HB3 = HB.replace("    int j;\n    int k;\n", "    int k;\n    int j;\n")
REPL = {}
for nm, h in [("hb", HB), ("hb2", HB2), ("hb3", HB3)]:
    REPL[nm] = [("/* Transfer switch: on resets", h),
                (OLDLOOP, "            if (axrna_wait_busy(&hn->dma_data[i]) == 200) {"),
                (OLDLOOP2, "            if (axrna_wait_busy(&hn->dma_flash[i]) == 200) {")]
    REPL[nm + "_j"] = [("/* Transfer switch: on resets", h),
                (OLDLOOP, "            j = axrna_wait_busy(&hn->dma_data[i]);\n            if (j == 200) {"),
                (OLDLOOP2, "            j = axrna_wait_busy(&hn->dma_flash[i]);\n            if (j == 200) {")]
SCORE = ["fn_803CE78C"]
