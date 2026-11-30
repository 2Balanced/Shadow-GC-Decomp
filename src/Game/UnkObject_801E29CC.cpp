/* A small class of its own translation unit (class and file names unknown): its constructor,
 * which clears the byte at 0x8, and the pointer to its one instance, which
 * Game/UnkSystemManager_801E2128.cpp makes on first use (fn_801E606C, 12 bytes).
 *
 * Split from Game/GameSystem.cpp in wave 44: retail's .sbss has 4 bytes of padding between
 * GameSystem's last object (0x805EF9E0) and the pointer (0x805EF9E8), which is the 8-byte
 * alignment between two units, and the constructor is the first function after GameSystem's.
 * Names are inferred. */
#include <dolphin/types.h>

/* The class as far as the constructor shows it (its instance takes 12 bytes). */
struct UnkObject_801E29CC {
    /* 0x0 */ u8 field_0x0[0x8];
    /* 0x8 */ u8 field_0x8;
};

/* The instance (set by fn_801E606C). */
UnkObject_801E29CC *lbl_805EF9E8;

/* The constructor, called by its address name. */
extern "C" void fn_801E29CC(UnkObject_801E29CC *object) {
    object->field_0x8 = 0;
}
