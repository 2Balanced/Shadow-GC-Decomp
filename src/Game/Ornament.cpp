/* ArtWork::Ornament (class name from RTTI): the ART WORK and ART WORK ZONE gadgets, a model that
 * only stands and animates. Its "model" parameter picks an entry of ARTISTWORK.BIN or
 * ARTWORKZONE.BIN (the model, its motion and collision node, and a looping sound) and its "scale
 * X/Y/Z" parameters scale the model. Unlike ArtWork::BreakableOrnament (Game/BreakableOrnament.cpp)
 * it cannot be broken. File name inferred from the class. Method names marked "(name inferred)"
 * are not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include "Game/CharInfo.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetUtil.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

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
/* The entry's model (and motion) name and its collision node name (meanings inferred). */
const char *fn_802087D8(GadgetBuilder::CrashInfoCtrl *entry);
const char *fn_802087BC(GadgetBuilder::CrashInfoCtrl *entry);

/* GadgetModelInfo functions not declared in its header (behaviour inferred): show the part
 * named name, play a motion, attach a character info to a node, the motion work of a named
 * motion, and the name of the variant loaded. */
void fn_801629D8(GadgetModelInfo *model, const char *name, int arg2);
void fn_80160960(GadgetModelInfo *model, const char *motionName, int arg2);
bool fn_80161AB8(GadgetModelInfo *model, const char *nodeName,
                 const boost::weak_ptr<CharInfo> &info, const char *motionName);
boost::weak_ptr<_stMtnPlayWork> fn_801601A0(GadgetModelInfo *model, const char *motionName);
const char *fn_801626D8(GadgetModelInfo *model);
/* Motion event iteration (see Stick.cpp): starts at work, continues while work is null, and
 * returns zero at the end. */
int fn_80415854(_stMtnPlayWork *work, int arg1, u16 *type, void **data, int arg4);

/* Calls callback with param for each part of the model (behaviour inferred). */
void fn_8015FA78(GadgetModelInfo *model,
                 void *(*callback)(void *part, UnkParticleAttach_80169D00 *param),
                 UnkParticleAttach_80169D00 *param);
void *fn_80169D00(void *part, UnkParticleAttach_80169D00 *param);
/* Creates a particle controller, advances it by dt and starts its emitters (behaviour inferred). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);

/* Starts sound id at position for owner, and plays sound id at position (behaviour inferred). */
UnkSoundHandle_801D3DC8 fn_801D3E58(u16 id, const Vec3f *position, Task *owner);
void fn_801D54F4(void *sound, u16 id, const Vec3f *position, int arg3, int arg4);
/* vector += value (behaviour from its body). */
void fn_8040CFF8(Vec3f *result, const Vec3f *value);
/* Tells the gadget's owner that the gadget is done (behaviour inferred; see Gadget.cpp). */
void fn_8015A7EC(Gadget *gadget);
void fn_8015A794(Gadget *gadget);
}

/* Sets the task's name (name inferred). Its argument keeps shared_ptr::get out of line, as retail
 * has it. */
inline void SetTaskName(Task *task, const char *name) {
    task->m_name = name;
}

/* vector += value through the out-of-line helper (name inferred). */
inline void AddVector(Vec3f &vector, const Vec3f &value) {
    fn_8040CFF8(&vector, &value);
}

namespace ArtWork {

/* The parameters the owner supplies (names from the parameter table). */
struct OrnamentParams {
    OrnamentParams() : model(0) {
        scale[0] = 1.0f;
        scale[1] = 1.0f;
        scale[2] = 1.0f;
    }

