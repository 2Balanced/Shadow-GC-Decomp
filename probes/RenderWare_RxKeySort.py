# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_8049F5B4 (the key sort): the insertion sort behind the sentinel.  Retail: remaining r10,
# element r9, key r8, slot r7, the swap's pointers r6/r5; the slot steps back in the loop test.
SYMBOLS = {"fn_8049F5B4": "void fn_8049F5B4(u8 *base, u32 count, u32 size, u32 keyOffset, u32 minKey, u32 maxKey) {"}

_HEAD = r"""
    u32 index;
    u32 bestKey;
    u32 best;
    u32 remaining;
    u8 *element;
    u32 key;
    u8 *slot;

    if (base == NULL) return;
    if (keyOffset + 4 > size) return;
    if (minKey >= maxKey) return;
    if (count > 5) {
        s32 top;
        if (maxKey != 0) {
            top = 0;
            while ((maxKey >>= 1) != 0) top++;
        } else {
            top = -1;
        }
        fn_8049F3F8(base, base + (count - 1) * size, size, keyOffset, 1 << top);
    }
    if (count <= 1) return;

    /* the smallest of the first five goes to the front as the sentinel */
    index = 4;
    if (count - 1 < 4) index = count - 1;
    best = index;
    bestKey = SORT_KEY(base + index * size, keyOffset);
    index--;
    do {
        key = SORT_KEY(base + index * size, keyOffset);
        if (key < bestKey) {
            bestKey = key;
            best = index;
        }
    } while (index-- != 0);
    if (best != 0) {
        SORT_SWAP(base, base + best * size, size);
    }
"""

BODIES = {"fn_8049F5B4": {
    "s_test": _HEAD + r"""
    remaining = count;
    element = base;
    while (--remaining != 0) {
        element += size;
        key = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
""",
    "s_for": _HEAD + r"""
    remaining = count;
    element = base;
    while (--remaining != 0) {
        element += size;
        key = SORT_KEY(element, keyOffset);
        for (slot = element; SORT_KEY(slot -= size, keyOffset) > key;) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
""",
    "s_forOuter": _HEAD + r"""
    for (remaining = count, element = base; --remaining != 0;) {
        element += size;
        key = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
""",
}}

import itertools as _it
_H2 = _HEAD.replace("    u32 remaining;\n    u8 *element;\n    u32 key;\n    u8 *slot;\n", "")
_D = {"remaining": "    u32 remaining;\n", "element": "    u8 *element;\n", "key": "    u32 key;\n", "slot": "    u8 *slot;\n"}
_TAIL = r"""
    remaining = count;
    element = base;
    while (--remaining != 0) {
        element += size;
        key = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
"""
for _p in _it.permutations(["remaining", "element", "key", "slot"]):
    _decl = "".join(_D[x] for x in _p)
    BODIES["fn_8049F5B4"]["p_" + "_".join(x[:2] for x in _p)] = _H2.replace("    u32 best;\n", "    u32 best;\n" + _decl) + _TAIL
    BODIES["fn_8049F5B4"]["f_" + "_".join(x[:2] for x in _p)] = _decl + _H2 + _TAIL

_H3 = _HEAD.replace("    u32 remaining;\n    u8 *element;\n    u32 key;\n    u8 *slot;\n", "    u32 key;\n")
BODIES["fn_8049F5B4"].update({
    "b_block": _H3 + r"""
    {
        u32 remaining = count;
        u8 *element = base;
        while (--remaining != 0) {
            u32 key2;
            u8 *slot;
            element += size;
            key2 = SORT_KEY(element, keyOffset);
            slot = element;
            while (SORT_KEY(slot -= size, keyOffset) > key2) {
                SORT_SWAP(slot, slot + size, size);
            }
        }
    }
""",
    "b_block2": _H3 + r"""
    {
        u32 remaining;
        u8 *element;
        u32 key2;
        u8 *slot;
        remaining = count;
        element = base;
        while (--remaining != 0) {
            element += size;
            key2 = SORT_KEY(element, keyOffset);
            slot = element;
            while (SORT_KEY(slot -= size, keyOffset) > key2) {
                SORT_SWAP(slot, slot + size, size);
            }
        }
    }
""",
    "b_newkey": _H3.replace("    u32 key;\n", "    u32 key;\n    u32 remaining;\n    u8 *element;\n    u32 key2;\n    u8 *slot;\n") + r"""
    remaining = count;
    element = base;
    while (--remaining != 0) {
        element += size;
        key2 = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key2) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
""",
})

XTRA = {"fn_8049F5B4": r"""
static inline void SortSwapA(u8 *first, u8 *second, u32 size) {
    u32 *a = (u32 *)first;
    u32 *b = (u32 *)second;
    u32 left;
    for (left = size; left >= 4; left -= 4) {
        u32 word = *b;
        *b = *a;
        *a = word;
        a++;
        b++;
    }
}

static inline void SortInsertA(u8 *base, u32 count, u32 size, u32 keyOffset) {
    u32 remaining = count;
    u8 *element = base;
    while (--remaining != 0) {
        u32 key;
        u8 *slot;
        element += size;
        key = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key) {
            SORT_SWAP(slot, slot + size, size);
        }
    }
}

"""}
BODIES["fn_8049F5B4"].update({
    "i_swapfn": _HEAD + r"""
    remaining = count;
    element = base;
    while (--remaining != 0) {
        element += size;
        key = SORT_KEY(element, keyOffset);
        slot = element;
        while (SORT_KEY(slot -= size, keyOffset) > key) {
            SortSwapA(slot, slot + size, size);
        }
    }
""",
    "i_insertfn": _HEAD + "\n    SortInsertA(base, count, size, keyOffset);\n",
})

_INS = XTRA["fn_8049F5B4"][XTRA["fn_8049F5B4"].index("static inline void SortInsertA"):]
for _nm, _a, _b in [
        ("B", "    while (--remaining != 0) {\n        u32 key;\n        u8 *slot;\n        element += size;\n",
              "    while (element += size, --remaining != 0) {\n        u32 key;\n        u8 *slot;\n"),
        ("C", "    while (--remaining != 0) {\n        u32 key;\n        u8 *slot;\n        element += size;\n",
              "    while (--remaining, element += size, remaining != 0) {\n        u32 key;\n        u8 *slot;\n"),
        ("D", "    u32 remaining = count;\n    u8 *element = base;\n    while (--remaining != 0) {\n        u32 key;\n        u8 *slot;\n        element += size;\n",
              "    u32 remaining;\n    u8 *element;\n    for (remaining = count, element = base; --remaining != 0;) {\n        u32 key;\n        u8 *slot;\n        element += size;\n"),
        ("E", "    while (--remaining != 0) {\n        u32 key;\n        u8 *slot;\n        element += size;\n        key = SORT_KEY(element, keyOffset);\n",
              "    while (--remaining != 0) {\n        u32 key;\n        u8 *slot;\n        key = SORT_KEY(element += size, keyOffset);\n"),
]:
    XTRA["fn_8049F5B4"] += _INS.replace("SortInsertA", "SortInsert" + _nm).replace(_a, _b)
    BODIES["fn_8049F5B4"]["i_insert" + _nm] = _HEAD + "\n    SortInsert%s(base, count, size, keyOffset);\n" % _nm
