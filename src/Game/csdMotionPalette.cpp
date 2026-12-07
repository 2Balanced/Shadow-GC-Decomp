/* csdMotionPalette.cpp (file name from the allocator's records): sets up the run-time state of a
 * scene (its layers and casts, and the pool of companion matrices the cast tree needs; see
 * Game/csdMatrix.cpp), builds the quads of sprite and text casts, frees the state, and holds the
 * accessors of a cast's packed render flags. All names are inferred.
 *
 * Code generation follows Game/csdAccess.cpp: the unit's first .rodata object is weak
 * (kCsdWeakRodataHead), so GC/2.7 addresses each float constant and string on its own and still
 * reaches the statics through one base register where a function uses three of them; #pragma
 * dont_inline marks the callers the library's compiler did not inline into.
 *
 * Matching since wave 53 (agent G3, probes/Game_csdMotionPalette_W53G3*.py; tools/autowant.py
 * --colsim on each step): InitTextCast's textured branch reads the texture size into pw and sy and
 * scales them in place (`float pw = size->m_x; pw *= dx;`), pw first. The in-place updates make
 * each size load and its product one node (retail's shared f7 and f8), pw ahead of sy gives pw the
 * higher index, and computing pw first creates the dy subtraction after the x loads (colsim:
 * dy renumbered above the uv0.x load), which gives f0/f4/f6. History of the last 8 rows below.
 * - InitTextCast, wave 51 (agent M7; tools/alloctrace.py + colsim through autowant, probes
 *   Game_csdMotionPalette_W51a.py to _W51k.py): the final loop matches with no vertex pointer
 *   local (the pointer and the vertex offset are then the compiler's own values, numbered above
 *   the locals: vt as a declared local took the offset's register) and the quad's first vertex
 *   index as a hand-stepped counter j declared after q and ahead of k (colsim: the strength-
 *   reduced q * 4 wanted an index between q and k; a q4 = q * 4 local is eliminated). The
 *   textured branch's order matches with x0 and x1 written out (pw and scale kept as variables:
 *   all 16 variable/written-out combinations in _W51h) and the size_y * dy product a variable of
 *   its own declared first (sy, scale, pw). Left: 8 rows of float registers in that branch
 *   (retail dy f0, size_y f8, uv0x f4, pw f7; colsim wants the dy subtraction numbered after
 *   the uv0x load, which leaves size_y and pw wrong; pw computed first, the product operands
 *   swapped and the declarations split from their values give 8 to 13 rows).
 * - InitScene matches since wave 44. With the weak object in place of the `#pragma pool_data`
 *   pairs of waves 41 to 43 the constants and the pooled statics come out together (SetMatrixPool
 *   and ResetMatrixPool are simply called). Two source shapes were left: the layer's cast count is
 *   added to the cast index before m_updated is cleared, and the layer table is read as
 *   info->m_layers[i] where it is used. A named local holding info->m_layers takes the register
 *   below the statics' pooled base (r30, the base r31); the load the optimizer hoists out of the
 *   loop by itself takes the one above it (r31, the base r30), as retail
 *   (probes/Game_csdMotionPalette_W44.py and _W44b.py).
 * - InitTextCast, wave 44 (probes/Game_csdMotionPalette_W44c.py to _W44h.py): retail counts the
 *   quads in each branch (its three induction temporaries step inside the branches) and keeps
 *   two temporaries of step 80, so the quad pointer and the width read-back index the vertices
 *   through two counters (n * 4 and a vertex index); the quad pointer is formed in each branch;
 *   the byte is a u32 and the two-byte code masks it ((c << 8) & 0xFF00: retail's rlwimi 16,23 and
 *   a plain copy for one byte); the pattern's width is a variable of its own (fmuls and fadds, no
 *   fmadds); i and the final loop's vertex pointer are declared ahead of the other locals; the
 *   font index is a variable; the buffer size is len * 4 + len * 0xA0. Left: the volatile float
 *   registers of the textured branch (retail x0 f5 and the scale f8; twelve declaration orders
 *   and the branch locals declared once at the top change nothing) and the final loop, where
 *   retail gives the q * 4 temporary r24 and q r23, the vertex offset r21 and the pointer r20
 *   (GC/2.7 the pairs the other way round; an index variable, a vertex counter stepped by hand,
 *   q and k declared at the top do not turn them). tools/shapesearch.py (pragmas, declaration
 *   moves, hoists, climb 4) finds nothing below 41.
 * - InitTextCast, wave 52 (agent G4, probes/Game_csdMotionPalette_W52G4.py): dy, sy, scale and pw
 *   as webs of reused float variables (eight spellings) leave the 8 rows.
 * Earlier notes: waves 41 and 43 (probes/Game_csdMotionPalette_W41.py, _W43.py, _W43p.py) worked
 * under `#pragma pool_data off`, where InitScene could have either the constants or the pooled
 * statics.
 */
