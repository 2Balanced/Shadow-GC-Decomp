/* FallBuildingHolder (class name from RTTI): the FallBuilding gadget, a building (an antenna of 15
 * or 30, or a block; the "0:ANT15 1:ANT30 2:BLDG" parameter) of FALLBUILDING.BIN that falls over
 * when an attack whose collision has flag bit 4 set hits it, or when the switch it was placed with
 * is turned on. The holder keeps the building itself, a FallBuilding (class name from the RTTI of
 * its shared_ptr control block), and the owner record keeps a FallBuildingData (class name from
 * RTTI) so a building that fell stays down when it is recreated. The fall swaps in the broken
 * model, plays the fall motion, spawns debris and particles, plays a sound, shakes the camera and
 * may rumble the pad. Some stages limit the kinds of building (the load hook). File name inferred
 * from the class. Method and member names marked "(name inferred)" are not original. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). */

/* Keeps the dead copy of bad_alloc's vtable in .data, as retail has it (see <new>). */
#define MSL_NEW_INLINE_BAD_ALLOC

#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColliAttack.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetUtil.h"
#include "Game/SetAdapterState.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

/* The orphan RTTI base lists that start this unit's .data (see docs/matching-gadgets.md). */
#include "Game/TNumEdit.h"
/* After TNumEdit.h: the order of the casts sets the order of the RTTI base lists in .data. */
#include "Game/CharaColliBaseCharInfo.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* The motion work of a model (struct name from the RTTI of its shared_ptr control block). */
struct _stMtnPlayWork;

/* A part of a model, from fn_8015F7BC (only the file name is known). */
struct UnkModelPart_8015F7BC {
    /* 0x00 */ u32 field_0x0;
    /* 0x04 */ const char *fileName;
};

/* The frames of a motion, from fn_80415D40 (only the last frame is known). */
struct UnkMotionFrames_80415D40 {
    /* 0x0 */ float field_0x0;
    /* 0x4 */ float end;
    /* 0x8 */ u8 field_0x8[0x10 - 0x8];
};

/* The parameters of a debris spawn (layout from its constructor at 0x8015F0B8 and the users in
 * BreakObj, BreakWall, BreakableOrnament and here; names inferred). */
struct UnkDebrisParam_8015F0B8 {
    /* Sets up the parameters at a character info's place from template index (behaviour
     * inferred). */
    UnkDebrisParam_8015F0B8(const boost::shared_ptr<CharInfo> &info, int index);

    /* 0x00 */ u32 field_0x0;
    /* 0x04 */ Vec3f position;
    /* 0x10 */ u8 field_0x10[0x34 - 0x10];
    /* 0x34 */ float scale;
    /* 0x38 */ u8 field_0x38[0x40 - 0x38];
    /* 0x40 */ float floorHeight; /* (meaning inferred) */
    /* 0x44 */ s32 model;
    /* 0x48 */ u16 field_0x48;
    /* 0x4A */ u8 hasFloor; /* (meaning inferred) */
    /* 0x4B */ u8 field_0x4B;
    /* 0x4C */ s32 count; /* (meaning inferred) */
    /* 0x50 */ u32 field_0x50;
    /* 0x54 */ u8 field_0x54;
    /* 0x55 */ u8 field_0x55[0x5C - 0x55];
};
SIZE_ASSERT(UnkDebrisParam_8015F0B8, 0x5C);

/* The stage record at 0x8057D6A0 (see ActStageController.cpp); the word at 0xAC is the stage. */
extern u8 lbl_8057D6A0[];

class UnkCameraManager_80009548;
class UnkStageData_80079808;
class UnkPlayerInfo_80178B5C;

