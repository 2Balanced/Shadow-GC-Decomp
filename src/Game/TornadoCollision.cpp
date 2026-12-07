/* TornadoCollision (class name from RTTI): the TORNADO_COLLI gadget, a task (not a Gadget) with a
 * sphere collider of the "Radius" parameter. Every player that touches the collider, unless the
 * player is in state 0x14, is handed to the TORNADO gadget whose number equals this gadget's
 * number (found through the character list, where each tornado registers a TornadoCharInfo). It
 * re-reads its parameters when the owner reports a change and finishes when the owner goes away.
 * File name from the class. Names marked "(name inferred)" are not original. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first). */
#define BOOST_SP_STATIC_POINTER_CAST
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/Gadget.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetClassDesc.h"
#include "Game/Player.h"
#include "Game/Task.h"
#include "Game/Tornado.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using SonicteamUSA::System::CharaColli::CharaColliBase;

/* A node of a collider's contact list (see BlockChange.cpp). */
struct UnkColliContactNode_800587A0;

/* An iterator over a contact list (see BirdBase.cpp). */
struct UnkColliContactIter_8001EDFC {
    UnkColliContactIter_8001EDFC(UnkColliContactNode_800587A0 *node) : m_node(node) {}

    UnkColliContactNode_800587A0 *m_node;
};

/* An entry of the character list: a character and the next one of its kind (see CommonBomb.cpp). */
struct UnkCharEntry_801DD004 {
    /* 0x0 */ boost::weak_ptr<CharInfo> m_info;
    /* 0x8 */ UnkCharEntry_801DD004 *m_next;
    /* 0xC */ UnkCharEntry_801DD004 *m_prev;
};

/* The character list (see CommonBomb.cpp). */
class UnkCharManager_800DDF20;

extern "C" {
/* The owner's state (see BlockChange.cpp). */
bool fn_800C9D0C(UnkPlacement_800C9CD0 *owner);
bool fn_800C9D14(UnkPlacement_800C9CD0 *owner);
void fn_800C9CF8(UnkPlacement_800C9CD0 *owner);
bool fn_800C9A64(UnkPlacement_800C9CD0 *owner);
bool fn_800C996C(UnkPlacement_800C9CD0 *owner);
void fn_800C9CD0(UnkPlacement_800C9CD0 *owner, Task *task);
void fn_800C9BE8(UnkPlacement_800C9CD0 *owner);

/* The collider manager, a sphere collider, and the character info of a collider (see
 * BlockChange.cpp). */
void *fn_80021B08(void);
boost::shared_ptr<CharaColliBase> fn_800C7EA8(void *manager, const Vec3f *position,
                                              u32 flags, int arg3, int arg4,
                                              const boost::weak_ptr<CharInfo> &owner,
                                              const Vec3f *offset, float radius);
boost::weak_ptr<CharInfo> fn_800C4568(void *manager,
                                      const boost::weak_ptr<CharaColliBase> &collider);

/* The contact list (see BlockChange.cpp). */
UnkColliContactNode_800587A0 *fn_8001EE04(UnkColliContacts_8001EE04 *contacts);
UnkColliContactNode_800587A0 *fn_8001EDEC(UnkColliContacts_8001EE04 *contacts);
UnkColliContactIter_8001EDFC fn_80027374(UnkColliContactIter_8001EDFC *it, int);
boost::weak_ptr<CharaColliBase> fn_800587A0(UnkColliContactNode_800587A0 *node);

/* The character list, and its characters of a kind (see CommonBomb.cpp). */
UnkCharManager_800DDF20 *fn_800DDF20(void);
UnkCharEntry_801DD004 *fn_801DCB14(UnkCharManager_800DDF20 *manager, int kind);

/* Whether bit is set in a player's state bits (see BossSonicExecuter.cpp). */
bool fn_8006CD78(u32 *bits, int bit);
}

/* The empty character info (see BlockChange.cpp). */
extern boost::shared_ptr<CharInfo> lbl_805EE698;

