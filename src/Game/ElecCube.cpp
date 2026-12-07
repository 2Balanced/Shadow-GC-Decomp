/* ElecCube (class name from RTTI): the ELEC_CUBE gadget, the large rolling ROLLBLOCK.BIN cube of
 * the electric circuit area. It drifts from one random orientation to the next: each turn eases in
 * quickly over its first 0.3 seconds and settles over the next 1.2, and after 1.5 seconds a new goal
 * is drawn. Its one parameter scales the model and its collision. File name taken from the class.
 * Method and member names are this project's own. Definitions are in reverse address order
 * (deferred inlining emits the last definition first). */
#include "Game/CharInfo.h"
#include "Game/FileQueue.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetModelInfo.h"
#include "Game/MathConstants.h"
#include "Game/Random.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

class ElecCube : public Gadget {
  public:
    ElecCube(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~ElecCube();
    virtual void Behave(float dt);
    virtual void ReloadPlacement(UnkPlacement_800C9CD0 *owner);

    /* Spawns a cube on task layer 11. */
    static void Instantiate(UnkPlacement_800C9CD0 *owner);

    /* Takes position, rotation and the scale parameter from the placement record. */
    void ReadPlacement(UnkPlacement_800C9CD0 *owner);
    /* Moves the model to the gadget's position and orientation, scaled. */
    void RebuildTransform();
    /* Turns the cube towards m_goal and draws a new goal once the turn is over. */
    void fn_8021BD74(float dt);
    /* Draws the next goal: a small random tilt from m_from, pushed further about one random axis. */
    void PickGoal();
    /* Unused: resizes the collision and draws a new goal (see its definition). */
    void ResizeAndPickGoal();

    static const char *s_taskName;

    /* 0x30 */ float m_scale; /* the placement's parameter block */
    /* 0x34 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x3C */ GadgetModelInfo *m_model;
    /* 0x40 */ float m_elapsed;
    /* 0x44 */ Vec3f m_from;
    /* 0x50 */ Vec3f m_goal;
    /* 0x5C */ u32 pad_0x5C;
};
SIZE_ASSERT(ElecCube, 0x60);

const char *ElecCube::s_taskName = "ElecCube";

inline void ElecCube::PickGoal() {
    m_goal.x = fn_8040EC80(0.1f * -lbl_805FAD38, 0.1f * lbl_805FAD38);
    m_goal.y = fn_8040EC80(0.1f * -lbl_805FAD38, 0.1f * lbl_805FAD38);
    m_goal.z = fn_8040EC80(0.1f * -lbl_805FAD38, 0.1f * lbl_805FAD38);
    switch (fn_8040EA90(3)) {
    case 0:
        m_goal.x += m_goal.x < 0.0f ? 0.6f * -lbl_805FAD38 : 0.6f * lbl_805FAD38;
        break;
    case 1:
        m_goal.y += m_goal.y < 0.0f ? 0.6f * -lbl_805FAD38 : 0.6f * lbl_805FAD38;
        break;
    case 2:
        m_goal.z += m_goal.z < 0.0f ? 0.6f * -lbl_805FAD38 : 0.6f * lbl_805FAD38;
        break;
    }
    m_goal.x += m_from.x;
    m_goal.y += m_from.y;
    m_goal.z += m_from.z;
}

ElecCube::ElecCube(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_from.x = 0.0f;
    m_from.y = 0.0f;
    m_from.z = 0.0f;
    m_goal.x = 0.0f;
    m_goal.y = 0.0f;
    m_goal.z = 0.0f;
    m_name = s_taskName;
    fn_800C9DBC(owner, &m_scale, sizeof(m_scale));
    m_chara = fn_8015CB88(0x58, 4, "ElecCube");
    m_model = new GadgetModelInfo(1, "ROLLBLOCK.BIN");
    m_model->fn_80162A68(0, 0);
    ReadPlacement(m_owner);
    m_model->fn_80161F08("col", m_chara);
    m_model->fn_801617D0(0, -2, 70.0f * m_scale, 1.0f, 1.0f);

    switch (fn_8040EA90(3)) {
    case 0:
        m_chara->field_0x30 = 0;
        break;
    case 1:
        m_chara->field_0x30 = 1;
        break;
    case 2:
        m_chara->field_0x30 = 2;
        break;
    }

    m_elapsed = 0.0f;
    m_from.x = fn_8040EC80(-lbl_805FAD38, lbl_805FAD38);
    m_from.y = fn_8040EC80(-lbl_805FAD38, lbl_805FAD38);
    m_from.z = fn_8040EC80(-lbl_805FAD38, lbl_805FAD38);

    PickGoal();
    RebuildTransform();
}

ElecCube::~ElecCube() {
    if (m_model != 0) {
        delete m_model;
        m_model = 0;
    }
}

void ElecCube::Behave(float dt) {
    if (m_model != 0) {
        m_model->fn_80162FB0(dt);
    }
    fn_8021BD74(dt);
    RebuildTransform();
}

void ElecCube::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {
    ReadPlacement(owner);
    RebuildTransform();
    if (m_model != 0) {
        m_model->fn_80162EF4();
        m_model->fn_801617D0(0, -2, 70.0f * m_scale, 1.0f, 1.0f);
        m_model->fn_8016108C();
    }
}

void ElecCube::ReadPlacement(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_scale, sizeof(m_scale));
}

