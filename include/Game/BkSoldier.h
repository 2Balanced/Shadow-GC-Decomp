#ifndef GAME_BKSOLDIER_H
#define GAME_BKSOLDIER_H

/* BkSoldier (class name from RTTI): the Black Arms soldier, BK_SOLDIER in the stage editor
 * (Game/BkSoldier.cpp). Its body is BkSoldierBase, a SoldierCommonBase, and its AI BkSoldierAI
 * (Game/EnemyAI.h); EnemyTemplate<BkSoldierBase, BkSoldierAI> (Game/Enemy.h) puts them together.
 * Member names are inferred unless they repeat a parameter name of the stage editor. */

#include "Game/Enemy.h"
#include "Game/EnemyAI.h"
#include "Game/SoldierParam.h"
#include <dolphin/types.h>
#include "size_assert.h"

class EnemyShield;
class EnemyWeapon;

/* The Black Arms soldier's parameters (struct name unknown). */
struct UnkBkSoldierParam_8018ECC8 : public UnkSoldierParam_8018ED00 {
    UnkBkSoldierParam_8018ECC8() : RideAirSaucer(0) {}

    /* 0x5C */ s32 RideAirSaucer;
};
SIZE_ASSERT(UnkBkSoldierParam_8018ECC8, 0x60);

/* BkSoldierBase (class name from RTTI; vtable 0x80532190): the soldier's body. */
class BkSoldierBase : public SoldierCommonBase {
  public:
    BkSoldierBase();
    virtual ~BkSoldierBase();
    virtual int vf_0x238(int index);
    virtual int vf_0x23C();
    virtual int vf_0xB8();
    virtual void vfStat_0x38();
    virtual void vfStat_0x70(SonicteamUSA::System::CharaColli::AttackCallbackParam &param);
    virtual void vfStat_0xA0();
    virtual void vf_0xC0();
    virtual void vfDisp_0x64();
    virtual void vfDisp_0x08();
    virtual void vfDisp_0x40(EnemyMotionEventArg &arg);
    virtual bool vfDisp_0x44(int *command);
    virtual int vfPara_0x48();
    virtual int vfPara_0x4C();
    virtual int vfPara_0x50();
    virtual int vfPara_0x54();
    virtual int vfPara_0x58();
    virtual int vfPara_0x5C() const;
    virtual int vfPara_0x60() const;
    virtual int vfPara_0x64();
    virtual void vfMove_0x0C(float dt);
    virtual void vfSet_0x1C(UnkPlacement_800C9CD0 *placement);
    virtual void vfSet_0x20(UnkPlacement_800C9CD0 *placement);
    virtual void vfDisp_0x50();
    virtual void vfDisp_0x10(float dt);

    /* Called by the soldier's AI states (behaviour inferred: they use the weapon). */
    void fn_8018D34C();
    void fn_8018D3B0();
    /* Gets off the Air Saucer it rides (names inferred). */
    void fn_8018D178();
    void fn_8018D2D0();
    bool fn_8018D120();
    /* The shield's group (fn_8018DF90; name inferred). */
    boost::weak_ptr<EnemyShield> fn_8018DF90();

    /* The model's update callback (behaviour inferred). */
    static void fn_8018F630(void *arg);

    /* 0x2E8 */ UnkBkSoldierParam_8018ECC8 m_params;
    /* 0x348 */ s32 field_0x348;
    /* 0x34C */ boost::weak_ptr<EnemyShield> m_shield;
    /* 0x354 */ EnemyWeapon *m_weapon;
    /* 0x358 */ u8 field_0x358;
    /* 0x359 */ u8 field_0x359;
    /* 0x35C */ float field_0x35C;
    /* 0x360 */ float field_0x360;
    /* 0x364 */ u8 field_0x364;
    /* 0x365 */ u8 field_0x365;
    /* 0x368 */ boost::weak_ptr<Vehicle::TVehicleBase> m_vehicle;
    /* 0x370 */ Vec3f field_0x370;
};

/* BkSoldier (class name from RTTI; vtable 0x80531364). */
class BkSoldier : public EnemyTemplate<BkSoldierBase, BkSoldierAI> {
  public:
    BkSoldier(Task *parent, UnkPlacement_800C9CD0 *placement);
    virtual ~BkSoldier();

    /* The stage editor's hooks (names inferred). */
    static void fn_8018C71C(UnkPlacement_800C9CD0 *placement);
    static void fn_8018C79C();
    static void fn_8018C774();

    static const char *lbl_805E76F0;
};
SIZE_ASSERT(BkSoldier, 0x438);

#endif
