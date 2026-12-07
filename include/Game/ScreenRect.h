#ifndef GAME_SCREENRECT_H
#define GAME_SCREENRECT_H

#include <dolphin/types.h>

/* A point on the screen, in pixels. Game/ScreenViewport.cpp and Game/CameraScreenSet.cpp declare
 * the same struct locally. The constructors are inline; static objects copy-initialized from them
 * call weak copies (0x80045F90 for UnkScreenPoint_80045EFC, 0x80045F84 for UnkScreenSize_80045F84, both first emitted by
 * Game/ScreenRect.cpp). */
struct UnkScreenPoint_80045EFC {
    UnkScreenPoint_80045EFC(s32 x, s32 y) : x(x), y(y) {}

    s32 x;
    s32 y;
};

/* A size on the screen, in pixels (class name inferred: a second class with UnkScreenPoint_80045EFC's layout,
 * whose constructor has its own weak copy). */
struct UnkScreenSize_80045F84 {
    UnkScreenSize_80045F84(s32 w, s32 h) : w(w), h(h) {}

    s32 w;
    s32 h;
};

/* A rectangle on the screen. Its constructor is out of line (0x80045EFC, Game/ScreenRect.cpp). */
struct UnkScreenRect_80045EFC {
    UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC position, UnkScreenPoint_80045EFC size);

    UnkScreenPoint_80045EFC position;
    UnkScreenPoint_80045EFC size;
};

#endif
