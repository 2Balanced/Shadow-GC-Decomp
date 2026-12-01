/* ArtWork::BreakableOrnament (class name from RTTI): the ART GADGET and ART GADGET ZONE gadgets, a
 * model of ARTISTGADGET.BIN or ARTGADGETZONE.BIN that breaks. Its "model" parameter picks an entry
 * of the file (the model, its motion, collision node and sound, the broken model, the debris, the
 * break sound and the hit points). Attacks take their damage off its hit points; a blow of more
 * than 0.9 that leaves some makes the model blink, and once none are left it spawns the entry's
 * debris, plays its break sound, rewards the attacker and shows the broken model (playing its
 * motion to the end), or finishes when the entry has none. A placement switch can show and hide
 * it, and once its owner reports so it fades out before it ends. ArtWork::Ornament
 * (Game/Ornament.cpp) is the unbreakable kind. File name inferred from the class. Method names
 * marked "(name inferred)" are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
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
#include "Game/GadgetSound.h"
#include "Game/GadgetUtil.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "Game/Vector3.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

/* The motion work of a model (struct name from the RTTI of its shared_ptr control block). */
struct _stMtnPlayWork;

/* The model entry of the table for one "model" parameter (GadgetBuilder::CrashInfoCtrl, from
 * RTTI; Game/GadgetBuilder.cpp). */
namespace GadgetBuilder {
class CrashInfoCtrl;
} // namespace GadgetBuilder

/* A model's table of named entries in its resource file (name as in Elevator). */
class UnkModelTable_80208888;

/* A sound entry of the table: fn_80208888 finds it by name (layout as in Stick and BreakWall). */
struct UnkSoundEntry_80208888 {
    /* 0x00 */ const char *name;
    /* 0x04 */ u32 field_0x4;
    /* 0x08 */ u32 soundId; /* passed to the sound calls as 16 bits */
    /* 0x0C */ u32 field_0xC;
    /* 0x10 */ Vec3f offset;
};
SIZE_ASSERT(UnkSoundEntry_80208888, 0x1C);

/* The debris of a model entry, from fn_802086C0 (names inferred, as in BreakWall). */
struct UnkDebrisEntry_802086C0 {
    /* 0x00 */ u32 field_0x0;
    /* 0x04 */ const char *fileName; /* the debris model file */
    /* 0x08 */ u8 field_0x8[0x18 - 0x8];
    /* 0x18 */ Vec3f offset;
};

/* The parameters of a debris spawn (layout from its constructor at 0x8015F0B8 and the users in
 * BreakObj, BreakWall and here; names inferred). */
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

/* The stage record at 0x8057D6A0 (see ActStageController.cpp); fn_802039E8 and fn_802039C8 test
 * the part of it at 0xA8 (meanings unknown). */
extern u8 lbl_8057D6A0[];

