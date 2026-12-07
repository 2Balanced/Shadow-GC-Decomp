/* Vibration::ManagerUnit (class name from the RTTI of its shared_ptr control block; declared in
 * Game/VibrationManagerUnit.h) and its implementation (class name unknown): the vibration of one
 * pad. The unit keeps the requests playing on its pad in a list sorted by request, sums their
 * strengths every frame (a request made at a position is weaker the further away the pad's
 * player is) and drives the pad's Vibration::ServerGC with the sum. File name from the class; all
 * other names are inferred. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
#define MSL_LIST_ACCESSORS
#define MSL_LIST_VIBRATION
#define MSL_FUNCTIONAL_BINDERS
#define MSL_ALGORITHM_UPPER_BOUND
#define MSL_ITERATOR_DISPATCH
#define BOOST_SP_LESS
#include <iterator>
#include <functional>
#include <list>
#include <algorithm>

#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "Game/VibrationManagerUnit.h"
#include "Game/VibrationRequest.h"
#include "Game/VibrationServer.h"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

struct UnkCharaList_80074194;

/* Set while the game is paused (as in Game/CameraManagerUnit.cpp; meaning inferred). */
extern u8 lbl_805EE1DC;

extern "C" {
UnkCharaList_80074194 *fn_80074194(void);
/* A player's character (behaviour inferred). */
boost::weak_ptr<CharInfo> fn_800A8C54(UnkCharaList_80074194 *list, int player);
}

namespace Vibration {

/* A pad's requests and server (class name unknown; the implementation behind ManagerUnit). */
class UnkManagerUnitImpl_8034C85C {
  public:
    /* How strong a request at position is for a player at target (name inferred). */
    static float fn_8034D0D4(const Vec3f *position, const Vec3f *target);
    /* Whether a request has ended (name inferred). */
    static bool fn_8034D144(const boost::shared_ptr<Request> &request);

    UnkManagerUnitImpl_8034C85C(int pad);
    ~UnkManagerUnitImpl_8034C85C();
    void fn_8034CE84();
    void fn_8034CE10(boost::shared_ptr<Request> request);
    void fn_8034CCB8(boost::shared_ptr<Request> request);
    void fn_8034CC18();
    void fn_8034C91C(float dt, int mode);

    /* 0x00 */ s32 m_pad;
    /* 0x04 */ s32 m_player; /* the player the pad belongs to, or -1 */
    /* 0x08 */ std::list<boost::shared_ptr<Request> > m_requests;
    /* 0x14 */ Server *m_server;
};
SIZE_ASSERT(UnkManagerUnitImpl_8034C85C, 0x18);

/* Deletes the impl (name inferred; see checked_delete below). */
inline void DeleteImpl(UnkManagerUnitImpl_8034C85C *impl) {
    delete impl;
}

} // namespace Vibration

/* Retail keeps boost::checked_delete<UnkManagerUnitImpl_8034C85C> out of line and the destructor at its own
 * place; this specialization gives that under GC/2.7 (see docs/research-notes.md and
 * Game/EnergyCore.cpp). */
namespace boost {
template <> inline void checked_delete<Vibration::UnkManagerUnitImpl_8034C85C>(Vibration::UnkManagerUnitImpl_8034C85C *x) {
    Vibration::DeleteImpl(x);
}
} // namespace boost

/* The distances within which a request at a position is felt fully, and beyond which it is not
 * felt (names inferred). */
inline float Plain(float value) {
    return value;
}
// lbl_805F0DC0: full distance
static float lbl_805F0DC0 = Plain(50.0f);
// lbl_805F0DC4: no distance
static float lbl_805F0DC4 = Plain(250.0f);

