/* The staff roll's movie window (class name inferred; see Game/AdvStaffRoll.h): plays the event
 * movies the player has seen in a small window beside the text, one after another over the pages
 * (in the staff roll of type 4 the pages choose them), with a frame around the window and a fade
 * at the change of movie. The file name and all names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#include "Game/AdvStaffRoll.h"
#include <dolphin/types.h>
#include "size_assert.h"

/* The movie playing (struct name unknown; see Game/AdvMovie.cpp). */
struct UnkMovieStatus_805EE0B0 {
    /* 0x00 */ u8 field_0x0[0x4];
    /* 0x04 */ u16 m_flags;
};

extern UnkMovieStatus_805EE0B0 *lbl_805EE0B0;

/* The save data (struct name unknown; see Game/AdvStoryLibrary.cpp). */
struct UnkSaveData_800BB74C {
    /* 0x0000 */ u8 field_0x0[0x1754];
    /* 0x1754 */ u8 m_events[4]; /* the events seen (meaning inferred) */
};

extern "C" {
/* Movies: starting one, its time, and drawing it at a position and scale (behaviour inferred; see
 * Game/AdvMovie.cpp). */
bool fn_80036E78(const char *fileName, int arg1, int arg2, int arg3);
float fn_80036464(float arg0);
void fn_80036570(int x, int y, float scaleX, float scaleY);

/* The story an event belongs to, the save data and its event flags (behaviour inferred). */
int fn_8025D280(int event);
UnkSaveData_800BB74C *fn_800BB74C(void);
bool fn_80174424(u8 *flags, int index);
}

using namespace AdvReal::StaffRoll;

/* The events whose movies the staff roll shows once they have been seen, and the movies with their
 * lengths. */
// lbl_80510F80: movie events
static const s32 lbl_80510F80[8] = {0x3E9, 0x1005, 0x1069, 0x1006, 0x13A0, 0x1F43, 0x2009, 0x3E9};

// lbl_8055EDD8: movie files
static const char *lbl_8055EDD8[8] = {
    "E1001.sfd", "E4101.sfd", "E4201.sfd", "E4102.sfd", "E5024.sfd", "E8003.sfd", "E8201.sfd", "OP.sfd",
};

// lbl_80510FF4: movie lengths
static const float lbl_80510FF4[8] = {105.6f, 63.9f, 24.19f, 63.9f, 36.0f, 20.19f, 42.24f, 76.9f};

/* Where the movie goes for each layout. */
// lbl_8055EDF8: movie positions
static fn_801E7410 lbl_8055EDF8[5] = {{32, 128}, {32, 128}, {336, 128}, {336, 128}, {32, 128}};

/* The context is const in Movie's constructor, Draw and BuildList: retail reads it above stores
 * that GC/2.7 only lets a load through a pointer to const pass (docs/research-notes.md, wave 39).
 *
 * The list of a type 4 staff roll, one entry for each run of pages with the same movie (name
 * inferred). An inline function with its locals declared last first: only so does GC/2.7 store
 * the constructor's two null pointers from the register that holds movie, already zero, and give
 * the counter r28 down to the file r24 as retail does (wave 40,
 * probes/Game_AdvStaffRollMovie_R2.py; written in the constructor a separate zero stays in r5, and
 * the locals of an inline function take the saved registers in the reverse of their order). */
inline void BuildFromPages(Movie *self, const Context *context) {
    File *file;
    Page *page;
    MovieEntry *entry;
    u32 movie = 0;
    u32 i;
    file = context->m_file;
    page = file->m_pages;
    entry = new MovieEntry;
    entry->m_movie = 6;
    entry->m_firstPage = 0;
    entry->m_lastPage = 1000;
    entry->m_next = 0;
    self->m_current = entry;
    self->m_entries = entry;
    s32 shown = page->m_movie;
    page++;
    for (i = 1; i < file->m_pageCount; i++, page++) {
        if (page->m_movie != shown) {
            entry->m_lastPage = i - 1;
            entry->m_next = new MovieEntry;
            entry = entry->m_next;
            entry->m_movie = movie;
            entry->m_firstPage = i;
            entry->m_lastPage = 1000;
            entry->m_next = 0;
            shown = page->m_movie;
            if (movie < 7) {
                movie++;
            }
        }
    }
}

Movie::Movie(const Context *context) {
    m_time = -1.0f;
    m_entries = 0;
    m_current = 0;
    m_brightness = 1.0f;
    if (context->m_type != 4) {
        fn_80342E90(context);
    } else {
        BuildFromPages(this, context);
    }
    fn_80036E78(lbl_8055EDD8[m_current->m_movie], 0, 0, 0);
    m_time = fn_80036464(0.0f);
}

