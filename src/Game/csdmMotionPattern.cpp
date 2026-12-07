/* csdmMotionPattern.cpp (file name from the allocator's records): UnkCMotionPattern_80365A40, the cast that
 * places a whole scene (Game/csdmScene.cpp gives a scene one): making it, placing its matrix for
 * the screen, and overriding its attributes one by one. An overridden attribute is kept in the
 * cast's override values (allocated on the first override) and wins over the cast's own value and
 * over the node's data. Class names other than RCPtr, and all member names, are inferred.
 *
 * Code generation follows Game/csdmScene.cpp: deferred inlining, so the functions are defined in
 * the reverse of their address order. */
#define CSD_OBJECT_LAYER
#define CSD_RCPTR_DEALLOC_CTOR
#include "Game/CsdScene.h"

#pragma pool_data off
#pragma auto_inline off

namespace Chao {
namespace CSD {

u64 fn_8035BA0C(f32 x, f32 y);
void fn_8035C294(void *cast);
void fn_80360A6C(UnkSCast_8035CDCC *cast);
void fn_803609D4(UnkSCast_8035CDCC *cast);
void fn_80360BB4(UnkSCast_8035CDCC *cast);
void fn_803605F8(f32 *pool, s32 size);
void fn_803605E8();
void fn_8035CDCC(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSSceneInfo_8035CDCC *data);
void fn_8035D464(UnkSCast_8035CDCC *cast);
void fn_8035D5A8(UnkSCast_8035CDCC *cast);

/* The tag the pattern's matrices are freed with. */
// lbl_80585B50: free tag
static UnkRCFreeTag_80369BB0 lbl_80585B50;

/* Frees a pattern's cast (its data block's deallocation). */
// fn_8036A1CC: delete cast
static void fn_8036A1CC(unsigned char *cast) {
    fn_80360A6C((UnkSCast_8035CDCC *)cast);
    if (cast != 0) {
        fn_80360528(cast);
    }
}

UnkCMotionPattern_80365A40::UnkCMotionPattern_80365A40(float aspect) : m_aspect(aspect) {
    void *cast = fn_80360564(0x144, "csdmMotionPattern.cpp", 0x36);
    fn_8035C294(cast);
    RCPtr<unsigned char> data((unsigned char *)cast, UnkRCFreeFunc_80368950<unsigned char>(fn_8036A1CC));
    Set((UnkSCast_8035CDCC *)cast, data);
}

void UnkCMotionPattern_80365A40::CopyFrom(const CResourceBase<UnkSCast_8035CDCC> &other) {
    CResourceBase<UnkSCast_8035CDCC>::CopyFrom(other);
    const UnkCMotionPattern_80365A40 &pattern = (const UnkCMotionPattern_80365A40 &)other;
    m_node = pattern.m_node;
    m_aspect = pattern.m_aspect;
}

u64 UnkCMotionPattern_80365A40::fn_80369DCC() const {
    UnkSCast_8035CDCC *cast = m_resource;
    union {
        u32 m_words[2];
        u64 m_value;
    } position;
    if (cast->m_overrides & 0x2) {
        union {
            f32 m_floats[2];
            u64 m_value;
        } value;
        value.m_floats[0] = cast->m_overrideValues[1].m_float;
        value.m_floats[1] = cast->m_overrideValues[2].m_float;
        return value.m_value;
    }
    if (cast->m_updated != 0) {
        position.m_words[0] = *(u32 *)&cast->m_x;
        position.m_words[1] = *(u32 *)&cast->m_y;
    } else {
        UnkCValue_8035C414 x;
        UnkCValue_8035C414 y;
        fn_8036ADC0(&y, m_node, 2);
        fn_8036ADC0(&x, m_node, 1);
        position.m_value = fn_8035BA0C(x.m_float, y.m_float);
    }
    return position.m_value;
}

void UnkCMotionPattern_80365A40::fn_803698CC() {
    UnkSCast_8035CDCC *cast = m_resource;
    cast->m_changed &= ~0x78000;
    float width, height, baseX, baseY, offsetX, offsetY;
    fn_80361ACC(&width, &height);
    fn_80361AB4(&baseX, &baseY);
    fn_80361A78(&offsetX, &offsetY);
    f32 *screen = (f32 *)cast->m_vertices;
    if (screen == 0) {
        m_matrices.Attach((UnkSCast_8035CDCC *)fn_80360564(0x30, "csdmMotionPattern.cpp", 0xf0), lbl_80585B50);
        fn_803605F8((f32 *)&*m_matrices, 2);
        fn_80360BB4(cast);
        fn_803605E8();
        cast->m_vertices = fn_80360564(0x18, "csdmMotionPattern.cpp", 0xf7);
        cast->m_allocated = 1;
    } else if (screen[0] != width || screen[1] != height || screen[2] != baseX || screen[3] != baseY ||
               screen[4] != offsetX || screen[5] != offsetY) {
        cast->m_changed &= ~0x80000;
        cast->m_changed &= ~0x2;
        cast->m_changed &= ~0x4;
    }
    if (!(cast->m_changed & 0x80000)) {
        if (!(cast->m_changed & 0x1)) {
            cast->m_hide = cast->m_attrHide;
            cast->m_changed |= 0x1;
            cast->m_changed |= 0x20000;
            cast->m_changed |= 0x8000;
        }
        if (!(cast->m_changed & 0x80)) {
            cast->m_color = cast->m_attrColor;
            cast->m_changed |= 0x80;
            cast->m_changed |= 0x40000;
            cast->m_changed |= 0x8000;
        }
        if ((cast->m_changed & 0x3e) != 0x3e) {
            fn_8036025C(&cast->m_matrix);
            float x = cast->m_x;
            float y = cast->m_y;
            fn_80361A34(&x, &y);
            float aspect = fn_80361A24();
            y *= aspect / m_aspect;
            fn_80360000(x, y);
            fn_80360144();
            fn_8035FA00(cast->m_rotation);
            fn_8035F8A4(cast->m_scaleX, cast->m_scaleY);
            fn_80360200();
            cast->m_changed |= 0x3e;
            cast->m_changed |= 0x10000;
            cast->m_changed |= 0x8000;
        }
        cast->m_changed |= 0x80000;
        ((f32 *)cast->m_vertices)[0] = width;
        ((f32 *)cast->m_vertices)[1] = height;
        ((f32 *)cast->m_vertices)[2] = baseX;
        ((f32 *)cast->m_vertices)[3] = baseY;
        ((f32 *)cast->m_vertices)[4] = offsetX;
        ((f32 *)cast->m_vertices)[5] = offsetY;
    }
}

// fn_803697E0: override position
void UnkCMotionPattern_80365A40::fn_803697E0(float x, float y) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x2) || cast->m_overrideValues[1].m_float != x || !(cast->m_overrides & 0x4) ||
        cast->m_overrideValues[2].m_float != y) {
        cast->m_overrides |= 0x6;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x153);
        }
        cast->m_overrideValues[1].m_float = x;
        cast->m_overrideValues[2].m_float = y;
        cast->m_changed &= ~0x6;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_80369740: override hide
