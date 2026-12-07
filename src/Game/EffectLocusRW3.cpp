/* Effect::RW3::EffectLocusRW3 (class name and bases from RTTI): the RenderWare trail element. For
 * every point of the trail (Effect::System::EffectLocus) it places one vertex pair per section of
 * the description's cross-section, coloured by the element's colours, optionally turned towards
 * the camera, and draws them as immediate-mode triangle strips. File name from the class; member
 * names are inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first).
 *
 * Matching (wave 53, agent G5; probes/Game_EffectLocusRW3_W53G5.py). The last 29 rows of BuildVertices
 * were registers: the transform flag took r22 once j, index and previous are declared ahead of it
 * at the top of the point loop (they are coloured first and the flag reuses previous's register),
 * and index * 36 took retail's r3 once the colour bytes are scaled through an inline function
 * (ScaleByte: its coalesced result copies are the two extra neighbours autowant --colsim asked for).
 * History of the earlier waves:
 * Its frame was 0x30 bytes larger than retail's, which was recorded here as the shared conversion
 * slot of docs/research-notes.md; it was the inverse matrix instead, copied out of the call's
 * return slot into a local (a 48-byte struct copy) where retail passes the returned matrix on in
 * place. Wave 41 (probes/Game_EffectLocusRW3_W41f.py to _W41i.py, 320 rows to 137) fixed that,
 * the stack layout (position declared at the top, direction ahead of axis), the transform test
 * (the false case first, the world bit in a signed local: retail tests it again with cmpwi), the
 * acos overload (acos__3stdFf, as retail calls it) and the section pointer's register (declared
 * after the point, ahead of the outer counter). Copy propagation off changes nothing. Left: the
 * float registers (retail gives the first colour value and the int-to-float constant f31 and f30
 * and the twelve colour scales f29 down to f18), the transform flag (retail computes it in r22
 * and copies it to r31 for the section loop, as if that loop took it as a parameter), and two
 * blocks retail schedules as if their loads came first: the three position components before
 * the vertex stores, and the four section colour bytes before the conversions (inline setters
 * taking the values as arguments lose the m_vertices reloads retail has). The twelve colour
 * conversions at the top take retail's stack slots once the frame is right. Wave 43
 * (probes/Game_EffectLocusRW3_W43.py): lifetimes, copy propagation, dead assignments or strength
 * reduction off for the function leave the 137 rows; loop invariants or common subexpressions off
 * make it worse (331, 185).
 * Wave 45 (agent t2): retail's copy of the transform flag in the section loop's preheader
 * (clrlwi r31,r22,24) is the hoisted conversion of the bool, which GC/2.7 also makes; here the flag
 * and the hoisted copy share r31. u8 keeps 137 rows, s8, int, s32 and u32 give 184. The section loop
 * as an inline function taking the point, the flag, the matrix, the position and the four colours
 * (the shape the preheader suggests) is not expanded: a vertex struct assignment in the body counts
 * as a call of an inline function, and with the copies written member by member the body is still
 * too large (each half alone is expanded, the whole loop is not, with warn_notinlined on and under
 * inline_max_size).
 * Wave 47: .rodata is retail's 200 bytes since <cmath> is no longer included (its inline sqrtf
 * left the two static doubles 0.5 and 3.0 at the start of the section; std::acos is declared here).
 * The float trace of BuildVertices: retail colours color[0] f31, the int-to-float constant f30,
 * the twelve scales f29-f18 and color[1..3] f17-f15; GC/2.7 numbers color[1..3] (the section loop's
 * hoisted loads) above the scales and colours the constant first. The colour as four scalars (six
 * placements and orders) gives 338 rows (probes/Game_EffectLocusRW3_W47.py).
 * Wave 52 (agent G6, probes/Game_EffectLocusRW3_W52G6.py): 142 rows to 29, same 684 instructions.
 * The section loop steps on with `if (section->m_more) section++; else { ...; break; }` (retail's
 * beq/addi/b; this also gave back the missing instruction); the moved position is read into
 * three locals before the vertex stores, and the four colour bytes into u8 locals before the
 * conversions (the loads come first, as in retail); the four byte results are computed g, b, a,
 * r into locals and stored r, g, b, a, which gives retail's eight conversion stack slots; the
 * colour is read into k0..k3 after `section = desc->m_sections` in the outer loop (block locals:
 * numbered below the scales, so color[1..3] take f17-f15 as in retail); s is declared ahead of t;
 * the copy's source index is (i + m_removedCount + j * m_maxPoints). Left: the transform flag and
 * its hoisted u8 copy share r31 (retail: flag r22, copy r31; the flag's declaration place and
 * int/u8/bool types, or a second variable converted before the loop, do not separate them) and
 * the volatile register of index * 36 in the colour block (retail r3). autowant --colsim (class 4):
 * index * 36 is v60, numbered just above the locals; renumbered below them (32.5) or as a fresh
 * temporary (295.5) it leaves only the flag wrong. Its address spelt as a pointer sum or with a
 * u32 index, in the stores or in the previous vertex's copy, changes nothing.
 */
