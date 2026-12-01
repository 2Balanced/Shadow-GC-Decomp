/* ElecWakka (class name from RTTI): the ELEC_WAKKA gadget, the WAKKA.BIN ring of the electric
 * circuit area. It spins about its Y axis at half a turn per second and otherwise follows its
 * placement. File name taken from the class. Method and member names are this project's own.
 * Definitions are in reverse address order (deferred inlining emits the last definition first). */
#include "Game/CharInfo.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

class ElecWakka : public Gadget {
  public:
    ElecWakka(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~ElecWakka();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Spawns a ring on task layer 11. */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Takes position and rotation from the placement record. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Moves the model to the gadget's position, turned about Y. */
    void RebuildTransform();
    /* Advances the spin about Y by dt seconds. */
    void Spin(float dt);

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ GadgetModelInfo *m_model;
    /* 0x3C */ u32 pad_0x3C;
};
SIZE_ASSERT(ElecWakka, 0x40);

const char *ElecWakka::s_taskName = "ElecWakka";

ElecWakka::ElecWakka(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    m_chara = fn_8015CB88(0x58, 4, "ElecWakka");
    m_model = new GadgetModelInfo(1, "WAKKA.BIN");
    m_model->fn_80162A68(0, 0);
    ReadPlacement(m_owner);
    RebuildTransform();
}

ElecWakka::~ElecWakka() {
    if (m_model != 0) {
        delete m_model;
        m_model = 0;
    }
}

void ElecWakka::Behave(float dt) {
    if (m_model != 0) {
        m_model->fn_80162FB0(dt);
    }
    Spin(dt);
    RebuildTransform();
}

void ElecWakka::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    RebuildTransform();
    if (m_model != 0) {
        m_model->fn_80162EF4();
    }
}

void ElecWakka::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
}

void ElecWakka::RebuildTransform() {
    if (m_model != 0) {
        Mtx34f world;
        Mtx34f place;

        SetTranslationMtx(&place, m_chara->m_position);
        fn_8040C148(&world, &place);
        fn_8040B848(&world, m_chara->m_rotation.y);
        m_model->fn_801633DC(&world);
    }
}

/* An angle of n full turns, in radians. */
inline float TurnsToRadians(float n) {
    return 2.0f * lbl_805FAD38 * n;
}

void ElecWakka::Spin(float dt) {
    m_chara->m_rotation.y += dt * TurnsToRadians(0.5f);
}

extern "C" void fn_80231398(void) {
    fn_8006B474("WAKKA.BIN", 1);
}

extern "C" void fn_80231394(void) {}

void ElecWakka::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new ElecWakka(fn_801EB304(fn_8001C4F8(), 11), owner);
}

GadgetClassDesc lbl_80547000 = {
    "ELEC_WAKKA", fn_80231398, fn_80231394, ElecWakka::Instantiate, 0, 0, 0x7E5, 1, 0, 10, 0,
};