    /* 0x0 */ s32 model;
    /* 0x4 */ float scale[3];
};
SIZE_ASSERT(OrnamentParams, 0x10);

class Ornament : public Gadget {
  public:
    Ornament(Task *parent, UnkPlacement_800C9CD0 *owner, const char *fileName);
    virtual ~Ornament();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Copies the owner's position, rotation and parameters (name inferred). */
    void LoadFromOwner(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info's translation and rotation, scaled (name
     * inferred). */
    void RebuildTransform();

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x40 */ boost::shared_ptr<GadgetBuilder::CrashInfoCtrl> m_entry;
    /* 0x48 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_particle;
    /* 0x50 */ s32 m_shownModel;
    /* 0x54 */ OrnamentParams m_params;
    /* 0x64 */ UnkModelTable_80208888 *m_table;
    /* 0x68 */ s32 m_state; /* 0 new, 1 standing (inferred) */
    /* 0x6C */ UnkSoundHandle_801D3DC8 m_sound;
    /* 0x88 */ u8 m_hasMotion; /* the entry's model has a motion (inferred) */
    /* 0x89 */ u8 pad_0x89[0x90 - 0x89]; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(Ornament, 0x90);

const char *Ornament::s_taskName = "Ornament";

Ornament::Ornament(Task *parent, UnkPlacement_800C9CD0 *owner, const char *fileName)
    : Gadget(parent, owner) {
    m_name = s_taskName;
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_chara = fn_8015CD90(0x77, 4);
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
    fn_801629D8(m_model.get(), fn_802087D8(entry), 0);
    const char *motionName = fn_802087D8(m_entry.get());
    const char *nodeName = fn_802087BC(m_entry.get());
    if (m_model->fn_80160BA0(motionName)) {
        m_model->fn_8015FF60();
        fn_80160960(m_model.get(), motionName, 1);
        m_hasMotion = 1;
        if (nodeName != 0) {
            fn_80161AB8(m_model.get(), nodeName, m_chara, motionName);
        }
    } else {
        m_hasMotion = 0;
        if (nodeName != 0) {
            m_model->fn_80161F08(nodeName, m_chara);
        }
    }
    LoadFromOwner(m_owner);
    RebuildTransform();
    SetTaskName(this, fn_801626D8(m_model.get()));
}

Ornament::~Ornament() {
    m_particle.reset();
    m_sound.fn_801D455C();
}

void Ornament::Behave(float dt) {
    if (m_model.get() != 0) {
        m_model->fn_80162FB0(dt);
    }
    if (m_particle.get() != 0) {
        fn_8016761C(m_particle.get(), dt);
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
        const char *name = fn_802087D8(m_entry.get());
        UnkSoundEntry_80208888 *sound = fn_80208888(m_table, name);
        if (sound != 0) {
            Vec3f position(sound->offset.x, sound->offset.y, sound->offset.z);
            AddVector(position, m_chara->m_position);
            m_sound = fn_801D3E58(sound->soundId, &position, this);
        }
        break;
    }
    case 1:
        if (m_hasMotion) {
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
        /* Listing the case keeps the original's extra branch (as in CircusBall.cpp). */
        break;
    }

    RebuildTransform();
}

void Ornament::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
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
            fn_801629D8(m_model.get(), fn_802087D8(m_entry.get()), 0);
            const char *motionName = fn_802087D8(m_entry.get());
            const char *nodeName = fn_802087BC(m_entry.get());
            if (m_model->fn_80160BA0(motionName)) {
                m_model->fn_8015FF60();
                fn_80160960(m_model.get(), motionName, 1);
                if (nodeName != 0) {
                    fn_80161AB8(m_model.get(), nodeName, m_chara, motionName);
                }
            } else if (nodeName != 0) {
                m_model->fn_80161F08(nodeName, m_chara);
            }
        }
        m_model->fn_80162EF4();
        m_model->fn_8016108C();
    }
}

void Ornament::LoadFromOwner(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_state = 0;
}

void Ornament::RebuildTransform() {
    if (m_model.get() != 0) {
        Mtx34f matrix;

        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        fn_8040B884(&matrix, m_chara->m_rotation.x);
        fn_8040B80C(&matrix, m_chara->m_rotation.z);
        fn_8040B720(&matrix, m_params.scale[0], m_params.scale[1], m_params.scale[2]);
        m_model->fn_801633DC(&matrix);
    }
}

} // namespace ArtWork

/* The hooks and spawn functions of the two gadget types (names inferred). */
extern "C" void fn_800E5AEC(void) {
    fn_8006B474("ARTISTWORK.BIN", 1);
}

extern "C" void fn_800E5AE8(void) {}

extern "C" void fn_800E5A88(UnkPlacement_800C9CD0 *owner) {
    Task *parent = fn_801EB304(fn_8001C4F8(), 11);
    new ArtWork::Ornament(parent, owner, "ARTISTWORK.BIN");
}

extern "C" void fn_800E5A5C(void) {
    fn_8006B474("ARTWORKZONE.BIN", 1);
}

extern "C" void fn_800E5A58(void) {}

extern "C" void fn_800E59F8(UnkPlacement_800C9CD0 *owner) {
    Task *parent = fn_801EB304(fn_8001C4F8(), 11);
    new ArtWork::Ornament(parent, owner, "ARTWORKZONE.BIN");
}

static GadgetParamDesc lbl_805243C8[] = {
    {1, "model", 0, -0x10000, 0x10000, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "scale X", 0, 0, 0, 1.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "scale Y", 0, 0, 0, 1.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "scale Z", 0, 0, 0, 1.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80524490 = {
    "ART WORK", fn_800E5AEC, fn_800E5AE8, fn_800E5A88, 0, 0, 0x2588, 1, 0, 10, lbl_805243C8,
};

GadgetClassDesc lbl_805244B4 = {
    "ART WORK ZONE", fn_800E5A5C, fn_800E5A58, fn_800E59F8, 0, 0, 0x2590, 1, 0, 10, lbl_805243C8,
};