void ElecCube::RebuildTransform() {
    if (m_model != 0) {
        Mtx34f world;

        fn_8040C148(&world, &lbl_805E0720);
        fn_8040B59C(&world, &m_chara->m_position);
        fn_8001E070(&world, &m_chara->m_rotation, m_chara->field_0x30);
        fn_8040B720(&world, m_scale, m_scale, m_scale);
        m_model->fn_801633DC(&world);
    }
}

// fn_8021BD74: roll
void ElecCube::fn_8021BD74(float dt) {
    float t;

    m_elapsed += dt;
    if (m_elapsed < 0.3f) {
        t = 0.7f * (m_elapsed / 0.3f);
    } else {
        t = 0.3f * ((m_elapsed - 0.3f) / 1.2f) + 0.7f;
        if (t > 1.0f) {
            t = 1.0f;
        }
    }

    /* t + (1 - t) is always 1; the division is in the game. */
    float spanX = m_goal.x - m_from.x;
    m_chara->m_rotation.x = m_from.x + spanX * t / (t + (1.0f - t));
    float spanY = m_goal.y - m_from.y;
    m_chara->m_rotation.y = m_from.y + spanY * t / (t + (1.0f - t));
    float spanZ = m_goal.z - m_from.z;
    m_chara->m_rotation.z = m_from.z + spanZ * t / (t + (1.0f - t));

    if (m_elapsed > 1.5f) {
        m_elapsed = 0.0f;
        m_from.x = m_goal.x;
        m_from.y = m_goal.y;
        m_from.z = m_goal.z;

        PickGoal();
    }
}

/* Not called anywhere, so the linker drops it from the game. It is here because the game's .sdata2
 * pools the collision size constants and then PickGoal's ahead of Roll's, which is what a function
 * using both, defined at this point of the file, does. */
void ElecCube::ResizeAndPickGoal() {
    m_model->fn_801617D0(0, -2, 70.0f * m_scale, 1.0f, 1.0f);
    PickGoal();
}

extern "C" void fn_8021BD48(void) {
    fn_8006B474("ROLLBLOCK.BIN", 1);
}

extern "C" void fn_8021BD44(void) {}

void ElecCube::Instantiate(UnkPlacement_800C9CD0 *owner) {
    new ElecCube(fn_801EB304(fn_8001C4F8(), 11), owner);
}

static GadgetParamDesc lbl_805458F0[] = {
    {4, "Scale", 0, 0, 0, 1.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80545940 = {
    "ELEC_CUBE", fn_8021BD48, fn_8021BD44, ElecCube::Instantiate, 0, 0, 0x7E2, 1, 0, 10, lbl_805458F0,
};
