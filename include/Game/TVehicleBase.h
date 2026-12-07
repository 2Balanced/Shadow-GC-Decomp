#ifndef GAME_TVEHICLEBASE_H
#define GAME_TVEHICLEBASE_H

#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "boost/weak_ptr.hpp"
#ifdef VEHICLE_BASE_IMPL
#include "boost/scoped_ptr.hpp"
#endif
#include <dolphin/types.h>
#include "size_assert.h"

class CharCommand;
#ifdef VEHICLE_BASE_IMPL
extern "C" void fn_80014E04(u32 *flags);
#endif
/* A node of a collision hit list (see Game/BirdBase.cpp; name inferred). */
struct UnkColliContactNode_800587A0;

namespace Vehicle {

#ifdef VEHICLE_BASE_IMPL
class VehicleBaseImpl;

/* The flag word at 0x70 as Game/TVehicleBase.cpp sees it: its constructor initializes it (see
 * Game/BirdBase.h, BirdFlags). */
struct VehicleFlags {
    VehicleFlags() {
        fn_80014E04(&m_bits);
    }

    u32 m_bits;
};
#endif

/* TVehicleBase (class name from RTTI; vtable at 0x8053B87C; Game/TVehicleBase.cpp): the base of
 * the vehicles (Vehicle::GunLift, Vehicle::TVehicleCar, Vehicle::Walker, ...), a CharInfo.
 * Constructor 0x801B6C4C (character type 0x33), destructor 0x801B6B50. Layout from them; member
 * and virtual function names other than PushCommand are inferred or placeholders. The slots after CharInfo's
 * (0x30 to 0x7C) are the vehicle's own; slots 0x3C and 0x44 are pure (zero in its vtable). */
class TVehicleBase : public CharInfo {
  public:
    /* arg is passed on to the 0x2C-byte object at 0x98 (constructor 0x801B7338; meaning
     * unknown). */
    TVehicleBase(void *arg);
    virtual ~TVehicleBase();
    /* 0x801B6B2C */
    virtual void PushCommand(CharCommand *command);
    /* 0x801B6AB8, 0x801B6A44, 0x801B6A3C, 0x801B6A34, 0x801B69C0 */
    virtual bool vf_0x18();
    virtual bool vf_0x1C();
    virtual bool vf_0x20();
    virtual bool vf_0x24();
    virtual bool vf_0x28();
    /* Places the vehicle (0x801B663C; meaning inferred from GunLift, which calls it with its
     * body's position and rotation). */
    virtual void SetPlacement(const Vec3f *position, const Vec3f *rotation);
    /* Reads the seat's position and rotation; either may be null (0x801B657C; name inferred). */
    virtual void GetSeat(Vec3f *position, Vec3f *rotation);
    /* Builds the vehicle's models and colliders (0x801B634C; name inferred). */
    virtual void Setup();
    /* Takes a command sent to the vehicle (pure; name inferred). */
    virtual void OnCommand(CharCommand *command) = 0;
    /* Takes a collision hit (0x801B6348, empty; BirdBase and AirSaucer read the hit's object and
     * attack it; name unknown). */
    virtual void vf_0x40(UnkColliContactNode_800587A0 *const &hit);
    /* Per-frame work (pure; name inferred). */
    virtual void Tick(float dt) = 0;
    /* A rider gets on and off (0x801B62C4, 0x801B6254; names inferred from GunLift). */
#ifdef VEHICLE_GET_ON_RIDER
    /* Slot 0x48 with the rider its caller passes (Game/PlayerBehaviorDriveVehicle.cpp); the
     * vehicles' own units, and the vtables they emit, name the symbol without it. */
    virtual void OnGetOn(const boost::weak_ptr<CharInfo> &rider);
#else
    virtual void OnGetOn();
#endif
    virtual void OnGetOff();
    /* 0x801B624C, 0x801B6244 (meanings unknown; GunLift returns true from both). */
    virtual bool vf_0x50();
    virtual bool vf_0x54();
    /* 0x801B623C returns true (Game/TVehicleBase.cpp; Vehicle::VehicleTask passes the answer
     * on). */
    virtual bool vf_0x58();
    /* 0x801B6234 returns false (Vehicle::Walker: true). */
    virtual bool vf_0x5C();
    /* 0x801B622C returns false, 0x801B6224 a float (BirdBase: true, and its motion's time). */
    virtual bool vf_0x60();
    virtual float vf_0x64();
    virtual void vf_0x68();
    virtual void vf_0x6C();
    /* 0x801B6214 returns false (Vehicle::Walker: its model's answer). */
    virtual bool vf_0x70();
    virtual void vf_0x74();
    virtual void vf_0x78();
    /* 0x801B6208 (empty; BirdBase passes arg on to its model's motion). */
    virtual void vf_0x7C(void *arg);

    /* The rider (0x801B67C4) and a second character (0x801B66EC; the shooter of the GunLift's
     * bullets) (names inferred). */
    boost::weak_ptr<CharInfo> &fn_801B67C4();
    boost::weak_ptr<CharInfo> &fn_801B66EC();
    /* Set a float of the object at 0x98 (0x801B6504), and hand it a model clump (0x801B641C)
     * (names and meanings inferred). */
    void fn_801B6504(float value);
    void fn_801B641C(void *clump);
    /* The vehicle's weak pointer to itself (name inferred). An inline function: it calls the weak
     * pointer's inline copy constructor, so it stays out of line (weak, 0x800E8CD4). */
    boost::weak_ptr<TVehicleBase> fn_800E8CD4() const {
        return m_self;
    }

    /* 0x64 */ u8 field_0x64[0x70 - 0x64];
#ifdef VEHICLE_BASE_IMPL
    /* 0x70 */ VehicleFlags m_vehicleFlags; /* bit 0: someone rides it (inferred) */
#else
    /* 0x70 */ u32 m_vehicleFlags; /* bit 0: someone rides it (inferred) */
#endif
    /* 0x74 */ u32 field_0x74;
    /* 0x78 */ u32 field_0x78;
    /* 0x7C */ u32 field_0x7C;
    /* 0x80 */ boost::weak_ptr<CharInfo> m_rider;
    /* 0x88 */ boost::weak_ptr<CharInfo> m_shooter;
    /* 0x90 */ boost::weak_ptr<TVehicleBase> m_self;
#ifdef VEHICLE_BASE_IMPL
    /* The state, a pimpl (Game/TVehicleBase.cpp; other units see a pointer). */
    /* 0x98 */ boost::scoped_ptr<VehicleBaseImpl> field_0x98;
#else
    /* 0x98 */ void *field_0x98;
#endif
};
SIZE_ASSERT(TVehicleBase, 0x9C);

} // namespace Vehicle

#endif
