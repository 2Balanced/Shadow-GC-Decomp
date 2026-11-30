/* Sofdec SFX's link to SUD (sud.c), 0x803D27DC..0x803D281C: SFX_Init and SFX_Finish (sfx.c) start
 * and stop the user-data module through these two. No data of its own.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx. */
#include "CRI/c3.h"

void fn_803CF92C(void);
void fn_803CF94C(void);

/* Finish. */
void fn_803D27DC(void) {
    fn_803CF92C();
}

/* Init. */
void fn_803D27FC(void) {
    fn_803CF94C();
}