extern "C" {
/* Loads the model file fileName (behaviour inferred; arg0 unknown). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
/* Returns the file loader, and the table or model that file fileName keeps in it (behaviour
 * inferred). */
void *fn_800122D4(void);
s32 fn_80012700(void *loader, int arg1, const char *fileName);

/* GadgetModelInfo functions not declared in its header (behaviour inferred): attach a character
 * info to node index, the same while playing a motion, detach a node, the attack of a node, the
 * part with an id, the motion work of motion index, stop that motion, and show the model. */
bool fn_80161FC8(GadgetModelInfo *model, int index, const boost::weak_ptr<CharInfo> &info);
bool fn_80161BD8(GadgetModelInfo *model, int index, const boost::weak_ptr<CharInfo> &info,
                 int motion);
void fn_80161A24(GadgetModelInfo *model, int index);
boost::weak_ptr<CharaColliAttack> fn_80161428(GadgetModelInfo *model, int index);
UnkModelPart_8015F7BC *fn_8015F7BC(GadgetModelInfo *model, int id);
boost::weak_ptr<_stMtnPlayWork> fn_801602B4(GadgetModelInfo *model, int index);
void fn_80160480(GadgetModelInfo *model, int index);
void fn_80162790(GadgetModelInfo *model);
void fn_8016271C(GadgetModelInfo *model);
/* Motion work: its frames, set the frame, and a flag test (behaviour inferred). */
void fn_80415D40(_stMtnPlayWork *work, int arg1, UnkMotionFrames_80415D40 *frames);
void fn_80416E20(_stMtnPlayWork *work, int arg1, float frame);
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);

/* Calls callback with param for each part of the model (behaviour inferred). */
void fn_8015FA78(GadgetModelInfo *model,
                 void *(*callback)(void *part, UnkParticleAttach_80169D00 *param),
                 UnkParticleAttach_80169D00 *param);
void *fn_80169D00(void *part, UnkParticleAttach_80169D00 *param);
/* Particle controller helpers (behaviour inferred): create, advance by dt and start. */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_80167448(GadgetParticle::GadgetParticleCtrl *ctrl, int id);

/* Plays sound id at position (behaviour inferred). */
void fn_801D54F4(void *sound, u16 id, const Vec3f *position, int arg3, int arg4);
/* Spawns debris (behaviour inferred). */
void fn_8015D93C(UnkDebrisParam_8015F0B8 *param);
/* Sets callback as the attack callback of an attack collision (see BreakRoad.cpp). */
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);
/* A test on the attack (meaning unknown; see CandleStick.cpp). */
bool fn_8015D4E4(AttackCallbackParam &param);
/* The camera manager, and a camera shake (behaviour inferred; see CityBombBig.cpp). */
UnkCameraManager_80009548 *fn_80009548(void);
void fn_8000D664(UnkCameraManager_80009548 *manager, int arg1, float arg2, float arg3,
                 float arg4);
/* The stage data, a pad rumble and a player's record (behaviour inferred; see
 * BlackBullCtrlUnit.cpp and BossCtrlUnit.cpp). */
UnkStageData_80079808 *fn_80079808(void);
void fn_8016F0CC(void *score, int arg1, int points);
UnkPlayerInfo_80178B5C *fn_80178B5C(UnkStageData_80079808 *data, int player);
void fn_8016F5B8(void *record, int index, int value);
/* Writes the parameter block back to the placement record (behaviour inferred). */
void fn_800C9D68(UnkPlacement_800C9CD0 *owner, void *params, int size);
/* A 32-bit flag word: fn_80014E04 constructs it cleared, fn_80014E10 clears it, fn_80014E1C sets
 * bit, fn_8006127C clears bit and fn_80014E34 tests bit (behaviour from their bodies). */
void fn_80014E04(u32 *flags);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
}

/* A 32-bit flag word (class name unknown). */
struct FallBuildingFlags {
    FallBuildingFlags() {
        fn_80014E04(&m_bits);
    }
    void Clear() {
        fn_80014E10(&m_bits);
    }
    void Set(int bit) {
        fn_80014E1C(&m_bits, bit);
    }
    void Reset(int bit) {
        fn_8006127C(&m_bits, bit);
    }
    bool Test(int bit) {
        return fn_80014E34(&m_bits, bit);
    }

    u32 m_bits;
};

/* One kind of building (struct and member names inferred): model parts, motion and collision
 * nodes are indices into FALLBUILDING.BIN, -1 for none. */
struct FallBuildingDesc {
    /* 0x00 */ s32 model;        /* the standing model */
    /* 0x04 */ s32 brokenModel;  /* the fallen model */
    /* 0x08 */ s32 motion;       /* the fall motion */
    /* 0x0C */ s32 node;         /* the collision nodes */
    /* 0x10 */ s32 node2;
    /* 0x14 */ s32 node3;
    /* 0x18 */ u8 rumble;        /* whether the fall rumbles the pad */
    /* 0x19 */ u8 particles;
    /* 0x1C */ s32 sound;        /* the fall sound */
    /* 0x20 */ s32 landSound;    /* the landing sound */
    /* 0x24 */ float shake[3];   /* the camera shake */
    /* 0x30 */ s32 debris;       /* the debris part */
};
SIZE_ASSERT(FallBuildingDesc, 0x34);

