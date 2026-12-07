/* The screen layouts of the camera system (no RTTI; the file and every name here are inferred).
 * A table of five viewports describes the full screen and the two halves of a screen split side
 * by side or one above the other: the viewport index of each player of each layout, its rectangles
 * in two screen sizes and its scale. A CameraScreen (Game/CameraScreen.h) gives a viewport its
 * own camera and z rasters (sub-rasters of the screen's) and installs them as the screen's current
 * ones. The unit before this one (Game/CameraScreenSet.cpp) uses all of it. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
#include "Game/CameraScreen.h"
#include "Game/MathTypes.h"
#include <dolphin/types.h>
#include "size_assert.h"

/* A RenderWare raster (opaque here). */
struct RwRaster;

/* A RenderWare rectangle. */
struct RwRect {
    s32 x;
    s32 y;
    s32 w;
    s32 h;
};

/* The screen (see WatchCamera.cpp): its current camera and z rasters at 0x60 and 0x64. */
struct UnkScreen_8000DCC0 {
    /* 0x00 */ u8 field_0x0[0x60];
    /* 0x60 */ RwRaster *m_raster;
    /* 0x64 */ RwRaster *m_zRaster;
};

/* What fn_8000DCC0 returns (see WatchCamera.cpp): the screen and its rasters (meanings of 0x4 to
 * 0xC inferred from their use here). */
struct UnkScreenHolder_8000DCC0 {
    /* 0x0 */ UnkScreen_8000DCC0 *m_screen;
    /* 0x4 */ RwRaster *m_raster;
    /* 0x8 */ RwRaster *m_parentRaster;
    /* 0xC */ RwRaster *m_zRaster;
};

extern "C" {
UnkScreenHolder_8000DCC0 *fn_8000DCC0(void);
/* RenderWare raster creation, destruction and sub-rasters (RwRasterCreate, RwRasterDestroy and
 * RwRasterSubRaster by their arguments). */
RwRaster *fn_80489E74(s32 width, s32 height, s32 depth, s32 flags);
s32 fn_80489BDC(RwRaster *raster);
RwRaster *fn_80489DC4(RwRaster *raster, RwRaster *parent, RwRect *rect);
/* vector * scale (behaviour inferred from its body). */
UnkVec2f_8000A9E8 fn_80033934(const UnkVec2f_8000A9E8 *vector, float scale);
}

/* A point or a size on the screen, in pixels. */
struct UnkScreenPoint_80045EFC {
    UnkScreenPoint_80045EFC(s32 x, s32 y) : x(x), y(y) {}
    UnkScreenPoint_80045EFC(const UnkScreenPoint_80045EFC &point) : x(point.x), y(point.y) {}

    s32 x;
    s32 y;
};

/* A rectangle on the screen. Its constructor is out of line (0x80045EFC); its copy constructor
 * calls the inline one of UnkScreenPoint_80045EFC, so it is not inlined but emitted here. */
struct UnkScreenRect_80045EFC {
    UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC position, UnkScreenPoint_80045EFC size);
    UnkScreenRect_80045EFC(const UnkScreenRect_80045EFC &rect) : position(rect.position), size(rect.size) {}

    UnkScreenPoint_80045EFC position;
    UnkScreenPoint_80045EFC size;
};

/* One viewport of a screen layout. */
struct UnkScreenViewport_80273298 {
    UnkScreenViewport_80273298(s32 player, s32 layout, UnkScreenRect_80045EFC rect, UnkScreenRect_80045EFC rect2, const UnkVec2f_8000A9E8 &scale)
        : player(player), layout(layout), rect(rect), rect2(rect2), scale(scale) {}
    ~UnkScreenViewport_80273298() {}

    /* 0x00 */ s32 player; /* the player's index within the layout */
    /* 0x04 */ s32 layout; /* 0 full screen, 1 split side by side, 2 split one above the other */
    /* 0x08 */ UnkScreenRect_80045EFC rect;  /* in the screen size s_screenSize */
    /* 0x18 */ UnkScreenRect_80045EFC rect2; /* in the screen size s_screenSize2 */
    /* 0x28 */ UnkVec2f_8000A9E8 scale;
};
SIZE_ASSERT(UnkScreenViewport_80273298, 0x30);

/* The screen size, set up by the camera unit's static initializer. */
extern "C" UnkScreenPoint_80045EFC lbl_805F0160;

// lbl_805F0180: screen size
static UnkScreenPoint_80045EFC lbl_805F0180 = lbl_805F0160;
// lbl_805F0188: screen size 2
static UnkScreenPoint_80045EFC lbl_805F0188 = lbl_805F0160;
/* The aspect correction of the viewports' scale. */
static UnkVec2f_8000A9E8 lbl_805F0190(1.0f, 1.0714285f);