extern "C" {
/* Loads the model file fileName (behaviour inferred; arg0 unknown). */
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
/* Returns the file loader, and the table that file fileName keeps in it (behaviour inferred). */
void *fn_800122D4(void);
UnkModelTable_80208888 *fn_80012700(void *loader, int arg1, const char *fileName);
/* Builds the entry for model of the table, reports whether the table holds that entry, and
 * returns the sound entry named name or 0 (behaviour inferred). */
boost::shared_ptr<GadgetBuilder::CrashInfoCtrl> fn_80208978(UnkModelTable_80208888 *table, int model);
bool fn_80208BB8(UnkModelTable_80208888 *table, int model);
UnkSoundEntry_80208888 *fn_80208888(UnkModelTable_80208888 *table, const char *name);
/* Accessors of the entry (meanings inferred from their callers): the model (and motion) name and
 * its collision node name, the same two for the broken model, the debris, the break sound and the
 * hit points. */
const char *fn_802087D8(GadgetBuilder::CrashInfoCtrl *entry);
const char *fn_802087BC(GadgetBuilder::CrashInfoCtrl *entry);
const char *fn_802087A0(GadgetBuilder::CrashInfoCtrl *entry);
const char *fn_80208784(GadgetBuilder::CrashInfoCtrl *entry);
UnkDebrisEntry_802086C0 *fn_802086C0(GadgetBuilder::CrashInfoCtrl *entry);
UnkSoundEntry_80208888 *fn_80208618(GadgetBuilder::CrashInfoCtrl *entry);
float fn_802085FC(GadgetBuilder::CrashInfoCtrl *entry);

/* GadgetModelInfo functions not declared in its header (behaviour inferred): show the part
 * named name, play a motion, play it once, stop it, attach a character info to a node, the
 * attack of a node, the motion work of a named motion, the name of the variant loaded, whether
 * the model is hidden, hide and show it, make it blink, and fade it out or in. */
void fn_801629D8(GadgetModelInfo *model, const char *name, int arg2);
void fn_80160960(GadgetModelInfo *model, const char *motionName, int arg2);
void fn_801609F8(GadgetModelInfo *model, const char *motionName);
void fn_80160400(GadgetModelInfo *model, const char *motionName);
bool fn_80161AB8(GadgetModelInfo *model, const char *nodeName,
                 const boost::weak_ptr<CharInfo> &info, const char *motionName);
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *nodeName);
boost::weak_ptr<_stMtnPlayWork> fn_801601A0(GadgetModelInfo *model, const char *motionName);
const char *fn_801626D8(GadgetModelInfo *model);
bool fn_801626F4(GadgetModelInfo *model);
void fn_80162790(GadgetModelInfo *model);
void fn_8016271C(GadgetModelInfo *model);
void fn_8016268C(GadgetModelInfo *model, float time);
void fn_8015FC94(GadgetModelInfo *model, float time);
bool fn_8015FBF8(GadgetModelInfo *model);
void fn_8015FC20(GadgetModelInfo *model, float time);
/* Motion flag test and event iteration (see Stick.cpp). */
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);
int fn_80415854(_stMtnPlayWork *work, int arg1, u16 *type, void **data, int arg4);

/* Calls callback with param for each part of the model (behaviour inferred). */
void fn_8015FA78(GadgetModelInfo *model,
                 void *(*callback)(void *part, UnkParticleAttach_80169D00 *param),
                 UnkParticleAttach_80169D00 *param);
void *fn_80169D00(void *part, UnkParticleAttach_80169D00 *param);
/* Particle controller helpers (behaviour inferred): create, advance by dt, start, and hide and
 * show. */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_80166C70(GadgetParticle::GadgetParticleCtrl *ctrl);
void fn_80166B70(GadgetParticle::GadgetParticleCtrl *ctrl);

/* Starts sound id at position for owner, and plays sound id at position (behaviour inferred). */
UnkSoundHandle_801D3DC8 fn_801D3E58(u16 id, const Vec3f *position, Task *owner);
void fn_801D54F4(void *sound, u16 id, const Vec3f *position, int arg3, int arg4);
/* vector += value (behaviour from its body). */
void fn_8040CFF8(Vec3f *result, const Vec3f *value);
/* Spawns debris (behaviour inferred). */
void fn_8015D93C(UnkDebrisParam_8015F0B8 *param);
/* Gives the attacker the reward for breaking the object (behaviour inferred). */
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);
/* Gadget helpers (Game/Gadget.cpp): the owner's two end tests, and telling the owner. */
bool fn_8015A858(Gadget *gadget);
bool fn_8015A818(Gadget *gadget);
void fn_8015A7EC(Gadget *gadget);
void fn_8015A794(Gadget *gadget);
/* Reads the placement's flags and switch id (behaviour inferred). */
void fn_800C9E70(UnkPlacement_800C9CD0 *owner, u32 *flags);
void fn_800C9E50(UnkPlacement_800C9CD0 *owner, s32 *id);
/* A 32-bit flag word: fn_80014E04 clears it, fn_80014E1C sets bit, fn_8006127C clears bit and
 * fn_80014E34 tests bit (behaviour from their bodies). */
void fn_80014E04(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
/* Tests of the stage record (meanings unknown). */
bool fn_802039E8(void *record);
bool fn_802039C8(void *record);
}

