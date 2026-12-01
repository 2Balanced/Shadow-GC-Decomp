/* ElecCircuit (class name from RTTI): the ELEC_CIRCUIT gadget, the CIRCUIT.BIN model of the electric
 * circuit. It waits on its stage switch: while the switch is off the model sits still, and once the
 * switch reads on the model plays its powered-up animation and the gadget stays in that state. A
 * circuit whose switch is already on when it first updates skips the start-up variant (it also runs
 * fn_801604FC). File name taken from the class. Method and member names are this project's own.
 * Definitions are in reverse address order (deferred inlining emits the last definition first). */
#include "Game/CharInfo.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/MathConstants.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

class ElecCircuit : public Gadget {
  public:
    ElecCircuit(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~ElecCircuit();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Spawns a circuit on task layer 11. */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Takes position, rotation and switch number from the placement record. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Moves the model to the gadget's position, turned about Y. */
    void RebuildTransform();

    static const char *s_taskName;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ GadgetModelInfo *m_model;
    /* 0x3C */ u8 m_switchNo;
    /* 0x40 */ s32 m_mode; /* 0 first update, 1 waiting, 3 powered */
    /* 0x44 */ u32 pad_0x44;
};
SIZE_ASSERT(ElecCircuit, 0x48);

const char *ElecCircuit::s_taskName = "ElecCircuit";

ElecCircuit::ElecCircuit(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = s_taskName;
    m_chara = fn_8015CB88(0x58, 4, "ElecCircuit");
    m_model = new GadgetModelInfo(1, "CIRCUIT.BIN");
    m_model->fn_80162A68(0, 0);
    m_model->fn_80161F08("col", m_chara);
    ReadPlacement(m_owner);
    m_mode = 0;
    RebuildTransform();
}

ElecCircuit::~ElecCircuit() {
    if (m_model != 0) {
        delete m_model;
        m_model = 0;
    }
}

void ElecCircuit::Behave(float dt) {
    if (m_model != 0) {
        m_model->fn_80162FB0(dt);
    }

    switch (m_mode) {
    case 0:
        if (fn_8016904C(fn_800CB69C(), m_switchNo) == 1) {
            m_mode = 3;
            m_model->fn_80161880();
            m_model->fn_801604FC();
            m_model->fn_80162804();
            m_model->fn_80162A68(1, 0);
        } else {
            m_mode = 1;
        }
        break;
    case 1:
        if (fn_8016904C(fn_800CB69C(), m_switchNo) == 1) {
            m_mode = 3;
            m_model->fn_80161880();
            m_model->fn_80162804();
            m_model->fn_80162A68(1, 0);
            m_model->fn_80160C28(0);
            m_model->fn_80160B18(0);
        }
        break;
    case 2:
        break;
    }

    RebuildTransform();
}

void ElecCircuit::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    m_mode = 1;
    RebuildTransform();
    if (m_model != 0) {
        m_model->fn_80162EF4();
        m_model->fn_8016108C();
    }
}

void ElecCircuit::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9E60(owner, &m_switchNo);
}

void ElecCircuit::RebuildTransform() {
    if (m_model != 0) {
        Mtx34f world;

        fn_8040C148(&world, &lbl_805E0720);
        fn_8040B59C(&world, &m_chara->m_position);
        fn_8040B848(&world, m_chara->m_rotation.y);
        m_model->fn_801633DC(&world);
    }
}

extern "C" void fn_801F7910(void) {
    fn_8006B474("CIRCUIT.BIN", 1);
}

extern "C" void fn_801F790C(void) {}

void ElecCircuit::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new ElecCircuit(fn_801EB304(fn_8001C4F8(), 11), owner);
}

GadgetClassDesc lbl_805422C0 = {
    "ELEC_CIRCUIT", fn_801F7910, fn_801F790C, ElecCircuit::Instantiate, 0, 0, 0x7D0, 1, 0, 10, 0,
};
