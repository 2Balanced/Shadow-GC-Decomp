/* ElecPillar (class name from RTTI): the ELEC_PILLAR gadget, a static PILLAR.BIN model of the
 * electric circuit area. It has no parameters and no behaviour beyond following its placement: the
 * model sits at the gadget's position, turned about Y, then X, then Z. File name taken from the
 * class. Method and member names are this project's own. Definitions are in reverse address order
 * (deferred inlining emits the last definition first). */
#include "Game/CharInfo.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

class ElecPillar : public Gadget {
  public:
    ElecPillar(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~ElecPillar();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Spawns a pillar on task layer 11. */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Takes position and rotation from the placement record. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Moves the model to the gadget's position and rotation. */
    void RebuildTransform();

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ GadgetModelInfo *m_model;
    /* 0x3C */ u32 pad_0x3C;
};
SIZE_ASSERT(ElecPillar, 0x40);

const char *ElecPillar::s_taskName = "ElecPillar";

ElecPillar::ElecPillar(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    m_chara = fn_8015CB88(0x58, 4, "ElecPillar");
    m_model = new GadgetModelInfo(1, "PILLAR.BIN");
    m_model->fn_80162A68(0, 0);
    m_model->fn_80161F08("col", m_chara);
    ReadPlacement(m_owner);
    RebuildTransform();
}

ElecPillar::~ElecPillar() {
    if (m_model != 0) {
        delete m_model;
        m_model = 0;
    }
}

void ElecPillar::Behave(float dt) {
    if (m_model != 0) {
        m_model->fn_80162FB0(dt);
    }
    RebuildTransform();
}

void ElecPillar::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    RebuildTransform();
    if (m_model != 0) {
        m_model->fn_80162EF4();
        m_model->fn_8016108C();
    }
}

void ElecPillar::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
}

void ElecPillar::RebuildTransform() {
    if (m_model != 0) {
        Mtx34f world;
        Mtx34f place;

        SetTranslationMtx(&place, m_chara->m_position);
        fn_8040C148(&world, &place);
        fn_8040B848(&world, m_chara->m_rotation.y);
        fn_8040B884(&world, m_chara->m_rotation.x);
        fn_8040B80C(&world, m_chara->m_rotation.z);
        m_model->fn_801633DC(&world);
    }
}

extern "C" void fn_8021C604(void) {
    fn_8006B474("PILLAR.BIN", 1);
}

extern "C" void fn_8021C600(void) {}

void ElecPillar::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new ElecPillar(fn_801EB304(fn_8001C4F8(), 11), owner);
}

GadgetClassDesc lbl_805459A8 = {
    "ELEC_PILLAR", fn_8021C604, fn_8021C600, ElecPillar::Instantiate, 0, 0, 0x7E3, 1, 0, 10, 0,
};