namespace boost {

/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line (boost
 * 1.32's definition; as in BossCtrl.cpp). This unit has the first copy of the model entry's. */
template <> inline void shared_ptr<GadgetBuilder::CrashInfoCtrl>::reset() {
    this_type().swap(*this);
}

} // namespace boost

/* vector += value through the out-of-line helper (name inferred). */
inline void AddVector(Vec3f &vector, const Vec3f &value) {
    fn_8040CFF8(&vector, &value);
}

/* Sets the task's name (name inferred). Its argument keeps shared_ptr::get out of line, as retail
 * has it (as in Ornament.cpp). */
inline void SetTaskName(Task *task, const char *name) {
    task->m_name = name;
}

namespace ArtWork {

/* A 32-bit flag word (class name unknown). */
struct BreakableOrnamentFlags {
    BreakableOrnamentFlags() {
        fn_80014E04(&m_bits);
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

/* The parameter the owner supplies (name from the parameter table). */
struct BreakableOrnamentParams {
    BreakableOrnamentParams() : model(0) {}

    /* 0x0 */ s32 model;
};
SIZE_ASSERT(BreakableOrnamentParams, 0x4);

class BreakableOrnament : public Gadget {
  public:
    BreakableOrnament(Task *parent, UnkPlacement_800C9CD0 *owner, const char *fileName);
    virtual ~BreakableOrnament();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);
    virtual bool HasEnded();

    /* Copies the owner's position, rotation, parameter and flags (name inferred). */
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info's translation and rotation (name inferred). */
    void RebuildTransform();
    /* The attack callback of the model's collision (name inferred). */
    void OnAttack(AttackCallbackParam &param);
    /* Spawns the entry's debris and plays its break sound (name inferred). */
    void Break();
    /* Shows the entry's broken model and plays its motion and sound; false when the entry has
     * none (name inferred). */
    bool ShowBroken();

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x40 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x48 */ UnkModelTable_80208888 *m_table;
    /* 0x4C */ boost::shared_ptr<GadgetBuilder::CrashInfoCtrl> m_entry;
    /* 0x54 */ BreakableOrnamentParams m_params;
    /* 0x58 */ s32 m_state; /* 0 new, 1 standing, 2 hit, 3 breaking, 4 broken (inferred) */
    /* 0x5C */ s32 m_shownModel;
    /* 0x60 */ float m_hitPoints;
    /* 0x64 */ UnkSoundHandle_801D3DC8 m_sound;
    /* 0x80 */ BreakableOrnamentFlags m_bits; /* 0 the model has a motion, 1 placement flag
                                               * 0x400000, 2 a switch shows it, 3 fading out
                                               * (inferred) */
    /* 0x84 */ u32 pad_0x84; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(BreakableOrnament, 0x88);

const char *BreakableOrnament::s_taskName = "BreakableOrnament";

BreakableOrnament::BreakableOrnament(Task *parent, UnkPlacement_800C9CD0 *owner,
                                     const char *fileName)
    : Gadget(parent, owner) {
    m_name = s_taskName;
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_chara = fn_8015CD90(0x76, 4);
    m_shownModel = m_params.model;
    m_model = fn_8015F800(1, fileName);
    m_table = fn_80012700(fn_800122D4(), 1, fileName);
    if (!fn_80208BB8(m_table, m_params.model)) {
        fn_8015A7EC(this);
        fn_8015A794(this);
        m_flags |= 1;
        return;
    }

    m_entry = fn_80208978(m_table, m_params.model);
    GadgetBuilder::CrashInfoCtrl *entry = m_entry.get();
    fn_801629D8(m_model.get(), fn_802087D8(entry), 1);
    const char *motionName = fn_802087D8(m_entry.get());
    const char *nodeName = fn_802087BC(m_entry.get());
    bool attached = false;
    if (m_model->fn_80160BA0(motionName)) {
        m_model->fn_8015FF60();
        fn_80160960(m_model.get(), motionName, 1);
        m_bits.Set(0);
        if (fn_80161AB8(m_model.get(), nodeName, m_chara, motionName)) {
            attached = true;
        }
    } else {
        m_bits.Reset(0);
        if (m_model->fn_80161F08(nodeName, m_chara)) {
            attached = true;
        }
    }

    if (attached) {
        boost::weak_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), nodeName);
        if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
            collision->field_0x54 = 0;
            collision->field_0x55 = 1;
            collision->m_attackCallback =
                AttackCallback(boost::bind(&BreakableOrnament::OnAttack, this, _1));
        }
    }
    LoadFromOwner(m_owner);
    RebuildTransform();
    SetTaskName(this, fn_801626D8(m_model.get()));
    m_hitPoints = fn_802085FC(m_entry.get());
    fn_8015FC20(m_model.get(), -1.0f);
}

BreakableOrnament::~BreakableOrnament() {
    m_sound.fn_801D455C();
}

void BreakableOrnament::Behave(float dt) {
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
    }

