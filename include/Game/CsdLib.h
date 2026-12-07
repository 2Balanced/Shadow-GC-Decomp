#ifndef GAME_CSDLIB_H
#define GAME_CSDLIB_H

/* The internals of the Chao CSD 2D library shared by its units (Game/csdLoader.cpp,
 * Game/csdMotionPalette.cpp, ...): a loaded project's scenes, layers and casts, their run-time
 * state, and the library functions they call. The library has no RTTI, so every name here is
 * inferred, except CTexList (from the RTTI of RCPtr<CTexList>::RCObject<CTexList> in game code). */

#include <dolphin/types.h>

#include "Game/CsdRCPtr.h"

extern "C" {
/* MSL bsearch (the symbol is still a placeholder). */
void *fn_803A7B40(const void *key, const void *base, u32 count, u32 size,
                  int (*compare)(const void *, const void *));
/* Prints a debug message (behaviour inferred). */
void fn_80361DC4(const char *format, ...);
/* The library allocator (Game/csdBase.cpp). */
void fn_80360528(void *p);
void *fn_80360564(u32 size, const char *file, int line);
}

namespace Chao {
namespace CSD {

/* Does nothing (an inline call that keeps its caller out of line). */
inline void __csd_nothing() {}

/* An entry of a sorted name table (see Game/csdAccess.cpp). */
struct UnkSNameIndex_8035BA28 {
    /* 0x0 */ const char *m_name;
    /* 0x4 */ s32 m_index;
};

/* A cast attribute value (see Game/csdAccess.cpp). */
union UnkCValue_8035C414 {
#ifdef CSD_CVALUE_CTOR
    /* (Where CSD_CVALUE_CTOR is defined, Game/csdLoader.cpp, whose interpolators return UnkCValue_8035C414
     * by value: with a constructor it comes back through a result pointer, as there.) */
    UnkCValue_8035C414() {}
#endif
    s32 m_int;
    f32 m_float;
};

/* A key of an animation track. */
struct UnkSKey_8035C7D4 {
    /* 0x00 */ s32 m_frame;
    /* 0x04 */ UnkCValue_8035C414 m_value;
    /* 0x08 */ s32 m_interp;
    /* 0x0C */ f32 m_tangentIn;
    /* 0x10 */ f32 m_tangentOut;
    /* 0x14 */ s32 field_0x14;
};

/* The animation track of one cast attribute. */
struct UnkSTrack_8035CAE0 {
    /* 0x0 */ s32 m_loop;
    /* 0x4 */ s32 m_keyCount;
    /* 0x8 */ UnkSKey_8035C7D4 *m_keys;
};

struct UnkSVec2_8035E9B4 {
    f32 m_x;
    f32 m_y;
};

/* A vertex of an untextured cast. */
struct SVertex {
    /* 0x0 */ UnkSVec2_8035E9B4 m_pos;
    /* 0x8 */ u32 m_color;
};

/* A vertex of a textured cast. */
struct SVertexT {
    /* 0x00 */ UnkSVec2_8035E9B4 m_pos;
    /* 0x08 */ u32 m_color;
    /* 0x0C */ UnkSVec2_8035E9B4 m_uv;
};

/* A texture pattern: the texture and its rectangle. */
struct SPattern {
    /* 0x0 */ s32 m_texture;
    /* 0x4 */ UnkSVec2_8035E9B4 m_uv[2];
};

struct UnkSLayerInfo_8035DE60;

/* A scene of a loaded project (the part read here). */
struct UnkSSceneInfo_8035CDCC {
    /* 0x00 */ s32 m_version;
    /* 0x04 */ f32 m_frameCount;
    /* 0x08 */ f32 m_frameRate;
    /* 0x0C */ f32 m_startFrame;
    /* 0x10 */ f32 m_endFrame;
    /* 0x14 */ u8 field_0x14[0x18 - 0x14];
    /* 0x18 */ UnkSVec2_8035E9B4 *m_textureSizes;
    /* 0x1C */ u8 field_0x1C[4];
    /* 0x20 */ SPattern *m_patterns;
    /* 0x24 */ s32 m_layerCount;
    /* 0x28 */ UnkSLayerInfo_8035DE60 *m_layers;
    /* 0x2C */ u8 field_0x2C[0x34 - 0x2C];
    /* 0x34 */ s32 m_motionCount;
    /* 0x38 */ struct UnkSMotion_8035E15C *m_motions;
    /* 0x3C */ UnkSNameIndex_8035BA28 *m_motionNames;
    /* 0x40 */ f32 m_aspect;
    /* 0x44 */ UnkSVec2_8035E9B4 *m_motionFrames; /* each motion's start and end frame (version 2 and later) */
};

/* A cast of a layer as stored in the project. */
struct UnkSCastInfo_8035CDCC {
    /* 0x00 */ s32 m_version;
    /* 0x04 */ s32 m_type;
    /* 0x08 */ void *field_0x8;
    /* 0x0C */ UnkSVec2_8035E9B4 m_corners[4];
    /* 0x2C */ u32 m_attributes;
    /* 0x30 */ UnkCValue_8035C414 *m_values;
    /* 0x34 */ u32 m_mode;
    /* 0x38 */ u32 m_flags;
    /* 0x3C */ s32 m_patternCount;
    /* 0x40 */ s32 *m_patternTable;
    /* 0x44 */ const char *m_text;
    /* 0x48 */ const char *m_font;
    /* 0x4C */ f32 m_textWidth;
};

/* A 2x3 matrix with two optional companion matrices: the matrix without the translation, and the
 * rotation alone (Game/csdMatrix.cpp). */
struct UnkSMatrix_8035F84C {
    /* 0x00 */ f32 m[6];
    /* 0x18 */ f32 *m_scale;
    /* 0x1C */ f32 *m_base;
};

struct UnkSLayer_8035DE60;

/* A cast at run time (0x144 bytes; see InitCast in Game/csdAccess.cpp). Its attribute values
 * (0x28..0x60) are the UnkCValue_8035C414 list csdAccess.cpp's GetAttribute fills. */
struct UnkSCast_8035CDCC {
    /* 0x00 */ UnkSMatrix_8035F84C m_matrix;
    /* 0x20 */ s32 m_hide;
    /* 0x24 */ u32 m_color;
    /* 0x28 */ s32 m_attrHide;
    /* 0x2C */ f32 m_x;
    /* 0x30 */ f32 m_y;
    /* 0x34 */ f32 m_rotation;
    /* 0x38 */ f32 m_scaleX;
    /* 0x3C */ f32 m_scaleY;
    /* 0x40 */ f32 m_pattern;
    /* 0x44 */ u32 m_attrColor;
    /* 0x48 */ u32 m_cornerColors[4];
    /* 0x58 */ s32 m_params[3];
    /* 0x64 */ const char *m_text;
    /* 0x68 */ const char *m_font;
    /* 0x6C */ f32 field_0x6C;
    /* 0x70 */ f32 m_textWidth;
    /* 0x74 */ u32 m_overrides;
    /* 0x78 */ UnkCValue_8035C414 *m_overrideValues;
    /* 0x7C */ s32 m_changed;
    /* 0x80 */ UnkSCast_8035CDCC *m_parent;
    /* 0x84 */ UnkSLayer_8035DE60 *m_layer;
    /* 0x88 */ s32 m_quadCount;
    /* 0x8C */ void *m_vertices;
    /* 0x90 */ void *m_transformed;
    /* 0x94 */ s32 *m_textures;
    /* 0x98 */ u8 m_vertexBuffer[0x50];
    /* 0xE8 */ u8 m_transformedBuffer[0x50];
    /* 0x138 */ s32 m_textureBuffer;
    /* 0x13C */ s32 m_allocated;
    /* 0x140 */ s32 m_updated;
};

/* The animation of a cast: the attributes it animates and their tracks. */
struct UnkSCastMotion_8035DAA8 {
    /* 0x0 */ u32 m_attributes;
    /* 0x4 */ UnkSTrack_8035CAE0 *m_tracks;
};

/* A node of a layer's cast tree. */
struct SCastLink {
    /* 0x0 */ s32 m_child;
    /* 0x4 */ s32 m_sibling;
};

/* A layer of a scene as stored in the project. */
struct UnkSLayerInfo_8035DE60 {
    /* 0x0 */ s32 m_castCount;
    /* 0x4 */ UnkSCastInfo_8035CDCC **m_casts;
    /* 0x8 */ s32 m_root;
    /* 0xC */ SCastLink *m_tree;
};

/* The animation of a layer. */
struct UnkSLayerMotion_8035DE60 {
    /* 0x0 */ u8 field_0x0[4];
    /* 0x4 */ UnkSCastMotion_8035DAA8 *m_casts;
};

/* The animation of a scene. */
struct UnkSMotion_8035E15C {
    /* 0x0 */ u8 field_0x0[4];
    /* 0x4 */ UnkSLayerMotion_8035DE60 *m_layers;
};

struct UnkSSceneState_8035E15C;

/* A layer of a scene at run time. */
struct UnkSLayer_8035DE60 {
    /* 0x0 */ s32 m_castCount;
    /* 0x4 */ UnkSCast_8035CDCC *m_casts;
    /* 0x8 */ s32 m_updated;
    /* 0xC */ UnkSSceneState_8035E15C *m_scene;
};

/* A scene at run time. */
struct UnkSSceneState_8035E15C {
    /* 0x00 */ s32 m_layerCount;
    /* 0x04 */ UnkSLayer_8035DE60 *m_layers;
    /* 0x08 */ s32 m_updated;
    /* 0x0C */ f32 m_frame;
    /* 0x10 */ f32 m_speed;
    /* 0x14 */ UnkSCast_8035CDCC *m_parent;
    /* 0x18 */ f32 m_screenSize[2];
    /* 0x20 */ f32 m_screenBase[2];
    /* 0x28 */ f32 m_screenOffset[2];
    /* 0x30 */ s32 m_refresh;
    /* 0x34 */ const struct UnkSMotion_8035E15C *m_motion;
    /* 0x38 */ void *m_texList;
    /* 0x3C */ void *m_matrices;
};

/* CMemoryAlloc (class name from the RTTI of game code, which derives TCsdSystem from it): the
 * library's memory allocator, of which the game installs one (Game/csdRW.cpp; the game's own code
 * declares it as UnkCsdAllocator_803605AC in Game/CsdRCPtr.h). A derived class supplies Allocate
 * and Deallocate; the rest are inline here, and the game links one copy of each (0x8003DF84...).
 * Names other than the class name are inferred. (Where CSD_MEMORY_ALLOC_INLINE is defined,
 * Game/CsdRCPtr.h defines it.) */
#ifndef CSD_MEMORY_ALLOC_INLINE
class CMemoryAlloc {
  public:
    CMemoryAlloc() {}
    virtual ~CMemoryAlloc() {}
    virtual void *Allocate(u32 size) = 0;
    virtual void vf_0x10(void *p) = 0;
    virtual void *Alloc(u32 size, const char *file, int line) {
        return Allocate(size);
    }
    virtual void Free(void *p) {
        vf_0x10(p);
    }
    virtual void *fn_80042164(u32 size, const char *file, int line) {
        return Allocate(size);
    }
    virtual void fn_80042190(void *p) {
        vf_0x10(p);
    }
};
#endif

/* The texture list of a project (Game/csdTexList.cpp; virtual functions inferred). It is abstract:
 * every slot of its own virtual table is zero, the destructor's included. A texture list of each
 * type is registered as the prototype that makes the lists of its type. */
class CTexList {
  public:
    /* RCPtr's constructor is inline in the library's header and calls another inline function, so
     * this constructor is not inlined; the empty inline call does the same here. */
    CTexList() {
        __csd_nothing();
    }
    virtual ~CTexList() = 0;
    /* The type the list is registered by, and a new list of that type. */
    virtual u32 GetType() = 0;
    virtual RCPtr<CTexList> Create() = 0;
    /* Reads the textures named by a texture list chunk of size bytes. */
    virtual s32 Load(const void *data, u32 size) = 0;
    virtual void SetTexture(s32 index, const void *state, s32 count) = 0;
    virtual void SetFilter(s32 index, s32 filter, const void *state, s32 count) = 0;
    virtual void SetWrap(s32 s, s32 t, const void *state, s32 count) = 0;