// lbl_804B8438: descs
static const FallBuildingDesc lbl_804B8438[] = {
    {0, 3, 0, 0, 1, 5, 1, 0, 0x7137, -1, {0.3f, 1.24f, 10.0f}, 1000},
    {1, 4, 1, 2, 3, 5, 1, 0, 0x7137, -1, {0.3f, 1.24f, 10.0f}, 1000},
    {2, -1, 2, 4, -1, -1, 0, 1, 0x712F, 0x7130, {5.0f, 1.0f, 10.0f}, -1},
};

/* FallBuildingData (class name from RTTI): what the owner record keeps of the building (member
 * name inferred). */
class FallBuildingData : public SetAdapterState {
  public:
    FallBuildingData() {}

    /* 0x4 */ s32 m_fallen;
};
SIZE_ASSERT(FallBuildingData, 0x8);

class FallBuildingHolder;

/* FallBuilding (class name from RTTI): the building itself. */
class FallBuilding {
  public:
    FallBuilding(FallBuildingHolder *holder, UnkPlacement_800C9CD0 *owner);
    ~FallBuilding();

    /* Method names are inferred. */
    /* The frame update. */
    void fn_800E2C48(float dt);
    /* Copies the owner's position, rotation and switch id. */
    void fn_800E2BE4(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info's translation, turned about the Y axis. */
    void fn_800E2B84();
    /* The attack callback of the collision nodes. */
    void fn_800E2A6C(AttackCallbackParam &param);

    /* 0x00 */ FallBuildingHolder *m_holder;
    /* 0x04 */ const FallBuildingDesc *m_desc;
    /* 0x08 */ FallBuildingData *m_data;
    /* 0x0C */ s32 m_state; /* 0 standing, 1 lying from the start, 2 falling, 3 fallen */
    /* 0x10 */ FallBuildingFlags m_flags; /* 0 fall now, 1 the fall was seen */
    /* 0x14 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x1C */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x24 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x2C */ u8 m_switchId;
};
SIZE_ASSERT(FallBuilding, 0x30);

/* Deletes a building (name inferred; see checked_delete below). */
inline void DeleteFallBuilding(FallBuilding *building) {
    delete building;
}

/* Retail keeps boost::checked_delete<FallBuilding> out of line; this specialization calls an
 * inline helper, which gives retail's code and order (see docs/research-notes.md and
 * EnergyCore.cpp). */
namespace boost {
template <> inline void checked_delete<FallBuilding>(FallBuilding *x) {
    DeleteFallBuilding(x);
}
} // namespace boost

/* The parameter the owner supplies (name from the parameter table). */
struct FallBuildingParams {
    /* 0x0 */ s32 type; /* 0 ANT15, 1 ANT30, 2 BLDG */
};

class FallBuildingHolder : public Gadget {
  public:
    FallBuildingHolder(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~FallBuildingHolder();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void fn_800E28C4(UnkPlacement_800C9CD0 *owner);

    /* Builds the building for the parameter (name inferred). */
    void fn_800E2590(UnkPlacement_800C9CD0 *owner);

    static const char *lbl_805E5190;

    /* 0x30 */ boost::shared_ptr<FallBuilding> m_building;
    /* 0x38 */ FallBuildingParams m_params;
    /* 0x3C */ u32 pad_0x3C; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(FallBuildingHolder, 0x40);

/* The highest building type the stage allows (name inferred; set by the load hook). */
// lbl_805EE874: max type
static s32 lbl_805EE874;

FallBuilding::FallBuilding(FallBuildingHolder *holder, UnkPlacement_800C9CD0 *owner)
    : m_holder(holder), m_desc(&lbl_804B8438[m_holder->m_params.type]) {
    m_flags.Clear();
    m_chara = fn_8015CD90(0x50, 4);
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9E60(owner, &m_switchId);
    if (owner->m_adapterState == 0) {
        m_data = new FallBuildingData;
        m_data->m_fallen = 0;
        fn_800C9930(owner, m_data);
    } else {
        m_data = dynamic_cast<FallBuildingData *>(owner->m_adapterState);
    }
    if (m_data->m_fallen == 0) {
        m_state = 0;
    } else {
        m_state = 1;
    }
    m_model = fn_8015F800(1, "FALLBUILDING.BIN");

    if (m_data->m_fallen == 0) {
        m_model->fn_80162A68(m_desc->model, 0);
        fn_80161FC8(m_model.get(), m_desc->node, m_chara);
        {
            boost::shared_ptr<CharaColliAttack> attack =
                fn_80161428(m_model.get(), m_desc->node).lock();
            if (attack.get() != 0) {
                fn_80096B64(attack.get(), 1, boost::bind(&FallBuilding::fn_800E2A6C, this, _1));
            }
        }
        if (m_desc->node2 != -1) {
            fn_80161FC8(m_model.get(), m_desc->node2, m_chara);
            boost::shared_ptr<CharaColliAttack> attack =
                fn_80161428(m_model.get(), m_desc->node2).lock();
            if (attack.get() != 0) {
                fn_80096B64(attack.get(), 1, boost::bind(&FallBuilding::fn_800E2A6C, this, _1));
            }
        }
        if (m_desc->node3 != -1) {
            fn_80161FC8(m_model.get(), m_desc->node3, m_chara);
            boost::shared_ptr<CharaColliAttack> attack =
                fn_80161428(m_model.get(), m_desc->node3).lock();
            if (attack.get() != 0) {
                fn_80096B64(attack.get(), 1, boost::bind(&FallBuilding::fn_800E2A6C, this, _1));
            }
        }
    } else {
        if (m_desc->brokenModel != -1) {
            m_model->fn_80162A68(m_desc->brokenModel, 0);
        } else {
            m_model->fn_80162A68(m_desc->model, 0);
        }
        m_model->fn_80160C28(m_desc->motion);
        m_model->fn_80160B18(m_desc->motion);
        fn_80162790(m_model.get());
    }
    fn_800E2B84();
}

FallBuilding::~FallBuilding() {}

void FallBuilding::fn_800E2C48(float dt) {
    switch (m_state) {
    case 0:
        if (!m_flags.Test(0) && fn_8016904C(fn_800CB69C(), m_switchId) == 1) {
            m_flags.Set(0);
        }
        if (m_flags.Test(0)) {
            if (m_desc->node3 != -1) {
                boost::shared_ptr<CharaColliAttack> attack =
                    fn_80161428(m_model.get(), m_desc->node3).lock();
                if (attack.get() != 0) {
                    attack->field_0x55 = 0;
                }
            }
            fn_80161A24(m_model.get(), m_desc->node);
            if (m_desc->node2 != -1) {
                fn_80161A24(m_model.get(), m_desc->node2);
            }
            if (m_desc->brokenModel != -1) {
                m_model->fn_80162804();
                m_model->fn_80162A68(m_desc->brokenModel, 0);
            }
            m_model->fn_80160C28(m_desc->motion);
            fn_80161BD8(m_model.get(), m_desc->node, m_chara, m_desc->motion);
            if (m_desc->node2 != -1) {
                fn_80161BD8(m_model.get(), m_desc->node2, m_chara, m_desc->motion);
            }
            m_model->fn_80160B18(m_desc->motion);
            fn_800E2B84();
            if (m_desc->debris != -1) {
                UnkDebrisParam_8015F0B8 param(m_chara, 0);
                UnkModelPart_8015F7BC *part = fn_8015F7BC(m_model.get(), m_desc->debris);
                param.model = fn_80012700(fn_800122D4(), 1, part->fileName);
                param.floorHeight = m_chara->m_position.y;
                param.scale = 1.0f;
                param.hasFloor = 0;
                param.field_0x54 = 1;
                fn_8015D93C(&param);
            }
            if (m_desc->particles) {
                m_particle = fn_80166AF4();

                UnkParticleAttach_80169D00 attach;
                attach.ctrl = m_particle;
                fn_8015FA78(m_model.get(), fn_80169D00, &attach);
                fn_80167448(m_particle.get(), -1);
            }
            if (m_desc->sound != -1) {
                fn_801D54F4(fn_80053164(), m_desc->sound, &m_chara->m_position, 0, 1);
            }
            fn_8000D664(fn_80009548(), 0, m_desc->shake[0], m_desc->shake[1], m_desc->shake[2]);
            m_state = 2;
            m_data->m_fallen = 1;
            m_flags.Reset(0);
        }
        break;
    case 1: {
        boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), m_desc->motion).lock();
        if (work.get() != 0) {
            if (m_flags.Test(1)) {
                UnkMotionFrames_80415D40 frames;
                fn_80415D40(work.get(), 0, &frames);
                fn_80416E20(work.get(), 0, frames.end);
                fn_8016271C(m_model.get());
                fn_80161BD8(m_model.get(), m_desc->node, m_chara, m_desc->motion);
                if (m_desc->node2 != -1) {
                    fn_80161BD8(m_model.get(), m_desc->node2, m_chara, m_desc->motion);
                }
                if (m_desc->node3 != -1) {
                    fn_80161FC8(m_model.get(), m_desc->node3, m_chara);
                }
                m_state = 2;
            } else {
                m_flags.Set(1);
            }
        }
        break;
    }
    case 2: {
        boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), m_desc->motion).lock();
        if (work.get() != 0 && fn_80416F28(work.get(), 0, 3, 1) != 0) {
            fn_80160480(m_model.get(), m_desc->motion);
            if (m_flags.Test(1) && m_desc->landSound != -1) {
                fn_801D54F4(fn_80053164(), m_desc->landSound, &m_chara->m_position, 0, 1);
            }
            m_state = 3;
        }
        break;
    }
    case 3:
        /* Fallen. Listing the case keeps the original's extra branch. */
        break;
    }

    m_model->fn_80162FB0(dt);
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }
}