    if (m_bits.Test(2)) {
        s32 id;
        fn_800C9E50(m_owner, &id);
        if (fn_8016904C(fn_800CB69C(), id) == 1) {
            if (!fn_801626F4(m_model.get())) {
                fn_80162790(m_model.get());
                if (m_particle.get() != 0) {
                    fn_80166C70(m_particle.get());
                }
            }
        } else if (fn_801626F4(m_model.get())) {
            fn_8016271C(m_model.get());
            if (m_particle.get() != 0) {
                fn_80166B70(m_particle.get());
            }
        }
    }

    switch (m_state) {
    case 0: {
        m_state = 1;
        if (m_model.get() != 0) {
            m_particle = fn_80166AF4();

            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_particle;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        }
        if (m_particle.get() != 0) {
            fn_80167010(m_particle.get(), -1);
        }
        UnkSoundEntry_80208888 *sound = fn_80208888(m_table, fn_802087D8(m_entry.get()));
        if (sound != 0) {
            Vec3f position(sound->offset.x, sound->offset.y, sound->offset.z);
            AddVector(position, m_chara->m_position);
            m_sound = fn_801D3E58(sound->soundId, &position, this);
        }
        break;
    }
    case 1:
        if (m_bits.Test(0)) {
            boost::shared_ptr<_stMtnPlayWork> work =
                fn_801601A0(m_model.get(), fn_802087D8(m_entry.get())).lock();
            if (work.get() != 0) {
                _stMtnPlayWork *iterator = work.get();
                u16 type;
                void *data;
                while (fn_80415854(iterator, 0, &type, &data, 0) != 0) {
                    if (type == 0x5001) {
                        const u32 *soundId = (const u32 *)data;
                        fn_801D54F4(fn_80053164(), *soundId, &m_chara->m_position, 0, 1);
                    }
                    iterator = 0;
                }
            }
        }
        break;
    case 2:
        Break();
        m_particle.reset();
        m_sound.fn_801D455C();
        if (!ShowBroken()) {
            fn_8015A794(this);
            m_flags |= 1;
        }
        break;
    case 3: {
        boost::shared_ptr<_stMtnPlayWork> work =
            fn_801601A0(m_model.get(), fn_802087A0(m_entry.get())).lock();
        if (work.get() != 0) {
            _stMtnPlayWork *iterator = work.get();
            u16 type;
            void *data;
            while (fn_80415854(iterator, 0, &type, &data, 0) != 0) {
                if (type == 0x5001) {
                    const u32 *soundId = (const u32 *)data;
                    fn_801D54F4(fn_80053164(), *soundId, &m_chara->m_position, 0, 1);
                }
                iterator = 0;
            }
            if (fn_80416F28(work.get(), 0, 1, 1) == 0 && fn_80416F28(work.get(), 0, 3, 1) != 0) {
                fn_80160400(m_model.get(), fn_802087A0(m_entry.get()));
                m_state = 4;
            }
        }
        break;
    }
    case 4:
        /* Broken. Listing the case keeps the original's extra branch. */
        break;
    }

    RebuildTransform();
}

