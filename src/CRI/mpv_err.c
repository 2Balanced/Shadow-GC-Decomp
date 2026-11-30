/* CRI MPV: error reporting, 0x803D7940..0x803D7A90 (range c4, wave 45).
 * fn_803D7940 records an error code in a handle (or, without one, in the library's state
 * lbl_805C8D48) and calls the error callback; fn_803D79C8 sets a handle's callback (error
 * 0xFF030203).  fn_803D7940 is expanded into fn_803D79C8 but called out of line by every later
 * MPV function, so the file ends at fn_803D7A70.  .bss: the library's error state.
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

MpvErrInfo lbl_805C8D48;

/* Records an error code and reports it to the callback; returns the code. */
s32 fn_803D7940(MpvHandle *h, s32 code) {
    if (h == NULL) {
        lbl_805C8D48.code = code;
        if (code != 0 && lbl_805C8D48.func != NULL) {
            lbl_805C8D48.func(lbl_805C8D48.obj, code);
        }
    } else {
        h->errCode = code;
        if (code != 0 && h->errFunc != NULL) {
            h->errFunc(h->errObj, code);
        }
    }
    return code;
}

/* Sets a handle's error callback. */
s32 fn_803D79C8(MpvHandle *h, MpvErrFn func, void *obj) {
    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x203));
    }
    h->errFunc = func;
    h->errObj = obj;
    return 0;
}

/* Clears an error state. */
void fn_803D7A54(MpvErrInfo *err) {
    err->func = NULL;
    err->obj = NULL;
    err->code = 0;
    err->unk0C = 0;
    err->unk10 = 0;
}

/* Clears the library's error state. */
void fn_803D7A70(void) {
    fn_803D7A54(&lbl_805C8D48);
}
