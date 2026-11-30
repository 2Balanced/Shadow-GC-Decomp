"""Wave 45 (w2), written against the wave 44 source (the anchors no longer match the kept result):
RwFreeListAlloc (fn_8047FDB0) with every local hoisted to function scope,
the bitmap scan's variables declared ahead of the block, end and count (retail colours them
first: they take the volatile registers, the block, end and count the saved ones)."""
import os, itertools, random
SCORE = ["fn_8047FDB0"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
D = {"h": "    u32 heapSize;\n", "k": "    R5Link *block;\n", "e": "    void *entry;\n", "p": "    u8 *heap;\n",
     "i": "    u32 i;\n", "l": "    u32 left;\n", "s": "    u8 bits;\n", "t": "    u32 bit;\n", "m": "    u8 mask;\n",
     "n": "    R5Link *end;\n"}
BODY = """    heapSize = freeList->heapSize;
    block = freeList->blockList.next;
    entry = 0;
    while (block != &freeList->blockList && entry == 0) {
        heap = (u8 *)(block + 1);
        left = freeList->entriesPerBlock;
        for (i = 0; i < heapSize; i++) {
            bits = heap[i];
            if (bits != 0xFF) {
                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    mask = 0x80 >> bit;
                    if (!(bits & mask)) {
                        heap[i] = mask | bits;
                        entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +
                                         freeList->entrySize * (i * 8 + bit));
                        break;
                    }
                }
            } else {
                left -= 8;
            }
            if (entry != 0) {
                break;
            }
        }
        block = block->next;
    }
    if (entry == 0) {
        block = (R5Link *)RWSRCGLOBAL(rwmalloc)(
            sizeof(R5Link) + heapSize + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment - 1,
            hint);
        if (block == 0) {
            return 0;
        }
        heap = (u8 *)(block + 1);
        memset(heap, 0, heapSize);
        block->next = freeList->blockList.next;
        block->prev = &freeList->blockList;
        freeList->blockList.next->prev = block;
        freeList->blockList.next = block;
        *heap = 0x80;
        entry = (void *)BLOCKENTRIES(block, heapSize, freeList->alignment);
    }
    return entry;
}
"""
def fn(order, body=BODY):
    return "void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {\n" + "".join(D[k] for k in order) + "\n" + body
REPL = {"base": []}
random.seed(45)
orders = set()
for inner in itertools.permutations("pilstm"):
    for outer in ("hke", "hek", "khe", "keh", "ehk", "ekh"):
        orders.add("".join(inner) + outer)
orders = sorted(orders)
random.shuffle(orders)
for o in orders[:150]:
    REPL["o_" + o] = [(OLD, fn(o))]
for o in ("hkeplistm", "hkepilstm"):
    REPL["o_" + o] = [(OLD, fn(o))]

# Second round: the end in a variable, the new block in a variable of its own, the new block's
# first entry returned directly; each with sampled declaration orders.
def body2(endvar, newvar, ret):
    b = BODY
    if endvar:
        b = b.replace("    entry = 0;\n    while (block != &freeList->blockList", "    entry = 0;\n    end = &freeList->blockList;\n    while (block != end")
    if newvar:
        nb = b[b.index("    if (entry == 0) {"):]
        nb2 = nb.replace("block", "nblock")
        b = b.replace(nb, nb2)
    if ret:
        tgt = "nblock" if newvar else "block"
        b = b.replace("        entry = (void *)BLOCKENTRIES(%s, heapSize, freeList->alignment);\n    }\n    return entry;\n" % tgt,
                      "        return (void *)BLOCKENTRIES(%s, heapSize, freeList->alignment);\n    }\n    return entry;\n" % tgt)
    return b
D["N"] = "    R5Link *nblock;\n"
rnd = random.Random(7)
for endvar in (0, 1):
    for newvar in (0, 1):
        for ret in (0, 1):
            if not (endvar or newvar or ret):
                continue
            keys = list("hkepilstm") + (["n"] if endvar else []) + (["N"] if newvar else [])
            for j in range(40):
                o = keys[:]
                rnd.shuffle(o)
                o = "".join(o)
                REPL["v%d%d%d_%s" % (endvar, newvar, ret, o)] = [(OLD, fn(o, body2(endvar, newvar, ret)))]
            REPL["v%d%d%d_nat" % (endvar, newvar, ret)] = [(OLD, fn("".join(keys), body2(endvar, newvar, ret)))]
REPL["c_siptekhmnl"] = [(OLD, fn("siptekhmnl", body2(1, 0, 1)))]

def body3(loopexpr, bitexpr, final):
    b = body2(1, 0, 1)
    old_loop = "entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +\n                                         freeList->entrySize * (i * 8 + bit));"
    assert old_loop in b
    b = b.replace(old_loop, "entry = (void *)(" + loopexpr + " +\n                                         freeList->entrySize * (" + bitexpr + "));")
    old_fin = "        return (void *)BLOCKENTRIES(block, heapSize, freeList->alignment);\n"
    assert old_fin in b
    b = b.replace(old_fin, final)
    return b
LOOPS = {"m": "BLOCKENTRIES(block, heapSize, freeList->alignment)",
         "a": "(((u32)block + heapSize + (freeList->alignment + sizeof(R5Link) - 1)) & ~(freeList->alignment - 1))",
         "b": "((((u32)block + heapSize) + (freeList->alignment + 7)) & ~(freeList->alignment - 1))",
         "c": "(((u32)block + heapSize + (sizeof(R5Link) - 1 + freeList->alignment)) & ~(freeList->alignment - 1))"}
BITS = {"x": "i * 8 + bit", "y": "bit + i * 8", "z": "(i << 3) + bit"}
FINS = {"r": "        return (void *)BLOCKENTRIES(block, heapSize, freeList->alignment);\n",
        "e": "        entry = (void *)BLOCKENTRIES(block, heapSize, freeList->alignment);\n        return entry;\n",
        "u": "        {\n            u32 first = BLOCKENTRIES(block, heapSize, freeList->alignment);\n            return (void *)first;\n        }\n",
        "h": "        heap = (u8 *)BLOCKENTRIES(block, heapSize, freeList->alignment);\n        return heap;\n"}
for l in LOOPS:
    for bx in BITS:
        for f in FINS:
            REPL["d_%s%s%s" % (l, bx, f)] = [(OLD, fn("siptekhmnl", body3(LOOPS[l], BITS[bx], FINS[f])))]
LOOPS2 = {"p": "(((u32)(heap + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "q": "(((u32)((u8 *)(block + 1) + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "s": "(((u32)(heap + heapSize) + freeList->alignment - 1) & ~(freeList->alignment - 1))",
          "t": "((u32)(heap + heapSize + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "v": "(((u32)block + sizeof(R5Link) + heapSize + (freeList->alignment - 1)) & ~(freeList->alignment - 1))"}
for l in LOOPS2:
    for f in "re":
        REPL["g_%s%s" % (l, f)] = [(OLD, fn("siptekhmnl", body3(LOOPS2[l], BITS["z"], FINS[f])))]
LOOPS3 = {"k": "((((u32)block + heapSize) + (u32)(freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "w": "(((heapSize + (u32)block) + (freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "x": "((((u32)block + heapSize) + (7 + freeList->alignment)) & ~(freeList->alignment - 1))",
          "y": "((((u32)block + heapSize) - (-7 - freeList->alignment)) & ~(freeList->alignment - 1))",
          "z": "((((u32)block + heapSize) + (freeList->alignment + 7)) & (0 - freeList->alignment))",
          "n": "((((u32)block + heapSize) + (freeList->alignment + 7)) & -freeList->alignment)"}
for l in LOOPS3:
    REPL["h_%s" % l] = [(OLD, fn("siptekhmnl", body3(LOOPS3[l], BITS["z"], FINS["r"])))]
LOOPS4 = {"P1": "((u32)((u8 *)block + heapSize + (freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "P2": "((u32)((u8 *)block + heapSize + freeList->alignment + 7) & ~(freeList->alignment - 1))",
          "P3": "((u32)((u8 *)(block + 1) + heapSize + freeList->alignment - 1) & ~(freeList->alignment - 1))",
          "P4": "((u32)((u8 *)(block + 1) + heapSize + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "P5": "((u32)(heap + heapSize + freeList->alignment - 1) & ~(freeList->alignment - 1))",
          "P6": "((u32)(&heap[heapSize] + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "P7": "((u32)((u8 *)block + (heapSize + freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "P8": "(((u32)block + (heapSize + freeList->alignment + 7)) & ~(freeList->alignment - 1))"}
for l in LOOPS4:
    REPL["i_%s" % l] = [(OLD, fn("siptekhmnl", body3(LOOPS4[l], BITS["z"], FINS["r"])))]
A = "freeList->alignment"
BASES = {"B0": ("(u32)block", "+ 7"), "B1": ("(u32)(block + 1)", "- 1"), "B2": ("(u32)heap", "- 1"),
         "B3": ("(u32)block + sizeof(R5Link)", "- 1")}
k = 0
for bn, (base, c) in BASES.items():
    forms = ["%s + heapSize + %s %s" % (base, A, c),
             "%s + heapSize + (%s %s)" % (base, A, c),
             "(%s + heapSize) + (%s %s)" % (base, A, c),
             "%s + (heapSize + %s %s)" % (base, A, c),
             "%s + (heapSize + (%s %s))" % (base, A, c),
             "%s + %s %s + heapSize" % (base, A, c),
             "heapSize + %s + %s %s" % (base, A, c),
             "heapSize + %s + (%s %s)" % (base, A, c),
             "%s %s + %s + heapSize" % (A, c, base),
             "(%s %s) + (%s + heapSize)" % (A, c, base),
             "(%s %s) + %s + heapSize" % (A, c, base)]
    for f in forms:
        for mask in ("~(%s - 1)" % A, "~(%s - 1U)" % A):
            k += 1
            REPL["j%03d" % k] = [(OLD, fn("siptekhmnl", body3("((%s) & %s)" % (f, mask), BITS["z"], FINS["r"])))]
SIG = "void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {\n"
HB = {"h1": "return (base + alignment + 7) & ~(alignment - 1);",
      "h2": "return (base + (alignment + 7)) & ~(alignment - 1);",
      "h3": "return (base + sizeof(R5Link) + alignment - 1) & ~(alignment - 1);",
      "h4": "return (base + sizeof(R5Link) + (alignment - 1)) & ~(alignment - 1);",
      "h5": "u32 mask = alignment - 1;\n    return (base + sizeof(R5Link) + mask) & ~mask;",
      "h6": "return ((base + sizeof(R5Link)) + (alignment - 1)) & ~(alignment - 1);"}
ARGS = {"a1": "R5FirstEntry((u32)block + heapSize, freeList->alignment)",
        "a2": "R5FirstEntry((u32)block + heapSize, (u32)freeList->alignment)",
        "a3": "R5FirstEntry(heapSize + (u32)block, freeList->alignment)"}
for hn, hb in HB.items():
    for an, a in ARGS.items():
        for par in ("u32 base, u32 alignment", "u32 base, const u32 alignment"):
            k += 1
            txt = fn("siptekhmnl", body3(a, BITS["z"], FINS["r"]))
            helper = "static inline u32 R5FirstEntry(%s) {\n    %s\n}\n\n" % (par, hb)
            REPL["k%03d_%s%s" % (k, hn, an)] = [(OLD, helper + txt)]
LOOPS5 = {"T1": "((((u32)block + heapSize) + (s32)(freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "T2": "((((u32)block + heapSize) + ((s32)freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "T3": "(((s32)block + heapSize + ((s32)freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "T4": "((u32)((u8 *)block + heapSize + (s32)(freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "T5": "((u32)(((u8 *)block + heapSize) + (s32)(sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "T6": "((u32)((u8 *)(block + 1) + heapSize + (s32)(freeList->alignment - 1)) & ~(freeList->alignment - 1))",
          "T7": "((u32)((u8 *)block + (s32)heapSize + (s32)(freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "T8": "((u32)((u8 *)block + (s32)(heapSize + sizeof(R5Link)) + (s32)(freeList->alignment - 1)) & ~(freeList->alignment - 1))"}
for l in LOOPS5:
    REPL["l_%s" % l] = [(OLD, fn("siptekhmnl", body3(LOOPS5[l], BITS["z"], FINS["r"])))]
UI = "(unsigned int)freeList->alignment"
LOOPS6 = {"U1": "((((u32)block + heapSize) + (%s + 7)) & ~(freeList->alignment - 1))" % UI,
          "U2": "(((u32)block + heapSize + (%s + sizeof(R5Link) - 1)) & ~(freeList->alignment - 1))" % UI,
          "U3": "(((u32)block + heapSize + %s + sizeof(R5Link) - 1) & ~(freeList->alignment - 1))" % UI,
          "U4": "(((u32)block + (unsigned int)heapSize + (%s + 7)) & ~(%s - 1))" % (UI, UI),
          "U5": "(((unsigned int)block + (unsigned int)heapSize + (%s + 7)) & ~(%s - 1))" % (UI, UI),
          "U6": "((u32)((u8 *)block + heapSize + (%s + 7)) & ~(freeList->alignment - 1))" % UI,
          "U7": "((u32)((u8 *)block + heapSize + (int)(freeList->alignment + 7)) & ~(freeList->alignment - 1))",
          "U8": "((u32)((u8 *)block + heapSize + (int)(freeList->alignment + sizeof(R5Link) - 1)) & ~(freeList->alignment - 1))"}
for l in LOOPS6:
    REPL["m_%s" % l] = [(OLD, fn("siptekhmnl", body3(LOOPS6[l], BITS["z"], FINS["r"])))]
