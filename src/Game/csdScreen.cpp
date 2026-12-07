/* csdScreen.cpp (file name inferred; the library's records name no file here): the screen the Chao
 * CSD projects are laid out for and the one they are drawn to, and the conversions between them.
 * All names are inferred. Code generation follows Game/csdLoader.cpp. */
#include <dolphin/types.h>

#include "Game/CsdLib.h"

#pragma pool_data off

namespace Chao {
namespace CSD {

/* A screen's size, its inverse, the offset of its origin and its aspect ratio. */
struct SScreen {
    SScreen() {
        m_size[0] = 0.0f;
        m_size[1] = 0.0f;
        m_invSize[0] = 0.0f;
        m_invSize[1] = 0.0f;
        m_offset[0] = 0.0f;
        m_offset[1] = 0.0f;
    }

    /* 0x00 */ f32 m_size[2];
    /* 0x08 */ f32 m_invSize[2];
    /* 0x10 */ f32 m_offset[2];
    /* 0x18 */ f32 m_aspect;
};

/* The screen the projects are laid out for, and the one drawn to. */
#pragma pool_data on
static SScreen s_layout;
static SScreen s_screen;
#pragma pool_data off

// fn_80361A24: get screen aspect
float fn_80361A24() {
    return s_screen.m_aspect;
}

// fn_80361A34: scale to screen
void fn_80361A34(float *x, float *y) {
    *x *= s_layout.m_size[0];
    *y *= s_layout.m_size[1];
}

// fn_80361A5C: get layout offset
void fn_80361A5C(float *x, float *y) {
    *x = s_layout.m_offset[0];
    *y = s_layout.m_offset[1];
}

#pragma dont_inline on
// fn_80361A78: get screen offset
void fn_80361A78(float *x, float *y) {
    fn_80361A5C(x, y);
    fn_80361A34(x, y);
}
#pragma dont_inline reset

// fn_80361AB4: get screen base
void fn_80361AB4(float *x, float *y) {
    *x = s_screen.m_size[0];
    *y = s_screen.m_size[1];
}

// fn_80361ACC: get screen size
void fn_80361ACC(float *x, float *y) {
    *x = s_layout.m_size[0];
    *y = s_layout.m_size[1];
}

// fn_80361AE4: get char size
void fn_80361AE4(float *x, float *y) {
    *x *= s_screen.m_invSize[0];
    *y *= s_screen.m_invSize[1];
    *x -= s_screen.m_offset[0];
    *y -= s_screen.m_offset[1];
}

// fn_80361B30: to layout
void fn_80361B30(float *x, float *y) {
    *x *= s_layout.m_invSize[0];
    *y *= s_layout.m_invSize[1];
    *x -= s_layout.m_offset[0];
    *y -= s_layout.m_offset[1];
}

// fn_80361B7C: scale corner
void fn_80361B7C(float *x, float *y) {
    *x = s_screen.m_size[0] * (*x + s_screen.m_offset[0]);
    *y = s_screen.m_size[1] * (*y + s_screen.m_offset[1]);
}

// fn_80361BB8: from layout
void fn_80361BB8(float *x, float *y) {
    *x = s_layout.m_size[0] * (*x + s_layout.m_offset[0]);
    *y = s_layout.m_size[1] * (*y + s_layout.m_offset[1]);
}

// fn_80361BF4: set screen
void fn_80361BF4(float w, float h) {
    s_screen.m_size[0] = w;
    s_screen.m_size[1] = h;
    s_screen.m_invSize[0] = 1.0f / w;
    s_screen.m_invSize[1] = 1.0f / h;
    s_screen.m_aspect = s_screen.m_size[0] / s_screen.m_size[1];
}

void SetLayout(float w, float h) {
    s_layout.m_size[0] = w;
    s_layout.m_size[1] = h;
    s_layout.m_invSize[0] = 1.0f / w;
    s_layout.m_invSize[1] = 1.0f / h;
    s_layout.m_aspect = s_layout.m_size[0] / s_layout.m_size[1];
}

#pragma dont_inline on
// fn_80361C6C: set screen size
void fn_80361C6C(float w, float h) {
    SetLayout(w, h);
    fn_80361BF4(w, h);
}
#pragma dont_inline reset

} // namespace CSD
} // namespace Chao