namespace Vibration {

// fn_8034D144: is ended
bool UnkManagerUnitImpl_8034C85C::fn_8034D144(const boost::shared_ptr<Request> &request) {
    return !request->m_active;
}

// fn_8034D0D4: falloff
float UnkManagerUnitImpl_8034C85C::fn_8034D0D4(const Vec3f *position, const Vec3f *target) {
    Vec3f offset;
    fn_8040CD74(&offset, position, target);
    float distance = fn_8040CF50(&offset);
    if (distance > lbl_805F0DC4) {
        return 0.0f;
    }
    if (distance < lbl_805F0DC0) {
        return 1.0f;
    }
    return 1.0f - (distance - lbl_805F0DC0) / (lbl_805F0DC4 - lbl_805F0DC0);
}

UnkManagerUnitImpl_8034C85C::UnkManagerUnitImpl_8034C85C(int pad) : m_pad(pad), m_player(-1), m_server(0) {
    m_requests.clear();
    m_server = new ServerGC(pad);
}

UnkManagerUnitImpl_8034C85C::~UnkManagerUnitImpl_8034C85C() {
    m_requests.clear();
    if (m_server != 0) {
        delete m_server;
    }
    m_server = 0;
}

void UnkManagerUnitImpl_8034C85C::fn_8034CE84() {
    fn_8034CC18();
}

void UnkManagerUnitImpl_8034C85C::fn_8034CE10(boost::shared_ptr<Request> request) {
    std::list<boost::shared_ptr<Request> >::iterator position =
        std::upper_bound(m_requests.begin(), m_requests.end(), request);
    m_requests.insert(position, request);
}

void UnkManagerUnitImpl_8034C85C::fn_8034CCB8(boost::shared_ptr<Request> request) {
    m_requests.remove(request);
}

void UnkManagerUnitImpl_8034C85C::fn_8034CC18() {
    m_requests.clear();
    if (m_server != 0) {
        m_server->vf_0x14();
    }
}

void UnkManagerUnitImpl_8034C85C::fn_8034C91C(float dt, int mode) {
    float strength = 0.0f;
    float strength2 = strength;
    bool active = false;
    if (!lbl_805EE1DC && !m_requests.empty()) {
        bool hasChara = false;
        boost::shared_ptr<CharInfo> chara;
        if (mode == 1 && m_player != -1) {
            chara = fn_800A8C54(fn_80074194(), m_player).lock();
            if (chara.get() != 0) {
                hasChara = true;
            }
        }
        for (std::list<boost::shared_ptr<Request> >::iterator it = m_requests.begin(); it != m_requests.end();
             it++) {
            it->get()->fn_8034E0A8(dt);
            if (it->get()->m_hasPosition == 1) {
                if (hasChara) {
                    float falloff = fn_8034D0D4(&((RequestWithPos *)it->get())->m_position, &chara->m_position);
                    strength += falloff * it->get()->m_strength;
                    strength2 += falloff * it->get()->m_strength2;
                } else {
                    (*it)->End();
                }
            } else {
                strength += it->get()->m_strength;
                strength2 += it->get()->m_strength2;
            }
            active = true;
        }
        m_requests.remove_if(fn_8034D144);
    }
    if (m_server != 0) {
        if (active) {
            m_server->fn_8034F01C(strength, strength2);
        } else {
            m_server->vf_0x14();
        }
        m_server->vf_0x0C(dt);
    }
}

ManagerUnit::ManagerUnit(int pad) : m_impl(new UnkManagerUnitImpl_8034C85C(pad)) {}

ManagerUnit::~ManagerUnit() {}

void ManagerUnit::fn_8034C7EC() {
    m_impl->fn_8034CE84();
}

void ManagerUnit::fn_8034C7C8(float dt, int mode) {
    m_impl->fn_8034C91C(dt, mode);
}

void ManagerUnit::fn_8034C7BC(int player) {
    m_impl->m_player = player;
}

void ManagerUnit::fn_8034C774(boost::shared_ptr<Request> request) {
    m_impl->fn_8034CE10(request);
}

void ManagerUnit::fn_8034C72C(boost::shared_ptr<Request> request) {
    m_impl->fn_8034CCB8(request);
}

void ManagerUnit::fn_8034C708() {
    m_impl->fn_8034CC18();
}

} // namespace Vibration
