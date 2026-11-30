/* CRI: shared helpers between the stream joints and SVM (0x803CACD0..0x803CAF68, wave 45, share c2).
 * A chunk search over a memory range (16-byte headers: a 7-character tag, then the chunk size as
 * eight hex digits, decoded through the ASCII table at 0x80568CE0; Sofdec's header readers use it),
 * the split of a range at a length (used by ADXT, the SJ kinds and Sofdec), and the error relay
 * the SJ kinds report through (it hands the message to SVM). Placed by the layout only: the
 * functions sit between the last SJ kind and SVM and the table opens a .data group of its own.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef struct {
    s8 *data;
    s32 len;
} CriRange;

s32 fn_803AC8DC(const void *a, const void *b, u32 n); /* compares n bytes */
void fn_803CBADC(const char *msg);                     /* SVM: reports an error */

s32 lbl_80568CE0[0x70] = {
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 0, 0, 0, 0, 0,
    0, 10, 11, 12, 13, 14, 15, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 10, 11, 12, 13, 14, 15, 0, 0, 0, 0, 0, 0, 0, 0, 0,
};

/* The chunk size: seven hex digits after the tag. */
static inline s32 ChunkSize(s8 *hdr) {
    s32 i;
    s32 size;

    size = 0;
    for (i = 0; i < 7; i++) {
        size = (size << 4) + lbl_80568CE0[hdr[8 + i]];
    }
    return size;
}

s8 *fn_803CACD0(CriRange *mem, const char *tag, const char *stop, CriRange *found) {
    s8 *p;
    s8 *end;

    found->data = NULL;
    found->len = 0;
    p = mem->data;
    end = mem->data + mem->len;
    while (p < end) {
        if (fn_803AC8DC(p, tag, 7) == 0) {
            found->data = p + 0x10;
            found->len = ChunkSize(p);
            break;
        }
        if (stop != NULL && fn_803AC8DC(p, stop, 7) == 0) {
            return NULL;
        }
        p += ChunkSize(p) + 0x10;
    }
    if (p < end) {
        return p;
    }
    return NULL;
}

void fn_803CAEE4(CriRange *src, s32 len, CriRange *head, CriRange *rest) {
    *head = *src;
    rest->len = head->len;
    if (head->len > len) {
        head->len = len;
    }
    rest->len = rest->len - head->len;
    if (rest->len == 0) {
        rest->data = NULL;
    } else {
        rest->data = head->data + head->len;
    }
}

void fn_803CAF48(const char *msg) {
    fn_803CBADC(msg);
}