#include "Game/EffectRW3.h"
#include "Game/Quaternion.h"

#pragma pool_data off

using ::Effect::RW3::EffectSystemRW3;
using ::Effect::System::EffectLaunchInfo;
using ::Effect::System::EffectManager;
using ::Effect::System::UnkEffectDesc_801D0AFC;

/* A trail vertex (RwIm3DVertex). */
struct UnkLocusVertex_80439B18 {
    /* 0x00 */ float x;
    /* 0x04 */ float y;
    /* 0x08 */ float z;
    /* 0x0C */ float nx;
    /* 0x10 */ float ny;
    /* 0x14 */ float nz;
    /* 0x18 */ u8 r;
    /* 0x19 */ u8 g;
    /* 0x1A */ u8 b;
    /* 0x1B */ u8 a;
    /* 0x1C */ float u;
    /* 0x20 */ float v;
};

/* One section of the trail's cross-section (layout from its use). */
struct UnkLocusSection_80439B18 {
    /* 0x00 */ u8 m_type; /* 0x15 */
    /* 0x01 */ u8 m_more; /* another section follows */
    /* 0x04 */ Vec3f m_position;
    /* 0x10 */ u8 field_0x10[0x1C - 0x10];
    /* 0x1C */ u8 m_color[4];
};

/* The trail element's description (the fields used here). */
struct UnkLocusDesc_80439B18 {
    /* 0x00 */ u8 field_0x0[0x54];
    /* 0x54 */ const UnkLocusSection_80439B18 *m_sections;
};

/* One point of the trail (Effect::System::EffectLocusExecUnit; the fields used here). */
struct UnkLocusPoint_80439B18 {
    /* 0x00 */ u8 field_0x0[0x4];
    /* 0x04 */ Mtx34f m_matrix;
    /* 0x34 */ u8 field_0x34[0x3C - 0x34];
    /* 0x3C */ UnkLocusPoint_80439B18 *m_next;
};

extern "C" {
/* RenderWare: RwIm3DTransform, RwIm3DRenderPrimitive and RwIm3DEnd. */
void *fn_8049A82C(void *vertices, s32 count, void *matrix, u32 flags);
s32 fn_8049AAF8(s32 primitive);
s32 fn_8049A90C(void);
/* Matrix and vector helpers: a product, an inverse, a point moved by a matrix, a normalisation,
 * a cross and a dot product, a rotation from an axis and an angle, and a rotation applied to a
 * matrix. */
Mtx34f fn_8001E044(const Mtx34f *a, const Mtx34f *b);
Mtx34f fn_8040BEF8(const Mtx34f *matrix);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
void fn_8040CE74(Vec3f *v);
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
UnkQuatf_801B1DD4 fn_8040C874(const Vec3f *axis, float angle);
void fn_8040B8C0(Mtx34f *matrix, const UnkQuatf_801B1DD4 *rotation);
}

/* The float overload of <cmath>'s acos, out of line elsewhere in the game (acos__3stdFf). */
namespace std {
float acos(float x);
} // namespace std

inline void CopyMatrix(Mtx34f &to, const Mtx34f &from) {
    fn_8040C148(&to, &from);
}

inline void AssignVector(Vec3f &to, const Vec3f &from) {
    fn_800091D0(&to, &from);
}

inline void CopyVector(Vec3f &to, const Vec3f &from) {
    fn_800091EC(&to, &from);
}

/* A colour byte scaled by a factor. */
inline u8 ScaleByte(float k, u8 c) {
    return k * c;
}

