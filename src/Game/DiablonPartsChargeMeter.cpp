/* Boss::Diablon::Parts::ChargeMeter (class name from RTTI): one of the two meters on the Diablon
 * boss's body (a part with a model), which shows the boss's charge level (Diablon field 0xD0)
 * with an effect for each level. File name inferred from the class. Names marked "(name
 * inferred)" are not original. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
#include "Effect/System/EffectElement.h"
#include "Game/Diablon.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Effect::System::EffectElement;

extern "C" {
/* Starts effect id of the boss's effect set following matrix (see Game/DiablonPartsBeam.cpp). */
boost::weak_ptr<EffectElement> fn_802DC998(u32 effects, const Mtx34f *matrix, int id);
}

namespace Boss {
namespace Diablon {
namespace Parts {

/* The effects of each charge level, the models, and both by side (names inferred). */
// lbl_80501D38: left effects
static const s32 lbl_80501D38[6] = {0x1D, 0x2B, 0x2C, 0x2D, 0x2E, 0x2F};
// lbl_80501D50: right effects
static const s32 lbl_80501D50[6] = {0x1B, 0x26, 0x27, 0x28, 0x29, 0x2A};
// lbl_80501D68: left model
static const ModelDesc lbl_80501D68 = {5, -1, 0, 0, 0, 0};
// lbl_80501D80: right model
static const ModelDesc lbl_80501D80 = {6, -1, 0, 0, 0, 0};

struct ChargeMeterSide {
    const ModelDesc *m_model;
    const s32 *m_effects;
};

static ChargeMeterSide lbl_80558B28[2] = {
    {&lbl_80501D68, lbl_80501D38},
    {&lbl_80501D80, lbl_80501D50},
};

class ChargeMeter : public ModelBase {
  public:
    ChargeMeter(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, int side,
                const Mtx34f *node);
    virtual ~ChargeMeter();
    virtual void Tick(float dt);

    // fn_802D80A0: instantiate left
    static PartsBase *fn_802D80A0(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                      const Mtx34f *node);
    // fn_802D8044: instantiate right
    static PartsBase *fn_802D8044(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                       const Mtx34f *node);

    /* 0x28 */ const s32 *m_effects;
    /* 0x2C */ s32 m_level;
    /* 0x30 */ boost::weak_ptr<EffectElement> m_effect;
};
SIZE_ASSERT(ChargeMeter, 0x38);

ChargeMeter::ChargeMeter(PartsBase *parent, const boost::shared_ptr<Diablon> &owner, int side,
                         const Mtx34f *node)
    : ModelBase(parent, "ChargeMeter", owner, lbl_80558B28[side].m_model, node) {
    m_level = -1;
    m_effects = lbl_80558B28[side].m_effects;
}

ChargeMeter::~ChargeMeter() {
    if (!m_effect.expired()) {
        m_effect.lock()->Retire();
    }
}

void ChargeMeter::Tick(float dt) {
    ModelBase::Tick(dt);
    if (m_level != m_owner->field_0xD0) {
        m_level = m_owner->field_0xD0;
        if (!m_effect.expired()) {
            m_effect.lock()->Kill();
            m_effect.reset();
        }
        const Mtx34f *node = fn_802DA7E8();
        m_effect = fn_802DC998(m_owner->field_0x6C, node, m_effects[m_level]);
    }
}

PartsBase *ChargeMeter::fn_802D80A0(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                        const Mtx34f *node) {
    return new ChargeMeter(parent, owner, 0, node);
}

PartsBase *ChargeMeter::fn_802D8044(PartsBase *parent, const boost::shared_ptr<Diablon> &owner,
                                         const Mtx34f *node) {
    return new ChargeMeter(parent, owner, 1, node);
}

} // namespace Parts
} // namespace Diablon
} // namespace Boss
