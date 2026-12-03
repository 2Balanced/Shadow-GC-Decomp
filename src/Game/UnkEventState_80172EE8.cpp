/* The event state the event scene and the event manager share (names inferred), and its reset
 * fn_80172EE8. Split from Game/PjsEventActionScene.cpp (wave 52; see Game/PjsEventActionScene.h). */
#include "Game/PjsEventActionScene.h"

/* The addresses of the name table, the event's task holder and the event script once created
 * (the accessors fn_801702E4, fn_801723E0 and fn_80170D8C), and whether the script is built
 * (names inferred). */
UnkNameTable_802DFC7C *lbl_805EF290;
UnkEventHolder_801723E0 *lbl_805EF294;
s8 lbl_805EF298;
UnkObject_80170D8C *lbl_805EF29C;

/* The event state the scene and the event manager share (names inferred). */
s32 lbl_805EF2A0;  /* the event number */
s32 lbl_805EF2A4;  /* the event's point, or -1 (see Game/CenFile.cpp) */
float lbl_805EF2A8; /* the event's clock, in frames */
u8 lbl_805EF2AC[8];
u8 lbl_805EF2B4;   /* set while the next scene is loaded */
u8 lbl_805EF2B5;   /* the clock runs at 30 frames per second */
s32 lbl_805EF2B8;  /* the current .CEN key (see Game/CenFile.cpp) */
u8 lbl_805EF2BC;   /* the clock stops at the camera's end */
/* The cached address of the object behind the accessor at 0x801E60C4 (another unit); retail
 * gives it eight bytes. */
void *lbl_805EF2C0[2];
Vec3f lbl_80580218; /* the base position (see Game/CenFile.cpp) */
Vec3f lbl_80580224; /* the key's position */
Vec3f lbl_80580230; /* their sum */

/* The event camera's angles of view, in degrees (name inferred). */
float lbl_805E6838[2] = {58.0f, 44.0f};

/* Resets the event state (name inferred; the event manager calls it). */
extern "C" void fn_80172EE8(void) {
    lbl_805EF2A0 = -1;
    lbl_805EF2A4 = -1;
    lbl_805EF2A8 = 0.0f;
    memset(lbl_805EF2AC, 0, sizeof(lbl_805EF2AC));
    memset(&lbl_80580218, 0, sizeof(lbl_80580218));
    lbl_805EF2B4 = 0;
}

/* The end of the unit's .sbss (0x805EF2C8): the instance pointer of the memory card object that
 * Game/Advertise.cpp creates on first use. The link keeps this unit's copy; here it is defined in
 * its place (wave 51). Name unknown. */
void *lbl_805EF2C8;