// lbl_80584104: viewports
static UnkScreenViewport_80273298 lbl_80584104[] = {
    UnkScreenViewport_80273298(0, 0, UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), lbl_805F0180),
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), lbl_805F0188), UnkVec2f_8000A9E8(1.0f, 1.0f)),
    UnkScreenViewport_80273298(0, 1, UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), UnkScreenPoint_80045EFC(lbl_805F0180.x / 2, lbl_805F0180.y)),
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), UnkScreenPoint_80045EFC(lbl_805F0188.x / 2, lbl_805F0188.y)),
                   UnkVec2f_8000A9E8(0.5f, 1.0f)),
    UnkScreenViewport_80273298(1, 1,
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(lbl_805F0180.x / 2, 0), UnkScreenPoint_80045EFC(lbl_805F0180.x / 2, lbl_805F0180.y)),
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(lbl_805F0188.x / 2, 0),
                              UnkScreenPoint_80045EFC(lbl_805F0188.x / 2, lbl_805F0188.y)),
                   UnkVec2f_8000A9E8(0.5f, 1.0f)),
    UnkScreenViewport_80273298(0, 2, UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), UnkScreenPoint_80045EFC(lbl_805F0180.x, lbl_805F0180.y / 2)),
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, 0), UnkScreenPoint_80045EFC(lbl_805F0188.x, lbl_805F0188.y / 2)),
                   UnkVec2f_8000A9E8(1.0f, 0.5f)),
    UnkScreenViewport_80273298(1, 2,
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, lbl_805F0180.y / 2), UnkScreenPoint_80045EFC(lbl_805F0180.x, lbl_805F0180.y / 2)),
                   UnkScreenRect_80045EFC(UnkScreenPoint_80045EFC(0, lbl_805F0188.y / 2),
                              UnkScreenPoint_80045EFC(lbl_805F0188.x, lbl_805F0188.y / 2)),
                   UnkVec2f_8000A9E8(1.0f, 0.5f)),
};

/* The viewport index of each player of each layout (-1: none). */
// lbl_805F7EA8: layout 0
static const s32 lbl_805F7EA8[] = {0, -1};
// lbl_805F7EB0: layout 1
static const s32 lbl_805F7EB0[] = {1, 2};
// lbl_805F7EB8: layout 2
static const s32 lbl_805F7EB8[] = {3, 4};
// lbl_8054CCC0: layouts
static const s32 *lbl_8054CCC0[] = {lbl_805F7EA8, lbl_805F7EB0, lbl_805F7EB8};

using SonicteamUSA::System::Camera::CameraScreen;

extern "C" s32 fn_80272EC0(s32 layout, s32 player) {
    return lbl_8054CCC0[layout][player];
}

extern "C" s32 fn_80272EAC(s32 viewport) {
    return lbl_80584104[viewport].player;
}

extern "C" const UnkScreenRect_80045EFC *fn_80272E94(s32 viewport) {
    return &lbl_80584104[viewport].rect;
}

extern "C" const UnkScreenRect_80045EFC *fn_80272E7C(s32 viewport) {
    return &lbl_80584104[viewport].rect2;
}

/* A two-dimensional vector (EggLastMechCamera.cpp calls this too). */
extern "C" UnkVec2f_8000A9E8 fn_80272E70(float x, float y) {
    return UnkVec2f_8000A9E8(x, y);
}

/* The scale of a viewport (-1: none). The original probably returns the vector by value: the
 * game's compiler builds it in the caller's result in place, which GC/2.7 does not do for a named
 * local, so it is written with the result pointer explicit. */
extern "C" void fn_80272DB0(UnkVec2f_8000A9E8 *scale, s32 viewport) {
    if (viewport != -1) {
        *scale = lbl_80584104[viewport].scale;
        scale->x *= lbl_805F0190.x;
        scale->y *= lbl_805F0190.y;
        if (viewport != 0) {
            *scale = fn_80033934(scale, 1.25f);
        }
    } else {
        *scale = fn_80272E70(1.0f, 1.0f);
    }
}

/* A viewport's rectangle as a RenderWare one. */
inline RwRect GetRwRect(s32 viewport) {
    return *reinterpret_cast<const RwRect *>(fn_80272E94(viewport));
}

CameraScreen::CameraScreen(s32 viewport) : m_viewport(viewport), m_raster(0), m_zRaster(0) {
    if (m_viewport != 0) {
        m_raster = fn_80489E74(0, 0, 0, 2);
        m_zRaster = fn_80489E74(0, 0, 0, 1);
        RwRect rect = GetRwRect(m_viewport);
        fn_80489DC4(m_raster, fn_8000DCC0()->m_parentRaster, &rect);
        fn_80489DC4(m_zRaster, fn_8000DCC0()->m_zRaster, &rect);
    } else {
        m_raster = fn_8000DCC0()->m_raster;
        m_zRaster = fn_8000DCC0()->m_zRaster;
    }
}

CameraScreen::~CameraScreen() {
    if (m_raster != 0) {
        if (m_viewport != 0) {
            fn_80489BDC(m_raster);
            fn_80489BDC(m_zRaster);
        }
        m_raster = 0;
        m_zRaster = 0;
    }
}

void CameraScreen::fn_80272BFC() {
    UnkScreenHolder_8000DCC0 *holder = fn_8000DCC0();
    holder->m_screen->m_raster = m_raster;
    holder->m_screen->m_zRaster = m_zRaster;
}

/* Never used: retail's .bss ends with 0x74 bytes nothing references (0x805841F4); kept so that the
 * sections after it keep their places (wave 51). */
#pragma force_active on
// lbl_805841F4: unused bss
static u8 lbl_805841F4[0x74];
#pragma force_active reset
