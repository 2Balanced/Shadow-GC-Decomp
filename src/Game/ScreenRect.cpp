/* UnkScreenRect_80045EFC's constructor (the mangled name is the game's), and two screen positions with static
 * initializers that nothing reads. The file name is inferred. The weak copies of UnkScreenPoint_80045EFC's and
 * UnkScreenSize_80045F84's constructors that the static initializer calls come after it (they are generated
 * last); the static initializer at 0x8004DEDC calls these copies too. */
#include "Game/ScreenRect.h"
#include <dolphin/types.h>

// lbl_805EE158: screen position
static UnkScreenPoint_80045EFC lbl_805EE158 = UnkScreenPoint_80045EFC(0, 340);
// lbl_805EE160: screen size
static UnkScreenSize_80045F84 lbl_805EE160 = UnkScreenSize_80045F84(640, 120);

UnkScreenRect_80045EFC::UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC position, UnkScreenPoint_80045EFC size) : position(position), size(size) {}