namespace Effect {
namespace RW3 {

EffectLocusRW3::EffectLocusRW3(const UnkEffectDesc_801D0AFC *desc, EffectLaunchInfo *info,
                               EffectManager *manager)
    : EffectLocus((UnkEffectDesc_801D0AFC *)desc, info, manager) {
    m_vertices = 0;
    m_size -= sizeof(EffectLocus);
    m_size += sizeof(EffectLocusRW3);
    if (!(m_flags & 1)) {
        return;
    }
    m_vertices = static_cast<UnkLocusVertex_80439B18 *>(::Effect::System::fn_8042A5D0()->vf_0x10(
        m_maxPoints * m_sectionCount * 2 * sizeof(UnkLocusVertex_80439B18)));
    if (m_vertices == 0) {
        m_flags &= ~1;
        return;
    }
    m_size += sizeof(UnkLocusVertex_80439B18) * m_maxPoints * m_sectionCount * 2;
}

EffectLocusRW3::~EffectLocusRW3() {
    if (m_vertices != 0) {
        ::Effect::System::fn_8042A5D0()->vf_0x14(m_vertices);
        m_vertices = 0;
    }
}

void EffectLocusRW3::vf_0x0C(float dt) {
    EffectLocus::vf_0x0C(dt);
    if ((m_flags & 1) && !(m_flags & 4) && m_pointCount != 0 && m_last != 0 &&
        !(m_config & 0x4000)) {
        fn_80439B18();
    }
}

void EffectLocusRW3::vf_0x10() {
    if ((m_flags & 1) && !(m_flags & 8) && m_pointCount != 0 && m_last != 0) {
        if (m_config & 0x4000) {
            fn_80439B18();
        }
        s32 cullMode;
        s32 vertexAlpha;
        s32 fog;
        s32 raster;
        RwRenderStateGet(20, &cullMode);
        RwRenderStateGet(12, &vertexAlpha);
        RwRenderStateGet(14, &fog);
        RwRenderStateGet(1, &raster);
        RwRenderStateSet(20, (void *)1);
        RwRenderStateSet(12, (void *)1);
        RwRenderStateSet(1, (void *)0);
        if (m_config & 2) {
            RwRenderStateSet(14, (void *)0);
        } else {
            RwRenderStateSet(14, (void *)1);
        }
        if (m_maxPoints <= m_sectionCount) {
            int i = 0;
            for (UnkLocusPoint_80439B18 *point = reinterpret_cast<UnkLocusPoint_80439B18 *>(m_head);
                 point != 0; point = point->m_next) {
                if (fn_8049A82C(&m_vertices[i * m_sectionCount * 2], m_sectionCount * 2, 0,
                                0x18) != 0) {
                    fn_8049AAF8(4);
                }
                i++;
            }
            fn_8049A90C();
        } else {
            for (int i = 0; i < m_sectionCount - 1; i++) {
                if (fn_8049A82C(&m_vertices[i * m_maxPoints * 2], (m_pointCount + 1) * 2, 0,
                                0x18) != 0) {
                    fn_8049AAF8(4);
                }
            }
        }
        RwRenderStateSet(14, (void *)fog);
        RwRenderStateSet(12, (void *)vertexAlpha);
        RwRenderStateSet(20, (void *)cullMode);
        RwRenderStateSet(1, (void *)raster);
    }
}

// fn_80439B18: build vertices
void EffectLocusRW3::fn_80439B18() {
    const UnkLocusDesc_80439B18 *desc = reinterpret_cast<const UnkLocusDesc_80439B18 *>(m_desc);
    Mtx34f matrix;
    Vec3f cameraPos;
    Vec3f position;
    if (m_config & 0x4000) {
        RwCamera *camera = static_cast<RwCamera *>(
            dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0())->fn_80028730());
        RwFrame *frame = reinterpret_cast<RpClump *>(camera)->frame;
        cameraPos.x = frame->modelling.pos.x;
        cameraPos.y = frame->modelling.pos.y;
        cameraPos.z = frame->modelling.pos.z;
    }
    float scaleR = (s32)((m_color[0] >> 22) & 0xFF) / 255.0f;
    float scaleG = (s32)((m_color[1] >> 22) & 0xFF) / 255.0f;
    float scaleB = (s32)((m_color[2] >> 22) & 0xFF) / 255.0f;
    float scaleA = (s32)((m_color[3] >> 22) & 0xFF) / 255.0f;
    float topR = (s32)((m_topColor[0] >> 22) & 0xFF) / 255.0f;
    float topG = (s32)((m_topColor[1] >> 22) & 0xFF) / 255.0f;
    float topB = (s32)((m_topColor[2] >> 22) & 0xFF) / 255.0f;
    float topA = (s32)((m_topColor[3] >> 22) & 0xFF) / 255.0f;
    float lastR = (s32)((m_lastColor[0] >> 22) & 0xFF) / 255.0f;
    float lastG = (s32)((m_lastColor[1] >> 22) & 0xFF) / 255.0f;
    float lastB = (s32)((m_lastColor[2] >> 22) & 0xFF) / 255.0f;
    float lastA = (s32)((m_lastColor[3] >> 22) & 0xFF) / 255.0f;
    float color[4] = {lastR, lastG, lastB, lastA};
    UnkLocusPoint_80439B18 *point = reinterpret_cast<UnkLocusPoint_80439B18 *>(m_head);
    const UnkLocusSection_80439B18 *section;
    for (int i = 0; point != 0; i++) {
        if (m_config & 0x100000) {
            float s;
            float t = (float)i / (float)m_pointCount;
            s = 1.0f - t;
            color[0] = s * lastR + t * topR;
            color[1] = s * lastG + t * topG;
            color[2] = s * lastB + t * topB;
            color[3] = s * lastA + t * topA;
        }
        color[0] *= scaleR;
        color[1] *= scaleG;
        color[2] *= scaleB;
        color[3] *= scaleA;
        int j;
        int index;
        int previous;
        bool transform;
        s32 world = m_config & 0x800;
        if (!(world || (m_config & 0x4000) ||
              i + m_removedCount > m_pointCount - 1 - m_addedCount)) {
            transform = false;
        } else {
            transform = true;
            if (world) {
                CopyMatrix(matrix, fn_8001E044(&m_worldMatrix, &point->m_matrix));
            } else {
                fn_8040C148(&matrix, &point->m_matrix);
            }
            if (m_config & 0x4000) {
                Vec3f direction;
                Vec3f axis(1.0f, 0.0f, 0.0f);
                AssignVector(direction,
                             fn_8040B67C(&(const Mtx34f &)fn_8040BEF8(&matrix), &cameraPos));
                direction.z = 0.0f;
                fn_8040CE74(&direction);
                Vec3f normal;
                CopyVector(normal, fn_8040CFB8(&axis, &direction));
                if (fn_8040CF50(&normal) > 0.0001f) {
                    fn_8040CE74(&normal);
                    UnkQuatf_801B1DD4 rotation(
                        fn_8040C874(&normal, std::acos(fn_8040CF90(&axis, &direction))));
                    fn_8040B8C0(&matrix, &rotation);
                }
            }
        }
        section = desc->m_sections;
        float k0 = color[0];
        float k1 = color[1];
        float k2 = color[2];
        float k3 = color[3];
        for (j = 0; section != 0; j++) {
            if (section->m_type != 0x15) {
                break;
            }
            if (m_maxPoints <= m_sectionCount) {
                index = (j + i * m_sectionCount) * 2;
                if (i > 0) {
                    previous = (j + (i - 1) * m_sectionCount) * 2 + 1;
                } else {
                    previous = -1;
                }
            } else {
                index = (i + j * m_maxPoints) * 2;
                if (j > 0) {
                    previous = (i + (j - 1) * m_maxPoints) * 2 + 1;
                } else {
                    previous = -1;
                }
            }
            if (transform) {
                position.x = section->m_position.x;
                position.y = section->m_position.y;
                position.z = section->m_position.z;
                AssignVector(position, fn_8040B67C(&matrix, &position));
                float x = position.x;
                float y = position.y;
                float z = position.z;
                m_vertices[index].x = x;
                m_vertices[index].y = y;
                m_vertices[index].z = z;
            } else {
                int source;
                if (m_maxPoints <= m_sectionCount) {
                    source = (j + m_sectionCount * (i + m_removedCount)) * 2;
                } else {
                    source = (i + m_removedCount + j * m_maxPoints) * 2;
                }
                m_vertices[index] = m_vertices[source];
            }
            u8 cr = section->m_color[0];
            u8 cg = section->m_color[1];
            u8 cb = section->m_color[2];
            u8 ca = section->m_color[3];
            u8 wg = ScaleByte(k1, cg);
            u8 wb = ScaleByte(k2, cb);
            u8 wa = ScaleByte(k3, ca);
            u8 wr = ScaleByte(k0, cr);
            m_vertices[index].r = wr;
            m_vertices[index].g = wg;
            m_vertices[index].b = wb;
            m_vertices[index].a = wa;
            if (previous >= 0) {
                m_vertices[previous] = m_vertices[index];
            }
            if (section->m_more) {
                section++;
            } else {
                if (m_config & 0x2000) {
                    if (m_maxPoints <= m_sectionCount) {
                        m_vertices[(j + 1 + i * m_sectionCount) * 2] =
                            m_vertices[i * m_sectionCount * 2];
                        if (i > 0) {
                            m_vertices[(j + 1 + (i - 1) * m_sectionCount) * 2 + 1] =
                                m_vertices[(i - 1) * m_sectionCount * 2 + 1];
                        }
                    } else {
                        m_vertices[(i + j * m_maxPoints) * 2 + 1] = m_vertices[i * 2];
                    }
                }
                break;
            }
        }
        if (point->m_next == 0) {
            if (point != reinterpret_cast<UnkLocusPoint_80439B18 *>(m_last)) {
                color[0] = topR;
                color[1] = topG;
                color[2] = topB;
                color[3] = topA;
                point = reinterpret_cast<UnkLocusPoint_80439B18 *>(m_last);
            } else {
                point = 0;
            }
        } else {
            point = point->m_next;
            color[0] = color[1] = color[2] = color[3] = 1.0f;
        }
    }
}

} // namespace RW3
} // namespace Effect