void FallBuilding::fn_800E2BE4(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9E60(owner, &m_switchId);
    fn_800E2B84();
    m_model->fn_80162EF4();
}

void FallBuilding::fn_800E2B84() {
    Mtx34f matrix;

    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    m_model->fn_801633DC(&matrix);
}

void FallBuilding::fn_800E2A6C(AttackCallbackParam &param) {
    if (m_state == 0 && !m_flags.Test(0) && fn_8015D4E4(param)) {
        boost::shared_ptr<CharaColliAttack> attack = param.m_attacker.lock();
        if (attack.get() != 0 && (attack->m_flags & 0x10)) {
            param.m_result = 1;
            if (m_desc->rumble) {
                fn_8016F0CC((u8 *)fn_80079808() + 0x70C, 1, 900);
                UnkPlayerInfo_80178B5C *player = fn_80178B5C(fn_80079808(), 0);
                if (player != 0) {
                    fn_8016F5B8((u8 *)player + 0x2C, 2, 200);
                }
            }
            m_flags.Set(0);
            return;
        }
    }
    param.m_result = 5;
}

const char *FallBuildingHolder::lbl_805E5190 = "FallBuildingHolder";

FallBuildingHolder::FallBuildingHolder(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner) {
    m_name = lbl_805E5190;
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
}