Movie::~Movie() {
    UnkMovieStatus_805EE0B0 *status = lbl_805EE0B0;
    MovieEntry *entry = m_entries;
    if (entry != 0) {
        while (entry != 0) {
            MovieEntry *done = entry;
            entry = entry->m_next;
            delete done;
        }
        m_entries = 0;
    }
    if (status != 0) {
        status->m_flags |= 1;
    }
}

void Movie::fn_80343730(Context *context) {
    fn_80343568(context);
}

void Movie::fn_8034369C(const Context *context) {
    s32 layout = context->m_layout;
    fn_801E7410 *position = &lbl_8055EDF8[layout];
    if (lbl_805EE0B0 != 0) {
        fn_80036570(position->x, position->y, 0.425f, 0.425f);
    }
    fn_80343228(position->x, position->y, 0.425f);
    if (m_brightness < 1.0f) {
        fn_8034306C(position->x, position->y, 0.425f);
    }
}

// fn_80343568: update movie
void Movie::fn_80343568(Context *context) {
    MovieEntry *current = m_current;
    if (current != 0) {
        if (context->m_page > current->m_lastPage) {
            if (lbl_805EE0B0 != 0) {
                lbl_805EE0B0->m_flags |= 1;
            } else {
                MovieEntry *next = current->m_next;
                if (next == 0) {
                    next = m_entries;
                }
                if (fn_80036E78(lbl_8055EDD8[next->m_movie], 0, 0, 0)) {
                    m_current = next;
                    m_time = -1.0f;
                }
            }
        }
        if (m_time < 0.0f) {
            m_time = fn_80036464(0.0f);
        }
        float clock = context->m_pageClock;
        float fade = context->m_fadeTime;
        if (context->m_page == m_current->m_firstPage && clock < fade) {
            m_brightness = 1.0f - context->m_alpha;
        }
        if (context->m_page == m_current->m_lastPage && context->m_pageTime - clock - context->m_gapTime < fade) {
            m_brightness = 1.0f - context->m_alpha;
        }
    }
}

/* The edges are declared left, top, right, bottom: retail keeps scale in f26 and the outer
 * bottom edge in f27, which six of the 24 orders of the last four declarations give (wave 40,
 * probes/Game_AdvStaffRollMovie_R3.py). */
// fn_80343228: draw frame
void Movie::fn_80343228(s32 x, s32 y, float scale) {
    /* The frame around the movie, outer and inner edges, at scale 1. */
    float frameX[4] = {-1.0f, 641.0f, 8.0f, 632.0f};
    float frameY[4] = {-1.0f, 481.0f, 8.0f, 472.0f};
    RwIm2DVertex vertices[4];
    vertices[0].z = 0.1f;
    vertices[0].emissiveColor.red = 0;
    vertices[0].emissiveColor.green = 0;
    vertices[0].emissiveColor.blue = 0;
    vertices[0].emissiveColor.alpha = 255;
    vertices[1].z = 0.1f;
    vertices[1].emissiveColor.red = 0;
    vertices[1].emissiveColor.green = 0;
    vertices[1].emissiveColor.blue = 0;
    vertices[1].emissiveColor.alpha = 0;
    vertices[2].z = 0.1f;
    vertices[2].emissiveColor.red = 0;
    vertices[2].emissiveColor.green = 0;
    vertices[2].emissiveColor.blue = 0;
    vertices[2].emissiveColor.alpha = 255;
    vertices[3].z = 0.1f;
    vertices[3].emissiveColor.red = 0;
    vertices[3].emissiveColor.green = 0;
    vertices[3].emissiveColor.blue = 0;
    vertices[3].emissiveColor.alpha = 0;
    lbl_805F15B4->fpRenderStateSet(rwRENDERSTATETEXTURERASTER, (void *)0);
    float outerLeft;
    float innerLeft;
    float outerTop;
    float innerTop;
    float outerRight;
    float innerRight;
    float outerBottom;
    float innerBottom;
    outerLeft = frameX[0] * scale + x;
    outerTop = frameY[0] * scale + y;
    innerLeft = frameX[2] * scale + x;
    innerTop = frameY[2] * scale + y;
    outerBottom = frameY[1] * scale + y;
    innerBottom = frameY[3] * scale + y;
    vertices[0].x = outerLeft;
    vertices[0].y = outerTop;
    vertices[1].x = innerLeft;
    vertices[1].y = innerTop;
    vertices[2].x = outerLeft;
    vertices[2].y = outerBottom;
    vertices[3].x = innerLeft;
    vertices[3].y = innerBottom;
    lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vertices, 4);
    outerRight = frameX[1] * scale + x;
    innerRight = frameX[3] * scale + x;
    vertices[0].x = outerLeft;
    vertices[0].y = outerTop;
    vertices[1].x = innerLeft;
    vertices[1].y = innerTop;
    vertices[2].x = outerRight;
    vertices[2].y = outerTop;
    vertices[3].x = innerRight;
    vertices[3].y = innerTop;
    lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vertices, 4);
    vertices[0].x = outerRight;
    vertices[0].y = outerTop;
    vertices[1].x = innerRight;
    vertices[1].y = innerTop;
    vertices[2].x = outerRight;
    vertices[2].y = outerBottom;
    vertices[3].x = innerRight;
    vertices[3].y = innerBottom;
    lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vertices, 4);
    vertices[0].x = outerRight;
    vertices[0].y = outerBottom;
    vertices[1].x = innerRight;
    vertices[1].y = innerBottom;
    vertices[2].x = outerLeft;
    vertices[2].y = outerBottom;
    vertices[3].x = innerLeft;
    vertices[3].y = innerBottom;
    lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vertices, 4);
}

