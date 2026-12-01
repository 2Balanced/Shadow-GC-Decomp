/* CityChaosEmerald (class name from RTTI; its s_taskName and its type name are "CityChaosEmerald"):
 * a Chaos Emerald placed in a city stage (CITYCHAOSEMERALD.BIN) with a looping sound. When a
 * character touches it, it starts an effect, plays a sound, sets a flag in the game state, turns
 * on its stage switch, removes itself from its owner record and ends. File name from the class.
 * Names marked "(name inferred)" are not original. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first). */
#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetUtil.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

/* The game state block in .bss (layout of the byte this unit sets only; see GoalRing.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x00 */ u8 field_0x0[0xC1];
    /* 0xC1 */ u8 field_0xC1; /* set when an emerald or a goal ring is touched (meaning unknown) */
    /* 0xC2 */ u8 field_0xC2[0x150 - 0xC2];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern "C" {
/* Loads a gadget model (see GadgetUtil.h). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
/* Attaches a character info to the collision of a model variant (see CandleStick.cpp). */
bool fn_80161FC8(GadgetModelInfo *model, int variant, const boost::weak_ptr<CharInfo> &info);
/* Whether a collision's contacts include a character (behaviour inferred; see Coaster.cpp). */
bool fn_8015D2EC(UnkColliContacts_8001EE04 *contacts);
/* Starts effect id at position, pointing along direction (behaviour inferred). */
boost::weak_ptr<Effect::System::EffectElement> fn_80168C48(const Vec3f *position,
                                                           const Vec3f *direction, int id);
/* Plays sound id (behaviour inferred). */
void fn_801D560C(void *manager, int soundId, int arg2, int arg3);
/* Starts the looping sound soundId at charInfo's position for owner (see CandleStick.cpp). */
UnkSoundHandle_801D3DC8 fn_801D3E58(int soundId, GadgetCharInfo *charInfo, void *owner);
/* Reads the owner's switch id, and turns a stage switch on (see BAGunShip.cpp, BombingWall.cpp). */
void fn_800C9E50(UnkPlacement_800C9CD0 *owner, s32 *id);
void fn_8016907C(UnkSwitchBank_800CB69C *manager, int id, int arg2);
/* Takes the gadget out of its owner record (behaviour inferred; see ArkCannon.cpp). */
void fn_800C9B04(UnkPlacement_800C9CD0 *owner);

extern UnkGameState_8057D6A0 lbl_8057D6A0;
}

class CityChaosEmerald : public Gadget {
  public:
    CityChaosEmerald(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~CityChaosEmerald();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Copies the owner's position, rotation and switch id. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info's position and heading. */
    void RebuildTransform();
    /* The model's collision callback. */
    void OnColliDetect(ColliDetectArgs &args);

    static const char *s_taskName;

    /* Member names are inferred. */
    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x40 */ s32 m_switchId;
    /* 0x44 */ UnkSoundHandle_801D3DC8 m_sound;
};
SIZE_ASSERT(CityChaosEmerald, 0x60);

const char *CityChaosEmerald::s_taskName = "CityChaosEmerald";

CityChaosEmerald::CityChaosEmerald(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    m_chara = fn_8015CD90(0x4F, 4);
    m_model = fn_8015F800(1, "CITYCHAOSEMERALD.BIN");
    m_model->fn_80162A68(0, 0);
    fn_80161FC8(m_model.get(), 0, m_chara);
    fn_800D0B64(m_model->field_0x4, boost::bind(&CityChaosEmerald::OnColliDetect, this, _1));
    ReadPlacement(owner);
    RebuildTransform();
    m_sound = fn_801D3E58(0x712E, m_chara.get(), this);
}

CityChaosEmerald::~CityChaosEmerald() {
    m_sound.fn_801D455C();
}

extern "C" void fn_800DFDD0(void) {
    fn_8006B474("CITYCHAOSEMERALD.BIN", 1);
}

extern "C" void fn_800DFDCC(void) {}

void CityChaosEmerald::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new CityChaosEmerald(fn_801EB304(fn_8001C4F8(), 11), owner);
}

void CityChaosEmerald::Behave(float dt) {
    m_model->fn_80162FB0(dt);
}

void CityChaosEmerald::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    RebuildTransform();
    m_model->fn_80162EF4();
}

void CityChaosEmerald::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9E50(owner, &m_switchId);
}

void CityChaosEmerald::RebuildTransform() {
    Mtx34f matrix;

    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    m_model->fn_801633DC(&matrix);
}

void CityChaosEmerald::OnColliDetect(ColliDetectArgs &args) {
    if (fn_8015D2EC(args.m_contacts)) {
        Vec3f direction(0.0f, 0.0f, -1.0f);
        fn_80168C48(&m_chara->m_position, &direction, 12);
        fn_801D560C(fn_80053164(), 0xE017, 0, 0);
        lbl_8057D6A0.field_0xC1 = 1;
        fn_8016907C(fn_800CB69C(), m_switchId, 1);
        fn_800C9B04(m_owner);
        m_flags |= 1;
    }
}

GadgetClassDesc lbl_80523F9C = {
    "CityChaosEmerald", fn_800DFDD0, fn_800DFDCC, CityChaosEmerald::Instantiate, 0, 0, 0x3E8, 1, 0, 10, 0,
};