FallBuildingHolder::~FallBuildingHolder() {}

extern "C" void fn_800E292C(void) {
    s32 stage = *(s32 *)(lbl_8057D6A0 + 0xAC);
    if (stage == 12) {
        lbl_805EE874 = 1;
    } else if (stage == 5) {
        lbl_805EE874 = 2;
    } else {
        lbl_805EE874 = 0;
    }
    fn_8006B474("FALLBUILDING.BIN", 1);
}

extern "C" void fn_800E2928(void) {}

void FallBuildingHolder::fn_800E28C4(UnkPlacement_800C9CD0 *owner) {
    FallBuildingHolder *holder = new FallBuildingHolder(fn_801EB304(fn_8001C4F8(), 11), owner);
    holder->fn_800E2590(owner);
}

void FallBuildingHolder::vf_0x10(float dt) {
    if (m_building.get() != 0) {
        m_building->fn_800E2C48(dt);
    }
}

void FallBuildingHolder::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    FallBuildingParams old = m_params;

    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    if (m_params.type > lbl_805EE874) {
        m_params.type = lbl_805EE874;
        fn_800C9D68(owner, &m_params, sizeof(m_params));
    }
    if (old.type != m_params.type) {
        fn_800E2590(owner);
    }
    if (m_building.get() != 0) {
        m_building->fn_800E2BE4(owner);
    }
}

void FallBuildingHolder::fn_800E2590(UnkPlacement_800C9CD0 *owner) {
    m_building = boost::shared_ptr<FallBuilding>(new FallBuilding(this, owner));
}

static GadgetParamDesc lbl_80524188[] = {
    {1, "0:ANT15 1:ANT30 2:BLDG", 0, 0, 2, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_805241D8 = {
    "FallBuilding", fn_800E292C, fn_800E2928, FallBuildingHolder::fn_800E28C4, 0, 0, 0x3E9, 1, 0, 10,
    lbl_80524188,
};