void UnkCMotionPattern_80365A40::fn_80369740(s32 hide) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x1) || cast->m_overrideValues[0].m_int != hide) {
        cast->m_overrides |= 0x1;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x18f);
        }
        cast->m_overrideValues[0].m_int = hide;
        cast->m_changed &= ~0x1;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_803696F0: clear hide override
void UnkCMotionPattern_80365A40::fn_803696F0() {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x1) {
        cast->m_overrides &= ~0x1;
        cast->m_changed &= ~0x1;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

s32 UnkCMotionPattern_80365A40::fn_80369690() const {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x1) {
        return cast->m_overrideValues[0].m_int;
    }
    if (cast->m_updated != 0) {
        return cast->m_attrHide;
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, 0);
    return value.m_int;
}

float UnkCMotionPattern_80365A40::fn_80369630() const {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x8) {
        return cast->m_overrideValues[3].m_float;
    }
    if (cast->m_updated != 0) {
        return cast->m_rotation;
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, 3);
    return value.m_float;
}

// fn_80369574: override rotation
void UnkCMotionPattern_80365A40::fn_80369574(float rotation) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x8) || cast->m_overrideValues[3].m_float != rotation) {
        cast->m_overrides |= 0x8;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x1ef);
        }
        cast->m_overrideValues[3].m_float = rotation;
        cast->m_changed &= ~0x8;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_803694C0: get scale
u64 UnkCMotionPattern_80365A40::fn_803694C0() const {
    UnkSCast_8035CDCC *cast = m_resource;
    union {
        u32 m_words[2];
        u64 m_value;
    } scale;
    if (cast->m_overrides & 0x10) {
        union {
            f32 m_floats[2];
            u64 m_value;
        } value;
        value.m_floats[0] = cast->m_overrideValues[4].m_float;
        value.m_floats[1] = cast->m_overrideValues[5].m_float;
        return value.m_value;
    }
    if (cast->m_updated != 0) {
        scale.m_words[0] = *(u32 *)&cast->m_scaleX;
        scale.m_words[1] = *(u32 *)&cast->m_scaleY;
    } else {
        UnkCValue_8035C414 x;
        UnkCValue_8035C414 y;
        fn_8036ADC0(&y, m_node, 5);
        fn_8036ADC0(&x, m_node, 4);
        scale.m_value = fn_8035BA0C(x.m_float, y.m_float);
    }
    return scale.m_value;
}

u32 UnkCMotionPattern_80365A40::fn_80369460() const {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x80) {
        return cast->m_overrideValues[7].m_int;
    }
    if (cast->m_updated != 0) {
        return cast->m_attrColor;
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, 7);
    return value.m_int;
}

// fn_803693B8: override color
void UnkCMotionPattern_80365A40::fn_803693B8(const u32 &color) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x80) || (u32)cast->m_overrideValues[7].m_int != color) {
        cast->m_overrides |= 0x80;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x293);
        }
        cast->m_overrideValues[7].m_int = color;
        cast->m_changed &= ~0x80;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_80369368: clear color override