void BreakableOrnament::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    int model = m_params.model;

    LoadFromOwner(owner);
    RebuildTransform();
    if (m_model.get() != 0) {
        if (m_params.model != model) {
            m_particle.reset();
            m_sound.fn_801D455C();
            m_model->fn_80161880();
            m_model->fn_801604FC();
            m_model->fn_80162804();
            m_entry.reset();
            if (!fn_80208BB8(m_table, m_params.model)) {
                return;
            }
            m_entry = fn_80208978(m_table, m_params.model);
            m_shownModel = m_params.model;
            fn_801629D8(m_model.get(), fn_802087D8(m_entry.get()), 1);
            const char *motionName = fn_802087D8(m_entry.get());
            const char *nodeName = fn_802087BC(m_entry.get());
            bool attached = false;
            if (m_model->fn_80160BA0(motionName)) {
                m_model->fn_8015FF60();
                fn_80160960(m_model.get(), motionName, 1);
                if (fn_80161AB8(m_model.get(), nodeName, m_chara, motionName)) {
                    attached = true;
                }
            } else if (m_model->fn_80161F08(nodeName, m_chara)) {
                attached = true;
            }

            if (attached) {
                boost::weak_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), nodeName);
                if (boost::shared_ptr<CharaColliAttack> collision = attack.lock()) {
                    collision->field_0x54 = 0;
                    collision->field_0x55 = 1;
                    collision->m_attackCallback =
                        AttackCallback(boost::bind(&BreakableOrnament::OnAttack, this, _1));
                }
            }
            m_hitPoints = fn_802085FC(m_entry.get());
        }
        m_model->fn_80162EF4();
        m_model->fn_8016108C();
    }
}

void BreakableOrnament::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    u32 flags;
    s32 id;

    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_state = 0;
    fn_800C9E70(owner, &flags);
    if (flags & 0x400000) {
        m_bits.Set(1);
    } else {
        m_bits.Reset(1);
    }
    fn_800C9E50(owner, &id);
    if (id > 0) {
        m_bits.Set(2);
    } else {
        m_bits.Reset(2);
    }
    m_bits.Reset(3);
}

void BreakableOrnament::RebuildTransform() {
    if (m_model.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        fn_8040B884(&matrix, m_chara->m_rotation.x);
        fn_8040B80C(&matrix, m_chara->m_rotation.z);
        m_model->fn_801633DC(&matrix);
    }
}

void BreakableOrnament::OnAttack(AttackCallbackParam &param) {
    if (m_state == 1) {
        if (boost::shared_ptr<CharaColliAttack> attack = param.m_attacker.lock()) {
            if (attack->m_flags & 2) {
                param.m_result = 5;
                return;
            }
            m_hitPoints -= param.m_damage;
            if (m_hitPoints <= 0.0f) {
                param.m_result = 3;
                m_state = 2;
                if (boost::shared_ptr<CharInfo> attacker = attack->m_owner.lock()) {
                    fn_8020642C(attacker, 0x23);
                }
            } else if (param.m_damage > 0.9f) {
                param.m_result = 1;
                if (m_model.get() != 0) {
                    fn_8016268C(m_model.get(), 0.25f);
                }
            } else {
                param.m_result = 5;
            }
            return;
        }
    }
    param.m_result = 5;
}

void BreakableOrnament::Break() {
    void *record = lbl_8057D6A0 + 0xA8;
    if (fn_802039E8(record) && !fn_802039C8(record)) {
        return;
    }

    if (m_entry.get() != 0) {
        UnkDebrisEntry_802086C0 *debris = fn_802086C0(m_entry.get());
        if (debris != 0) {
            s32 model = (s32)fn_80012700(fn_800122D4(), 1, debris->fileName);
            if (model != 0) {
                UnkDebrisParam_8015F0B8 param(m_chara, 0);

                param.position.x += debris->offset.x;
                param.position.y += debris->offset.y;
                param.position.z += debris->offset.z;
                param.scale = 1.3f;
                param.model = model;
                param.field_0x54 = 1;
                param.count = 90;
                if (m_bits.Test(1)) {
                    param.floorHeight = m_chara->m_position.y;
                    param.hasFloor = 1;
                }
                fn_8015D93C(&param);
            }
        }

        UnkSoundEntry_80208888 *sound = fn_80208618(m_entry.get());
        if (sound != 0) {
            Vector3 position(AsVector3(m_chara->m_position));
            position.x += sound->offset.x;
            position.y += sound->offset.y;
            position.z += sound->offset.z;
            fn_801D54F4(fn_80053164(), sound->soundId, AsVec3f(position), 0, 1);
        }
    }
}