#include <string.h>

#include <dolphin/types.h>

#include "Game/CsdLib.h"

/* The weak first object of the unit's .rodata (see Game/csdAccess.cpp): with it GC/2.7 addresses
 * every string and float constant on its own and still pools the statics. */
__declspec(weak) extern const s32 kCsdWeakRodataHead = 0;

namespace Chao {
namespace CSD {

void fn_8035C294(void *cast);
s32 fn_8035BA28(const UnkSNameIndex_8035BA28 *table, s32 count, const char *name);
void fn_80361B7C(float *x, float *y);
void fn_80361AE4(float *w, float *h);

/* The pool the casts' companion matrices come from while a scene is set up. */
// lbl_80585990: matrix pool
static f32 *lbl_80585990;
// lbl_80585994: matrix pool size
static s32 lbl_80585994;
// lbl_80585998: matrix pool used
static s32 lbl_80585998;

// fn_803605E8: reset matrix pool
void fn_803605E8() {
    lbl_80585990 = 0;
}

// fn_803605F8: set matrix pool
void fn_803605F8(f32 *pool, s32 size) {
    lbl_80585990 = pool;
    lbl_80585994 = size;
    lbl_80585998 = 0;
}

/* Marks the casts that need their own companion matrices: those not both scale-locked
 * (0x400 | 0x800) and keeping their parent's scale (2), and the parents of such casts. */
// fn_80360614: mark cast tree
void fn_80360614(UnkSLayer_8035DE60 *layer, s32 index, const UnkSLayerInfo_8035DE60 *info, UnkSCast_8035CDCC *parent) {
    UnkSCast_8035CDCC *cast = &layer->m_casts[index];
    u32 mode = info->m_casts[index]->m_mode;
    if (!(mode & 0x400) || !(mode & 0x800) || !(mode & 2)) {
        cast->m_matrix.m_scale = (f32 *)1;
    }
    if (info->m_tree[index].m_child >= 0) {
        fn_80360614(layer, info->m_tree[index].m_child, info, cast);
    }
    if (parent != 0 && cast->m_matrix.m_scale != 0) {
        parent->m_matrix.m_scale = (f32 *)1;
    }
    if (info->m_tree[index].m_sibling >= 0) {
        fn_80360614(layer, info->m_tree[index].m_sibling, info, parent);
    }
}

// fn_80360804: mark layer
void fn_80360804(UnkSLayer_8035DE60 *layer, const UnkSLayerInfo_8035DE60 *info) {
    if (info->m_root >= 0) {
        fn_80360614(layer, info->m_root, info, 0);
    }
}

/* The number of companion matrices the scene's casts need. */
inline void ClearMatrices(UnkSSceneState_8035E15C *state) {
    for (s32 i = 0; i < state->m_layerCount; i++) {
        for (s32 j = 0; j < state->m_layers[i].m_castCount; j++) {
            state->m_layers[i].m_casts[j].m_matrix.m_base = 0;
            state->m_layers[i].m_casts[j].m_matrix.m_scale = 0;
        }
    }
}

// fn_80360838: count matrices
s32 fn_80360838(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info) {
    s32 count;
    UnkSLayerInfo_8035DE60 *layers;
    ClearMatrices(state);
    layers = info->m_layers;
    count = info->m_layerCount;
    for (s32 i = 0; i < count; i++) {
        fn_80360804(&state->m_layers[i], &layers[i]);
    }
    s32 n = 0;
    for (s32 i = 0; i < state->m_layerCount; i++) {
        for (s32 j = 0; j < state->m_layers[i].m_castCount; j++) {
            if (state->m_layers[i].m_casts[j].m_matrix.m_scale != 0) {
                n += 2;
            }
        }
    }
    ClearMatrices(state);
    return n;
}

/* Clears the done flag of a cast and its parents, and the updated flags of the topmost one's
 * layer and scene. */
// fn_803609D4: clear cast done
void fn_803609D4(UnkSCast_8035CDCC *cast) {
    cast->m_changed &= ~0x100000;
    if (cast->m_parent != 0) {
        fn_803609D4(cast->m_parent);
    } else {
        UnkSLayer_8035DE60 *layer = cast->m_layer;
        layer->m_updated = 0;
        layer->m_scene->m_updated = 0;
        layer->m_scene->m_refresh = 1;
    }
}

// fn_80360A6C: destroy cast
void fn_80360A6C(UnkSCast_8035CDCC *cast) {
    cast->m_matrix.m_base = 0;
    cast->m_matrix.m_scale = 0;
    if (cast->m_overrideValues != 0) {
        fn_80360528(cast->m_overrideValues);
        cast->m_overrideValues = 0;
    }
    if (cast->m_allocated != 0 && cast->m_vertices != 0) {
        fn_80360528(cast->m_vertices);
        cast->m_vertices = 0;
    }
}

// fn_80360ADC: destroy scene
void fn_80360ADC(UnkSSceneState_8035E15C *state) {
    for (s32 i = 0; i < state->m_layerCount; i++) {
        for (s32 j = 0; j < state->m_layers[i].m_castCount; j++) {
            UnkSCast_8035CDCC *cast = &state->m_layers[i].m_casts[j];
            fn_80360A6C(cast);
        }
    }
    if (state->m_matrices != 0) {
        fn_80360528(state->m_matrices);
        state->m_matrices = 0;
    }
}


inline f32 *AllocMatrix() {
    f32 *p = lbl_80585990;
    lbl_80585990 += 6;
    lbl_80585998++;
    return p;
}

// fn_80360BB4: alloc matrices
void fn_80360BB4(UnkSCast_8035CDCC *cast) {
    if (cast->m_matrix.m_base != 0 && cast->m_matrix.m_scale != 0) {
        return;
    }
    cast->m_matrix.m_scale = AllocMatrix();
    cast->m_matrix.m_base = AllocMatrix();
}

#pragma dont_inline on
// fn_80360C18: init cast tree
void fn_80360C18(UnkSLayer_8035DE60 *layer, s32 index, const UnkSLayerInfo_8035DE60 *info, UnkSCast_8035CDCC *parent, const UnkSSceneInfo_8035CDCC *scene,
                  void *texList) {
    UnkSCast_8035CDCC *cast = &layer->m_casts[index];
    UnkSCastInfo_8035CDCC *castInfo = info->m_casts[index];
    fn_80361380(cast, castInfo, scene, texList);
    u32 mode = castInfo->m_mode;
    if (!(mode & 0x400) || !(mode & 0x800) || !(mode & 2)) {
        fn_80360BB4(cast);
    }
    if (info->m_tree[index].m_child >= 0) {
        fn_80360C18(layer, info->m_tree[index].m_child, info, cast, scene, texList);
    }
    if (parent != 0 && cast->m_matrix.m_scale != 0) {
        fn_80360BB4(parent);
    }
    if (info->m_tree[index].m_sibling >= 0) {
        fn_80360C18(layer, info->m_tree[index].m_sibling, info, parent, scene, texList);
    }
}

#pragma dont_inline reset

/* A character of a font: its code and its pattern. */
struct SFontChar {
    s32 m_code;
    s32 m_pattern;
};

/* A font: its characters, sorted by code. */
struct SFont {
    s32 m_count;
    SFontChar *m_chars;
};

/* The fonts of a project. */
struct UnkSFontList_80364620 {
    s32 m_count;
    SFont *m_fonts;
    UnkSNameIndex_8035BA28 *m_names;
};

int fn_803616B4(const s32 *a, const s32 *b);

/* Whether c is the first byte of a two-byte Shift-JIS character. */
inline int IsLeadByte(u8 c) {
    u8 x = c ^ 0x20;
    if (x >= 0xA1 && x <= 0xD5) {
        return 1;
    }
    return 0;
}

/* Builds the quads of a text cast from its string and font. */
// fn_80360D18: init text cast
void fn_80360D18(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSSceneInfo_8035CDCC *scene, void *fontList) {
    UnkSFontList_80364620 *fonts = (UnkSFontList_80364620 *)fontList;
    if (fonts == 0) {
        return;
    }
    if (fonts->m_fonts == 0) {
        return;
    }
    if (cast->m_textures != 0) {
        if (cast->m_allocated != 0) {
            if (cast->m_vertices != 0) {
                fn_80360528(cast->m_vertices);
                cast->m_vertices = 0;
            }
        } else {
            cast->m_vertices = 0;
            cast->m_transformed = 0;
            cast->m_textures = 0;
        }
    }
    const char *text = info->m_text;
    const char *font = info->m_font;
    if (cast->m_text != 0) {
        text = cast->m_text;
    }
    if (cast->m_font != 0) {
        font = cast->m_font;
    }
    s32 fontIndex = fn_8035BA28(fonts->m_names, fonts->m_count, font);
    SFont *f = &fonts->m_fonts[fontIndex];
    s32 len = strlen(text);
    if (len <= 0) {
        return;
    }
    float spacing = 0.0f;
    if (info->m_version >= 1) {
        if (cast->m_textWidth <= -1000000.0f) {
            spacing = info->m_textWidth;
        } else {
            spacing = cast->m_textWidth;
        }
    }
    s32 i;
    const u8 *p = (const u8 *)text;
    float x = 0.0f;
    float height = info->m_corners[1].m_y - info->m_corners[0].m_y;
    float w = 16.0f;
    float h = 16.0f;
    fn_80361AE4(&w, &h);
    u8 *buffer = (u8 *)fn_80360564(len * 4 + len * 0xA0, "csdMotionPalette.cpp", 0x1BA);
    cast->m_vertices = buffer;
    cast->m_transformed = buffer + len * 0x50;
    cast->m_textures = (s32 *)(buffer + len * 0xA0);
    cast->m_allocated = 1;
    SVertexT *v = (SVertexT *)cast->m_vertices;
    s32 n = 0;
    s32 nv = 0;
    for (i = 0; i < len; i++) {
        u32 c = *p;
        u32 code;
        if (IsLeadByte(c)) {
            code = ((c << 8) & 0xFF00) | *++p;
            i++;
        } else {
            code = c;
        }

        SFontChar key;
        key.m_code = code;
        key.m_pattern = -1;
        p++;
        SFontChar *found = (SFontChar *)fn_803A7B40(&key, f->m_chars, f->m_count, sizeof(SFontChar),
                                                    (int (*)(const void *, const void *))fn_803616B4);
        s32 pattern = found != 0 ? found->m_pattern : -1;
        if (pattern < 0) {
            SVertexT *q = &v[nv];
            cast->m_textures[n] = -1;
            float x0 = info->m_corners[0].m_x + x;
            float scale = h / height;
            q[0].m_pos.m_x = x0;
            q[0].m_pos.m_y = info->m_corners[0].m_y * scale;
            q[0].m_color = cast->m_cornerColors[0];
            q[0].m_uv.m_x = 0.0f;
            q[0].m_uv.m_y = 0.0f;
            q[1].m_pos.m_x = x0;
            q[1].m_pos.m_y = info->m_corners[1].m_y * scale;
            q[1].m_color = cast->m_cornerColors[1];
            q[1].m_uv.m_x = 0.0f;
            q[1].m_uv.m_y = 0.0f;
            q[2].m_pos.m_x = w + x0;
            q[2].m_pos.m_y = info->m_corners[2].m_y * scale;
            q[2].m_color = cast->m_cornerColors[2];
            q[2].m_uv.m_x = 0.0f;
            q[2].m_uv.m_y = 0.0f;
            q[3].m_pos.m_x = w + x0;
            q[3].m_pos.m_y = info->m_corners[3].m_y * scale;
            q[3].m_color = cast->m_cornerColors[3];
            q[3].m_uv.m_x = 0.0f;
            q[3].m_uv.m_y = 0.0f;
            x += w + spacing;
            n++;
            nv += 4;
        } else {
            SVertexT *q = &v[nv];
            SVertexT *first = &v[n * 4];
            SPattern *pat = &scene->m_patterns[pattern];
            cast->m_textures[n] = pat->m_texture;
            UnkSVec2_8035E9B4 *size = &scene->m_textureSizes[pat->m_texture];
            float pw = size->m_x;
            pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;
            float sy = size->m_y;
            sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;
            float scale = sy / height;
            q[0].m_pos.m_x = (info->m_corners[0].m_x + x);
            q[0].m_pos.m_y = info->m_corners[0].m_y * scale;
            q[0].m_color = cast->m_cornerColors[0];
            q[0].m_uv.m_x = pat->m_uv[0].m_x;
            q[0].m_uv.m_y = pat->m_uv[0].m_y;
            q[1].m_pos.m_x = (info->m_corners[0].m_x + x);
            q[1].m_pos.m_y = info->m_corners[1].m_y * scale;
            q[1].m_color = cast->m_cornerColors[1];
            q[1].m_uv.m_x = pat->m_uv[0].m_x;
            q[1].m_uv.m_y = pat->m_uv[1].m_y;
            q[2].m_pos.m_x = pw + (info->m_corners[0].m_x + x);
            q[2].m_pos.m_y = info->m_corners[2].m_y * scale;
            q[2].m_color = cast->m_cornerColors[2];
            q[2].m_uv.m_x = pat->m_uv[1].m_x;
            q[2].m_uv.m_y = pat->m_uv[0].m_y;
            q[3].m_pos.m_x = pw + (info->m_corners[0].m_x + x);
            q[3].m_pos.m_y = info->m_corners[3].m_y * scale;
            q[3].m_color = cast->m_cornerColors[3];
            q[3].m_uv.m_x = pat->m_uv[1].m_x;
            q[3].m_uv.m_y = pat->m_uv[1].m_y;
            x += spacing + (first[2].m_pos.m_x - first[0].m_pos.m_x);
            n++;
            nv += 4;
        }
    }
    cast->m_quadCount = n;
    float width = v[(n - 1) * 4 + 2].m_pos.m_x - v[0].m_pos.m_x;
    float offset = info->m_corners[0].m_x * (width / (info->m_corners[2].m_x - info->m_corners[0].m_x)) - v[0].m_pos.m_x;
    s32 q;
    s32 j = 0;
    for (q = 0; q < n; q++) {
        for (s32 k = 0; k < 4; k++) {
            v[j + k].m_pos.m_x += offset;
            fn_80361B7C(&v[j + k].m_pos.m_x, &v[j + k].m_pos.m_y);
            ((SVertexT *)cast->m_transformed)[j + k].m_uv.m_x = v[j + k].m_uv.m_x;
            ((SVertexT *)cast->m_transformed)[j + k].m_uv.m_y = v[j + k].m_uv.m_y;
            ((SVertexT *)cast->m_transformed)[j + k].m_color = -1;
        }
        j += 4;
    }
    cast->field_0x6C = width;
    cast->m_updated = 0;
    cast->m_changed &= ~0x200000;
    cast->m_changed &= ~0x80;
    cast->m_changed &= ~0x80000;
    cast->m_changed &= ~0xF00;
    cast->m_attrColor = -1;
}

// fn_8036127C: init sprite cast
void fn_8036127C(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info) {
    if (cast->m_textures != 0) {
        if (cast->m_allocated != 0) {
            fn_80360528(cast->m_vertices);
        } else {
            cast->m_vertices = 0;
            cast->m_transformed = 0;
            cast->m_textures = 0;
        }
    }
    cast->m_vertices = cast->m_vertexBuffer;
    cast->m_transformed = cast->m_transformedBuffer;
    cast->m_textures = &cast->m_textureBuffer;
    cast->m_allocated = 0;
    cast->m_quadCount = 1;
    SVertexT *v = (SVertexT *)cast->m_vertices;
    v[0].m_pos = info->m_corners[0];
    v[1].m_pos = info->m_corners[1];
    v[2].m_pos = info->m_corners[2];
    v[3].m_pos = info->m_corners[3];
    for (s32 i = 0; i < 4; i++) {
        fn_80361B7C(&v[i].m_pos.m_x, &v[i].m_pos.m_y);
    }
    cast->m_pattern = -100000.0f;
    cast->m_changed = 0;
    cast->m_updated = 0;
}

// fn_80361380: init cast from info
void fn_80361380(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSSceneInfo_8035CDCC *scene, void *texList) {
    switch (info->m_type) {
    case 0:
        fn_8036127C(cast, info);
        break;
    case 1:
        fn_8036127C(cast, info);
        break;
    case 2:
        fn_80360D18(cast, info, scene, texList);
        break;
    }
}

// fn_803613D8: init layer tree
void fn_803613D8(UnkSLayer_8035DE60 *layer, const UnkSLayerInfo_8035DE60 *info, const UnkSSceneInfo_8035CDCC *scene, void *texList) {
    if (info->m_root >= 0) {
        fn_80360C18(layer, info->m_root, info, 0, scene, texList);
    }
}

#pragma dont_inline on
// fn_80361418: init layers
void fn_80361418(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, void *texList) {
    s32 count;
    UnkSLayerInfo_8035DE60 *layers;
    layers = info->m_layers;
    count = info->m_layerCount;
    for (s32 i = 0; i < count; i++) {
        fn_803613D8(&state->m_layers[i], &layers[i], info, texList);
    }
    float x;
    float y;
    fn_80361ACC(&x, &y);
    state->m_screenSize[0] = x;
    state->m_screenSize[1] = y;
    fn_80361AB4(&x, &y);
    state->m_screenBase[0] = x;
    state->m_screenBase[1] = y;
    float ox;
    float oy;
    fn_80361A78(&ox, &oy);
    state->m_screenOffset[0] = ox;
    state->m_screenOffset[1] = oy;
}

#pragma dont_inline reset

// fn_803614D8: init scene
void fn_803614D8(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, void *texList) {
    s32 castIndex = 0;
    state->m_layerCount = info->m_layerCount;
    state->m_layers = (UnkSLayer_8035DE60 *)(state + 1);
    for (s32 i = 0; i < state->m_layerCount; i++) {
        state->m_layers[i].m_castCount = info->m_layers[i].m_castCount;
        state->m_layers[i].m_casts =
            (UnkSCast_8035CDCC *)((u8 *)state + state->m_layerCount * sizeof(UnkSLayer_8035DE60) + castIndex * sizeof(UnkSCast_8035CDCC) + sizeof(UnkSSceneState_8035E15C));
        for (s32 j = 0; j < state->m_layers[i].m_castCount; j++) {
            fn_8035C294(&state->m_layers[i].m_casts[j]);
            state->m_layers[i].m_casts[j].m_layer = &state->m_layers[i];
        }
        castIndex += info->m_layers[i].m_castCount;
        state->m_layers[i].m_updated = 0;
        state->m_layers[i].m_scene = state;
    }
    state->m_updated = 0;
    state->m_frame = -1.0f;
    state->m_speed = 1.0f;
    state->m_parent = 0;
    state->m_refresh = 0;
    state->m_motion = 0;
    state->m_matrices = 0;
    s32 n = fn_80360838(state, info);
    if (n > 0) {
        state->m_matrices = fn_80360564(n * 0x18, "csdMotionPalette.cpp", 0xEA);
    }
    fn_803605F8((f32 *)state->m_matrices, n);
    fn_80361418(state, info, texList);
    fn_803605E8();
}

/* The size of the run-time state of a scene. */
// fn_80361674: get scene state size
s32 fn_80361674(const UnkSSceneInfo_8035CDCC *info) {
    s32 count = info->m_layerCount;
    s32 casts = 0;
    for (s32 i = 0; i < count; i++) {
        casts += info->m_layers[i].m_castCount;
    }
    return sizeof(UnkSSceneState_8035E15C) + count * sizeof(UnkSLayer_8035DE60) + casts * sizeof(UnkSCast_8035CDCC);
}



// fn_803616B4: compare int
int fn_803616B4(const s32 *a, const s32 *b) {
    if (*a < *b) {
        return -1;
    }
    return *a > *b;
}

// fn_803616E4: get wrap t
s32 fn_803616E4(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 18) & 3;
}

// fn_803616F0: get wrap s
s32 fn_803616F0(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 16) & 3;
}

// fn_803616FC: is flip y
s32 fn_803616FC(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 11) & 1;
}

// fn_80361708: is flip x
s32 fn_80361708(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 10) & 1;
}

// fn_80361714: get filter
s32 fn_80361714(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 12) & 3;
}

// fn_80361720: get alpha mode
s32 fn_80361720(const UnkSCastInfo_8035CDCC *info) {
    return (info->m_flags >> 8) & 3;
}

// fn_8036172C: get blend mode
s32 fn_8036172C(const UnkSCastInfo_8035CDCC *info) {
    return info->m_flags & 0xFF;
}

} // namespace CSD
} // namespace Chao