    static void *operator new(u32 size) {
        return fn_803605AC()->Alloc(size, "csdBase.h", 40);
    }
    static void operator delete(void *p) {
        fn_803605AC()->Free(p);
    }

    /* 0x4 */ RCPtr<unsigned char> m_data;
};

/* The platform layer (Game/csdPlatform.cpp; UnkCPlatformRW_80362DB0, its RenderWare implementation, is named
 * by the library's assert messages; virtual functions inferred). */
class UnkCPlatform_80361E80 {
  public:
    /* (The empty inline call stands in for the inline base constructor the library's classes call,
     * which keeps their constructors out of line; see CTexList.) */
    UnkCPlatform_80361E80() : m_beginCount(0) {
        __csd_nothing();
    }
    virtual ~UnkCPlatform_80361E80() {}
    virtual void fn_80362E7C(const char *message) = 0;
    virtual s32 fn_80363BE8() = 0;
    virtual void SetBlend(s32 blend, const void *state, s32 count) = 0;
    virtual void fn_803632A0(s32 alpha, const void *state, s32 count) = 0;
    virtual void fn_803631DC(const void *vertices, s32 count, const void *state, s32 count2) = 0;
    virtual void fn_80362E74(const void *state, s32 count) = 0;
    virtual void fn_80363198(s32 alpha, const void *state, s32 count) = 0;
    virtual void Draw(const void *vertices, s32 count, const void *state, s32 count2) = 0;
    virtual void fn_80362E78(const void *state, s32 count) = 0;
    virtual void Begin() = 0;
    virtual void End() = 0;