bool BreakableOrnament::ShowBroken() {
    if (m_entry.get() != 0 && fn_802087A0(m_entry.get()) != 0) {
        m_model->fn_80161880();
        m_model->fn_801604FC();
        m_model->fn_80162804();
        fn_801629D8(m_model.get(), fn_802087A0(m_entry.get()), 1);
        RebuildTransform();
        if (m_model->fn_80160BA0(fn_802087A0(m_entry.get()))) {
            m_model->fn_8015FF60();
            fn_80161AB8(m_model.get(), fn_80208784(m_entry.get()), m_chara,
                        fn_802087A0(m_entry.get()));
            fn_801609F8(m_model.get(), fn_802087A0(m_entry.get()));
            RebuildTransform();
            m_state = 3;
        } else if (fn_80208784(m_entry.get()) != 0) {
            m_model->fn_80161F08(fn_80208784(m_entry.get()), m_chara);
            m_state = 4;
        } else {
            m_state = 4;
        }

        if (m_model.get() != 0) {
            m_particle = fn_80166AF4();

            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_particle;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        }
        if (m_particle.get() != 0) {
            fn_80167010(m_particle.get(), -1);
        }
        UnkSoundEntry_80208888 *sound = fn_80208888(m_table, fn_802087A0(m_entry.get()));
        if (sound != 0) {
            Vec3f position(sound->offset.x, sound->offset.y, sound->offset.z);
            AddVector(position, m_chara->m_position);
            m_sound = fn_801D3E58(sound->soundId, &position, this);
        }
        return true;
    }
    return false;
}

bool BreakableOrnament::HasEnded() {
    if (fn_8015A858(this)) {
        m_flags |= 1;
        return true;
    }
    if (!m_bits.Test(3)) {
        if (fn_8015A818(this)) {
            m_bits.Set(3);
            if (m_model.get() != 0) {
                fn_8015FC94(m_model.get(), -1.0f);
            }
        }
    } else if (m_model.get() != 0 && fn_8015FBF8(m_model.get())) {
        m_flags |= 1;
        return true;
    }
    return false;
}

} // namespace ArtWork

/* The hooks and spawn functions of the two gadget types (names inferred). */
extern "C" void fn_800E3FDC(void) {
    fn_8006B474("ARTISTGADGET.BIN", 1);
}

extern "C" void fn_800E3FD8(void) {}

extern "C" void fn_800E3F78(UnkPlacement_800C9CD0 *owner) {
    Task *parent = fn_801EB304(fn_8001C4F8(), 11);
    new ArtWork::BreakableOrnament(parent, owner, "ARTISTGADGET.BIN");
}

extern "C" void fn_800E3F4C(void) {
    fn_8006B474("ARTGADGETZONE.BIN", 1);
}

extern "C" void fn_800E3F48(void) {}

extern "C" void fn_800E3EE8(UnkPlacement_800C9CD0 *owner) {
    Task *parent = fn_801EB304(fn_8001C4F8(), 11);
    new ArtWork::BreakableOrnament(parent, owner, "ARTGADGETZONE.BIN");
}

static GadgetParamDesc lbl_805242F0[] = {
    {1, "model", 0, 0, 0x10000, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80524340 = {
    "ART GADGET", fn_800E3FDC, fn_800E3FD8, fn_800E3F78, 0, 0, 0x2589, 1, 0, 10, lbl_805242F0,
};

GadgetClassDesc lbl_80524364 = {
    "ART GADGET ZONE", fn_800E3F4C, fn_800E3F48, fn_800E3EE8, 0, 0, 0x2591, 1, 0, 10, lbl_805242F0,
};