class TornadoCollision : public Task {
  public:
    TornadoCollision(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~TornadoCollision();
    virtual void Tick(float dt);

    /* Creates the gadget under task layer 11 (name inferred). */
    static void fn_800DF8C4(UnkPlacement_800C9CD0 *owner);

    /* Method names are inferred. */
    /* Hands every player touching the collider to the tornado. */
    void fn_800DF614(float dt);
    /* Hands info to the tornado of this gadget's number; whether one took it. */
    bool fn_800DF4E8(boost::shared_ptr<CharInfo> info);

    static const char *lbl_805E50F0;

    /* Member names are inferred; the radius's from the parameter table. */
    /* 0x28 */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x2C */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0x34 */ float m_radius;
    /* 0x38 */ Vec3f m_position;
    /* 0x44 */ u8 m_number; /* the number of the tornado it feeds */
};
SIZE_ASSERT(TornadoCollision, 0x48);

const char *TornadoCollision::lbl_805E50F0 = "TornadoCollision";

TornadoCollision::TornadoCollision(Task *parent, UnkPlacement_800C9CD0 *owner) : Task(parent) {
    m_name = lbl_805E50F0;
    if (owner != 0) {
        m_owner = owner;
        fn_800C9CD0(m_owner, this);
        fn_800C9F14(m_owner, &m_position);
        fn_800C9DBC(m_owner, &m_radius, 4);
        fn_800C9E60(m_owner, &m_number);
        m_collider = fn_800C7EA8(fn_80021B08(), &m_position, 0x40100, 10, 0, lbl_805EE698,
                                 &lbl_805E07A0, m_radius);
    }
}

TornadoCollision::~TornadoCollision() {
    if (m_owner != 0) {
        fn_800C9BE8(m_owner);
        m_owner = 0;
    }
}

extern "C" void fn_800DF91C(void) {}

extern "C" void fn_800DF918(void) {}

void TornadoCollision::fn_800DF8C4(UnkPlacement_800C9CD0 *owner) {
    new TornadoCollision(fn_801EB304(fn_8001C4F8(), 11), owner);
}

void TornadoCollision::Tick(float dt) {
    if (m_owner != 0) {
        if (fn_800C9D0C(m_owner) && fn_800C9D14(m_owner)) {
            fn_800C9F14(m_owner, &m_position);
            fn_800C9DBC(m_owner, &m_radius, 4);
            fn_800C9E60(m_owner, &m_number);
            if (m_collider.get() != 0) {
                m_collider->vf_0x3C(reinterpret_cast<CharInfo *>(&m_position));
                m_collider->vf_0x48(m_radius, 0.0f, 0.0f, -2);
            }
            fn_800C9CF8(m_owner);
        }
        if (fn_800C9A64(m_owner)) {
            m_flags |= 1;
            return;
        }
        if (fn_800C996C(m_owner)) {
            m_flags |= 1;
            return;
        }
    }
    fn_800DF614(dt);
}

void TornadoCollision::fn_800DF614(float dt) {
    UnkColliContacts_8001EE04 *contacts;
    if (m_collider.get() != 0) {
        contacts = reinterpret_cast<UnkColliContacts_8001EE04 *>(
            reinterpret_cast<u8 *>(m_collider.get()) + 0xC);
        if (contacts != 0) {
            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts));
                 it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
                boost::shared_ptr<CharInfo> target =
                    fn_800C4568(fn_80021B08(), fn_800587A0(it.m_node)).lock();
                if (target.get() != 0 && (target->field_0x5C == 1 || target->field_0x5C == 2) &&
                    target->fn_802380AC() == 1) {
                    if (target->fn_802380AC() == 1) {
                        boost::shared_ptr<Player::Player> player =
                            boost::static_pointer_cast<Player::Player>(target);
                        if (fn_8006CD78(player->m_stateBits, 0x14)) {
                            continue;
                        }
                    }
                    fn_800DF4E8(target);
                }
            }
        }
    }
}

bool TornadoCollision::fn_800DF4E8(boost::shared_ptr<CharInfo> info) {
    UnkCharEntry_801DD004 *entry = fn_801DCB14(fn_800DDF20(), 0x2A);
    while (entry != 0) {
        boost::shared_ptr<TornadoCharInfo> tornado =
            boost::static_pointer_cast<TornadoCharInfo>(entry->m_info.lock());
        if (tornado.get() != 0) {
            if (tornado->fn_800DF2C0(m_number, info)) {
                return true;
            }
        }
        entry = entry->m_next;
    }
    return false;
}

static GadgetParamDesc lbl_80523F00[] = {
    {4, "Radius", 0, 0, 0, 50.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80523F50 = {
    "TORNADO_COLLI", fn_800DF91C, fn_800DF918, TornadoCollision::fn_800DF8C4, 0, 0, 0x835, 1, 0, 20,
    lbl_80523F00,
};