void UnkCMotionPattern_80365A40::fn_80369368() {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x80) {
        cast->m_overrides &= ~0x80;
        cast->m_changed &= ~0x80;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

float UnkCMotionPattern_80365A40::fn_80369308() const {
    UnkSCast_8035CDCC *cast = m_resource;
    if (cast->m_overrides & 0x40) {
        return cast->m_overrideValues[6].m_float;
    }
    if (cast->m_updated != 0) {
        return cast->m_pattern;
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, 6);
    return value.m_float;
}

// fn_80369230: override pattern
void UnkCMotionPattern_80365A40::fn_80369230(float pattern) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x40) || cast->m_overrideValues[6].m_float != pattern) {
        cast->m_overrides |= 0x40;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x2df);
        }
        cast->m_overrideValues[6].m_float = pattern;
        cast->m_pattern = pattern;
        if (m_node->m_scene != 0) {
            fn_8035CDCC(m_resource, m_node->m_resource, m_node->m_scene->m_resource);
        }
        cast->m_changed &= ~0x40;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

u32 UnkCMotionPattern_80365A40::fn_803691B4(s32 corner) const {
    UnkSCast_8035CDCC *cast = m_resource;
    if ((0x100 << corner) & cast->m_overrides) {
        return cast->m_overrideValues[8 + corner].m_int;
    }
    if (cast->m_updated != 0) {
        return cast->m_cornerColors[corner];
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, corner + 8);
    return value.m_int;
}

// fn_803690E8: override corner color
void UnkCMotionPattern_80365A40::fn_803690E8(s32 corner, const u32 &color) {
    UnkSCast_8035CDCC *cast = m_resource;
    u32 bit = 0x100 << corner;
    if (!(cast->m_overrides & bit) || (u32)cast->m_overrideValues[8 + corner].m_int != color) {
        cast->m_overrides |= bit;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x330);
        }
        cast->m_overrideValues[8 + corner].m_int = color;
        cast->m_cornerColors[corner] = color;
        fn_8035D5A8(m_resource);
        fn_8035D464(m_resource);
        cast->m_changed |= bit;
    }
}

// fn_8036908C: clear corner color override
void UnkCMotionPattern_80365A40::fn_8036908C(s32 corner) {
    UnkSCast_8035CDCC *cast = m_resource;
    u32 bit = 0x100 << corner;
    if (cast->m_overrides & bit) {
        cast->m_overrides &= ~bit;
        cast->m_changed &= ~bit;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

s32 UnkCMotionPattern_80365A40::fn_80369010(s32 index) const {
    UnkSCast_8035CDCC *cast = m_resource;
    if ((0x1000 << index) & cast->m_overrides) {
        return cast->m_overrideValues[12 + index].m_int;
    }
    if (cast->m_updated != 0) {
        return cast->m_params[index];
    }
    UnkCValue_8035C414 value;
    fn_8036ADC0(&value, m_node, index + 12);
    return value.m_int;
}

// fn_80368F60: override param
void UnkCMotionPattern_80365A40::fn_80368F60(s32 index, s32 value) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & (0x1000 << index)) || cast->m_overrideValues[12 + index].m_int != value) {
        cast->m_overrides |= 0x1000 << index;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x37e);
        }
        cast->m_overrideValues[12 + index].m_int = value;
        cast->m_params[index] = value;
        cast->m_changed |= 0x1000 << index;
    }
}

// fn_80368EA4: override x
void UnkCMotionPattern_80365A40::fn_80368EA4(float x) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x2) || cast->m_overrideValues[1].m_float != x) {
        cast->m_overrides |= 0x2;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x3a6);
        }
        cast->m_overrideValues[1].m_float = x;
        cast->m_changed &= ~0x2;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_80368DE8: override y
void UnkCMotionPattern_80365A40::fn_80368DE8(float y) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x4) || cast->m_overrideValues[2].m_float != y) {
        cast->m_overrides |= 0x4;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x3c0);
        }
        cast->m_overrideValues[2].m_float = y;
        cast->m_changed &= ~0x4;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_80368D2C: override scale x
void UnkCMotionPattern_80365A40::fn_80368D2C(float x) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x10) || cast->m_overrideValues[4].m_float != x) {
        cast->m_overrides |= 0x10;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x3ff);
        }
        cast->m_overrideValues[4].m_float = x;
        cast->m_changed &= ~0x10;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

// fn_80368C70: override scale y
void UnkCMotionPattern_80365A40::fn_80368C70(float y) {
    UnkSCast_8035CDCC *cast = m_resource;
    if (!(cast->m_overrides & 0x20) || cast->m_overrideValues[5].m_float != y) {
        cast->m_overrides |= 0x20;
        if (cast->m_overrideValues == 0) {
            cast->m_overrideValues = (UnkCValue_8035C414 *)fn_80360564(0x3c, "csdmMotionPattern.cpp", 0x42b);
        }
        cast->m_overrideValues[5].m_float = y;
        cast->m_changed &= ~0x20;
        cast->m_changed &= ~0x200000;
        cast->m_changed &= ~0x80000;
        fn_803609D4(cast);
    }
}

} // namespace CSD
} // namespace Chao