    static void operator delete(void *p) {
        fn_803605AC()->Free(p);
    }

    /* 0x4 */ s32 m_beginCount;
};

/* Game/csdAccess.cpp */
int fn_8035C3C4(const void *a, const void *b);
void fn_8035C414(UnkCValue_8035C414 *out, s32 attr, u32 mask, const UnkCValue_8035C414 *present);
u32 fn_8035C574();

/* Game/csdLoader.cpp */
void fn_8035E528(void *p, s32 size);

/* Game/csdMatrix.cpp */
UnkSMatrix_8035F84C *GetMatrix();
void fn_8035F8A4(float x, float y);
void fn_8035FA00(float angle);
void fn_8035FBFC(float x, float y);
void fn_8035FD58(float x, float y);
void fn_8035FEB4(float x, float y);
void fn_80360000(float x, float y);
void fn_80360144();
void fn_80360200();
void fn_8036025C(UnkSMatrix_8035F84C *m);
void fn_803602F8();
void fn_803603F4();

/* Game/csdMotionPalette.cpp */
void fn_80361380(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSSceneInfo_8035CDCC *scene, void *texList);
s32 fn_803616E4(const UnkSCastInfo_8035CDCC *info);
s32 fn_803616F0(const UnkSCastInfo_8035CDCC *info);
s32 fn_803616FC(const UnkSCastInfo_8035CDCC *info);
s32 fn_80361708(const UnkSCastInfo_8035CDCC *info);
s32 fn_80361714(const UnkSCastInfo_8035CDCC *info);
s32 fn_80361720(const UnkSCastInfo_8035CDCC *info);
s32 fn_8036172C(const UnkSCastInfo_8035CDCC *info);

/* The screen parameters (the unit after Game/csdMotionPalette.cpp). */
float fn_80361A24();
void fn_80361A34(float *x, float *y);
void fn_80361A78(float *x, float *y);
void fn_80361AB4(float *x, float *y);
void fn_80361ACC(float *x, float *y);

/* Game/csdLoader.cpp */
void fn_8035F394();
void fn_8035F3B8();

/* Game/csdPlatform.cpp */
extern u32 lbl_805859E0;
extern u32 lbl_805859E4;
extern u32 lbl_805859E8;
extern u32 lbl_805859EC;
extern u32 lbl_805859F0;
extern u32 lbl_805859F4;
extern u32 lbl_805859F8;
extern u32 lbl_805859FC;
extern u32 lbl_80585A00;
extern u32 lbl_80585A04;
extern u32 lbl_80585A08;
extern u32 lbl_80585A0C;
extern u32 lbl_80585A10;
extern u32 lbl_80585A14;
UnkCPlatform_80361E80 *fn_80361F14();
void fn_80361E80(UnkCPlatform_80361E80 *platform);
void fn_80361EC4(UnkCPlatform_80361E80 *platform);

/* The texture lists. */
void fn_80362328();
void fn_80362444();

} // namespace CSD
} // namespace Chao

#endif