// fn_8034306C: draw fade
void Movie::fn_8034306C(s32 x, s32 y, float scale) {
    RwIm2DVertex vertices[4];
    float left = (float)x - 4.0f;
    float right = left + (640.0f * scale + 8.0f);
    float top = (float)y - 4.0f;
    float bottom = 4.0f + top;
    vertices[0].x = left;
    vertices[0].y = top;
    vertices[0].z = 0.1f;
    vertices[0].emissiveColor.red = 0;
    vertices[0].emissiveColor.green = 0;
    vertices[0].emissiveColor.blue = 0;
    vertices[0].emissiveColor.alpha = (u32)(255.0f * m_brightness);
    vertices[1].x = right;
    vertices[1].y = top;
    vertices[1].z = 0.1f;
    vertices[1].emissiveColor.red = 0;
    vertices[1].emissiveColor.green = 0;
    vertices[1].emissiveColor.blue = 0;
    vertices[1].emissiveColor.alpha = (u32)(255.0f * m_brightness);
    vertices[2].x = left;
    vertices[2].y = bottom;
    vertices[2].z = 0.1f;
    vertices[2].emissiveColor.red = 0;
    vertices[2].emissiveColor.green = 0;
    vertices[2].emissiveColor.blue = 0;
    vertices[2].emissiveColor.alpha = (u32)(255.0f * m_brightness);
    vertices[3].x = right;
    vertices[3].y = bottom;
    vertices[3].z = 0.1f;
    vertices[3].emissiveColor.red = 0;
    vertices[3].emissiveColor.green = 0;
    vertices[3].emissiveColor.blue = 0;
    vertices[3].emissiveColor.alpha = (u32)(255.0f * m_brightness);
    lbl_805F15B4->fpRenderStateSet(rwRENDERSTATETEXTURERASTER, (void *)0);
    lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vertices, 4);
}

// fn_80342E90: build list
void Movie::fn_80342E90(const Context *context) {
    MovieEntry *entry = m_entries;
    if (entry != 0) {
        while (entry != 0) {
            MovieEntry *done = entry;
            entry = entry->m_next;
            delete done;
        }
        m_entries = 0;
    }
    MovieEntry *last = new MovieEntry;
    last->m_movie = 0;
    last->m_firstPage = 0;
    last->m_lastPage = 1000;
    last->m_next = 0;
    float length = 0.0f;
    length += lbl_80510FF4[0];
    m_current = last;
    m_entries = last;
    for (u32 i = 1; i < 5; i++) {
        int story = fn_8025D280(lbl_80510F80[i]);
        if (story != -1 && fn_80174424(fn_800BB74C()->m_events, story)) {
            MovieEntry *added = new MovieEntry;
            added->m_movie = i;
            added->m_firstPage = 0;
            added->m_lastPage = 0;
            added->m_next = 0;
            length += lbl_80510FF4[i];
            last->m_next = added;
            last = added;
        }
    }
    last->m_next = new MovieEntry;
    MovieEntry *final = last->m_next;
    final->m_movie = 7;
    length += lbl_80510FF4[7];
    File *file = context->m_file;
    final->m_lastPage = file->m_pageCount;
    final->m_next = 0;
    float pageLength = length / file->m_pageCount;
    s32 page = 0;
    entry = m_entries;
    do {
        s32 count = 0.5f + lbl_80510FF4[entry->m_movie] / pageLength;
        page += count > 0 ? count : 1;
        entry->m_lastPage = page;
        entry = entry->m_next;
        entry->m_firstPage = page + 1;
    } while (entry->m_next != 0);
}
