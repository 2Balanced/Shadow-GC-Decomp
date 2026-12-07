#ifndef GAME_RANGECYLINDER_H
#define GAME_RANGECYLINDER_H

#include "Game/DebugDisp.h"
#include "Game/Fn8040CopyVector3.h"
#include "Game/GeometryLine.h"
#include "Game/MathTypes.h"
#include "Game/RangeBase.h"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>

struct UnkColliShapeDesc_80037668;

namespace SonicteamUSA {
namespace System {
namespace Range {

/* RangeCylinder (class name from RTTI; Game/RangeCylinder.cpp): a cylinder, its shape kind 3. m_cylinder
 * is its description: centre offset, half height (along the cylinder's own Z axis), radius, rotation
 * and the order of the rotation's Euler angles. m_matrix places it in the world and m_inverse is its
 * inverse; m_line is its axis segment in the world and m_axis that segment's direction. Member names
 * and meanings are inferred. */
class RangeCylinder : public RangeBase {
  public:
    RangeCylinder(const UnkColliShapeDesc_80037668 *desc, const Vec3f *position, const Vec3f *rotation, s32 order,
                  boost::weak_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> owner);

    virtual Vec3f vf_0x08();
    virtual RANGE_EXTENT vf_0x0C();
    virtual const Vec3f *vf_0x10();
    virtual s32 vf_0x14();
    virtual void vf_0x18(float *x, float *y, float *z);
    virtual void vf_0x1C(const Vec3f *offset);
    virtual void vf_0x20(const Vec3f *rotation);
    virtual void vf_0x24(const Vec3f *scale);
    virtual void vf_0x28(float x, float y, float z);
    virtual ~RangeCylinder();
    virtual bool vf_0x30(const UnkDebugLine_80020A20 *line, UnkColliContact_8001FF00 *result);
    virtual bool vf_0x34(const UnkDebugLine_80020A20 *segment, UnkColliContact_8001FF00 *result);
    virtual bool vf_0x38(const UnkSphere_8004E6CC *sphere, UnkColliContact_8001FF00 *result);
    virtual bool vf_0x3C(const UnkSphere_8004E6CC *sphere, const Vec3f *move, UnkColliContact_8001FF00 *result);
    virtual void vf_0x40();
    virtual bool vf_0x48(RangeBase *other);
    virtual bool vf_0x4C(RangeBase *other, UnkColliContact_8001FF00 *mine, UnkColliContact_8001FF00 *theirs);
    virtual void vf_0x50(const Vec3f *position, const Vec3f *rotation, s32 arg);
    virtual void vf_0x54(Mtx34f *matrix);
    virtual void vf_0x58();

#ifdef RANGE_UNIT
    /* The cylinder's matrix and half height (inline; kept out of line, they read through another
     * inline call). */
    Mtx34f *fn_800314FC() {
        return MatrixOf(m_matrix);
    }
    static Mtx34f *MatrixOf(Mtx34f &matrix) {
        return &matrix;
    }
    float fn_80032914() {
        return HalfHeightOf(m_cylinder);
    }
    static float HalfHeightOf(const UnkCylinder_80034854 &cylinder) {
        return cylinder.m_halfHeight;
    }
    float HalfHeight() const {
        return m_cylinder.m_halfHeight;
    }
    /* Recomputes m_line and m_axis from the matrix. */
    void fn_8003286C();
    /* A line or segment against the cylinder (the ends are its flat caps), and against its round
     * side in its own space. */
    bool fn_800342C4(const UnkDebugLine_80020A20 *line, UnkColliContact_8001FF00 *result);
    bool fn_80033960(const UnkDebugLine_80020A20 *line, UnkColliContact_8001FF00 *result);
    /* A moving sphere (start and end of its path and the path's direction, in the cylinder's space)
     * against the cylinder's top cap, bottom cap, the rim at height, and the whole cylinder once the
     * sphere is known to pass within reach. */
    bool fn_800333D8(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,
                const Vec3f *direction, UnkColliContact_8001FF00 *result);
    bool fn_80033258(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,
                   const Vec3f *direction, UnkColliContact_8001FF00 *result);
    bool fn_80033548(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,
                UnkColliContact_8001FF00 *result, float height);
    bool fn_80032B54(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *end,
                 const Vec3f *direction, UnkColliContact_8001FF00 *result);
#endif

    /* 0x2C */ UnkCylinder_80034854 m_cylinder;
    /* 0x50 */ Mtx34f m_matrix;
    /* 0x80 */ Mtx34f m_inverse;
    /* 0xB0 */ Sonicteam::System::Geometry::Line m_line;
    /* 0xC8 */ Fn8040CopyVector3 m_axis;
};

} // namespace Range
} // namespace System
} // namespace SonicteamUSA

#endif
