/* BackDrop (class name from RTTI): the BACKDROP gadget, a backdrop model from BACKDROP.BIN that rises
 * slowly and drops back to its placed height once it has risen too far. File name inferred from
 * the class. Method names marked "(name inferred)" are not original. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#include "Game/CharInfo.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/MathConstants.h"
#include "Game/FileQueue.h"
#include "boost/shared_ptr.hpp"
#include "size_assert.h"

extern "C" {
/* Builds the character info of a gadget type and loads a gadget model (see GadgetUtil.h). */
boost::shared_ptr<GadgetCharInfo> fn_8015CD90(int arg0, int arg1);
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
}

/* A speed (name inferred). As a call it is not a constant expression, so the constants below are
 * stored by the static initializer, as in retail (as in BDHologram.cpp). */
inline float Units(float units) {
    return units;
}

/* How fast the backdrop rises, and how far above its place it may rise (names inferred). */
// lbl_805F0118: rise speed
static float lbl_805F0118 = Units(100.0f);
// lbl_805F011C: rise limit
static float lbl_805F011C = Units(400.0f);

class BackDrop : public Gadget {
  public:
    BackDrop(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~BackDrop();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void fn_8026B544(UnkPlacement_800C9CD0 *owner);

    /* Copies the owner's placement (name inferred). */
    void fn_8026B430(UnkPlacement_800C9CD0 *owner);
    /* Places the model at the character info's place (name inferred). */
    void fn_8026B3B0();

    static const char *lbl_805EA858;

    /* Member names are inferred. */
    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ boost::shared_ptr<GadgetModelInfo> m_model;
};
SIZE_ASSERT(BackDrop, 0x40);

const char *BackDrop::lbl_805EA858 = "BackDrop";

BackDrop::BackDrop(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = lbl_805EA858;
    m_chara = fn_8015CD90(0x6A, 4);
    fn_8026B430(owner);
    m_model = fn_8015F800(1, "BACKDROP.BIN");
    m_model->fn_80162A68(0, 0);
}

BackDrop::~BackDrop() {}

extern "C" void fn_8026B59C(void) {
    fn_8006B474("BACKDROP.BIN", 1);
}

extern "C" void fn_8026B598(void) {}

void BackDrop::fn_8026B544(UnkPlacement_800C9CD0 *owner) {
    new BackDrop(fn_801EB304(fn_8001C4F8(), 11), owner);
}

void BackDrop::vf_0x10(float dt) {
    m_chara->m_position.y += lbl_805F0118 * dt;

    Vec3f position;
    fn_800C9F14(m_owner, &position);
    if (m_chara->m_position.y - position.y > lbl_805F011C) {
        m_chara->m_position.y = position.y;
    }
    fn_8026B3B0();
    m_model->fn_80162FB0(dt);
}

void BackDrop::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    fn_8026B430(owner);
    fn_8026B3B0();
    m_model->fn_80162EF4();
}

void BackDrop::fn_8026B430(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
}

void BackDrop::fn_8026B3B0() {
    Mtx34f matrix;

    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    fn_8040B884(&matrix, m_chara->m_rotation.x);
    fn_8040B80C(&matrix, m_chara->m_rotation.z);
    m_model->fn_801633DC(&matrix);
}

GadgetClassDesc lbl_8054C790 = {
    "BACKDROP", fn_8026B59C, fn_8026B598, BackDrop::fn_8026B544, 0, 0, 0x189C, 1, 0, 10, 0,
};
