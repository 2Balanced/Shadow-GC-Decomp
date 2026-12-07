/* The game's button table (file name inferred; the game does not name this code): each of ten
 * logical buttons maps to up to three pad button masks, and a logical button is held or pressed
 * on a pad when one of its masks is (all its bits, or all of its bits in 0x3C0 or in 0x3C0000).
 * fn_80356260 also remembers the pad that pressed logical button 1. The functions other units call
 * keep their fn_ names; the behaviour and the names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#include <dolphin/types.h>
#include "size_assert.h"

/* The state of one pad as the pad manager keeps it (struct name unknown). */
struct UnkPadState_80051734 {
    /* 0x00 */ u32 m_held;
    /* 0x04 */ u32 field_0x4;
    /* 0x08 */ u32 m_pressed;
    /* 0x0C */ u8 field_0xC[0x28 - 0xC];
};
SIZE_ASSERT(UnkPadState_80051734, 0x28);

/* The pad manager fn_80051734 returns (struct name unknown; see Game/AdvTitle.cpp). */
struct UnkPadInput_80051734 {
    /* 0x00 */ u8 field_0x0[0x28];
    /* 0x28 */ UnkPadState_80051734 m_pads[4];
};

struct UnkPads_80051734 {
    bool fn_80349800(u32 pad, u32 mask, int delay, int interval);
};

extern "C" {
UnkPadInput_80051734 *fn_80051734(void);
}

/* The pad that last pressed logical button 1 (name inferred). */
// lbl_805F0E38: pad
static s32 lbl_805F0E38;
/* The table in use (name inferred). */
static u32 (*lbl_805F0E3C)[3];

/* The default table (name inferred). */
// lbl_8055F680: default buttons
static u32 lbl_8055F680[10][3] = {
    {0x400, 0, 0},
    {0x400, 0x8, 0x1},
    {0x10, 0x2, 0},
    {0x40040, 0, 0},
    {0x80080, 0, 0},
    {0x100100, 0, 0},
    {0x200200, 0, 0},
    {0x800, 0, 0},
    {0x2000, 0, 0},
    {0x1000, 0, 0},
};

/* Whether buttons hold mask (name inferred). */
inline bool Matches(u32 mask, u32 buttons) {
    if ((mask & buttons) == mask) {
        return true;
    }
    u32 part = mask & 0x3C0;
    if (part != 0 && (part & buttons) == part) {
        return true;
    }
    part = mask & 0x3C0000;
    if (part != 0 && (part & buttons) == part) {
        return true;
    }
    return false;
}

/* One mask of a logical button (name inferred). */
inline u32 GetMask(int button, int index) {
    return lbl_805F0E3C[button][index];
}

/* Selects the default table. */
extern "C" void fn_803563C0(void) {
    lbl_805F0E3C = lbl_8055F680;
}

/* Whether logical button button was pressed on pad pad; remembers the pad that pressed button 1.
 * The masks are read through the inline GetMask: a value read through an inline function is a
 * compiler temporary and is coloured apart from the named locals, which gives retail's saved
 * registers (the mask in r30, above the pad offset in r29 and the button row offset in r28). Read
 * in place, the mask took the lowest of the three under 28 shapes (probes/Game_PadButtons.py and
 * probes/Game_PadButtons2.py). */
extern "C" bool fn_80356260(int button, int pad) {
    u32 mask;
    for (int i = 0; i < 3; i++) {
        mask = GetMask(button, i);
        if (mask != 0 && Matches(mask, fn_80051734()->m_pads[pad].m_pressed)) {
            if (button == 1) {
                for (u32 j = 0; j < 2; j++) {
                    u32 other = GetMask(button, i);
                    if (Matches(other, fn_80051734()->m_pads[j].m_pressed)) {
                        lbl_805F0E38 = j;
                    }
                }
            }
            return true;
        }
    }
    return false;
}

/* Whether mask is held on pad, through the pad manager (the object is not used). */
extern "C" bool fn_80356214(UnkPadInput_80051734 *input, u32 pad, u32 mask, int arg3, int arg4) {
    return ((UnkPads_80051734 *)fn_80051734())->fn_80349800(pad, mask, arg3, arg4);
}

/* Whether logical button button is held on pad pad (through fn_80349800).
 * fn_80356214 takes the pad as u32 (as the pad manager's IsRepeated does) while this function has
 * it as int: the conversion is an expression of its own, the loop hoists it like the sibling's
 * `pad * 40`, and the hoisted copy takes that value's register (r29, above the mask and the
 * counter), which is retail's allocation. With both of one type the parameter itself is kept and
 * ranks below the locals (5 rows under some 45 shapes, probes/Game_PadButtons*.py). */
extern "C" bool fn_80356190(int button, int pad) {
    u32 mask;
    for (int i = 0; i < 3; i++) {
        mask = lbl_805F0E3C[button][i];
        if (mask != 0 && fn_80356214(fn_80051734(), pad, mask, 12, 1)) {
            return true;
        }
    }
    return false;
}

/* Whether logical button button is held on pad pad. */
extern "C" bool fn_803560C8(int button, int pad) {
    u32 mask;
    for (int i = 0; i < 3; i++) {
        mask = lbl_805F0E3C[button][i];
        if (mask != 0 && Matches(mask, fn_80051734()->m_pads[pad].m_held)) {
            return true;
        }
    }
    return false;
}

/* The pad that last pressed logical button 1. */
extern "C" s32 fn_803560C0(void) {
    return lbl_805F0E38;
}

extern "C" bool fn_803560B8(void) {
    return false;
}
