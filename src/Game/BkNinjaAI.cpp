/* BkNinja::BkNinjaAI (class name from RTTI): the Black Arms ninja's AI (Game/BkNinja.h). Once the
 * target is in its area the ninja turns to it and throws its weapon ShootCount times (GunAttack),
 * then vanishes and reappears at a random point near the target (MoveDisappear). With AppearType
 * 2 or 3 it waits by warping between its two points (WaitWarp) until the target comes, and then
 * appears at home (AppearHome). File name inferred from the class. Names marked "(name inferred)"
 * are not original. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
/* See EnemyBaseAI (Game/EnemyAI.h). */
#define ENEMY_BASE_AI_STATES

#include "Game/BkNinja.h"
#include "Game/EnemyAIState.h"
#include "Game/MathTypes.h"

/* MSL's std::fabs for floats, which the game calls out of line (as in BkSoldier.cpp). */
namespace std {
float fabs(float x);
}

extern float lbl_805FAD38; /* pi */

extern "C" {
/* The enemies' shared helpers (behaviour inferred). */
void fn_8019A954(Enemy *enemy, u16 sound, int arg);
/* The yaw that faces the AI's target (behaviour inferred; Game/EnemyBaseAI.cpp). */
float fn_8019F6D4(UnkAITarget_8019F65C *target);
}

/* Degrees to radians (name inferred; as in BalloonGenerator.cpp). */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

namespace BkNinja {

/* The ninja's states (class names from RTTI; vtables 0x80555C74 to 0x80555CF8). */
class EnemyAIState_BkNinjaAI_GunAttack : public TEnemyAIState {
  public:
    EnemyAIState_BkNinjaAI_GunAttack();
    virtual ~EnemyAIState_BkNinjaAI_GunAttack() {}
    virtual void vf_0x0C(EnemyBaseAI *ai);
    virtual void vf_0x10();
    virtual void vf_0x14();
    virtual void vf_0x18();

    /* 0x4 */ BkNinjaAI *m_ai;
};

class EnemyAIState_BkNinjaAI_MoveDisappear : public TEnemyAIState {
  public:
    EnemyAIState_BkNinjaAI_MoveDisappear();
    virtual ~EnemyAIState_BkNinjaAI_MoveDisappear() {}
    virtual void vf_0x0C(EnemyBaseAI *ai);
    virtual void vf_0x10();
    virtual void vf_0x14();
    virtual void vf_0x18();

    /* 0x4 */ BkNinjaAI *m_ai;
};

class EnemyAIState_BkNinjaAI_AppearHome : public TEnemyAIState {
  public:
    EnemyAIState_BkNinjaAI_AppearHome();
    virtual ~EnemyAIState_BkNinjaAI_AppearHome() {}
    virtual void vf_0x0C(EnemyBaseAI *ai);
    virtual void vf_0x10();
    virtual void vf_0x14();
    virtual void vf_0x18();

    /* 0x4 */ BkNinjaAI *m_ai;
};

class EnemyAIState_BkNinjaAI_WaitWarp : public TEnemyAIState {
  public:
    EnemyAIState_BkNinjaAI_WaitWarp();
    virtual ~EnemyAIState_BkNinjaAI_WaitWarp() {}
    virtual void vf_0x0C(EnemyBaseAI *ai);
    virtual void vf_0x10();
    virtual void vf_0x14();
    virtual void vf_0x18();

    /* 0x4 */ BkNinjaAI *m_ai;
};

/* The states' objects (names inferred). They are inline, and the AI switches to them through
 * EnemyBaseAI::ChangeState, so they are called out of line (see Game/EnemyAI.h). */
// fn_802AEE94: get wait warp state
static inline TEnemyAIState *fn_802AEE94() {
    static EnemyAIState_BkNinjaAI_WaitWarp s_state;
    return &s_state;
}

static inline TEnemyAIState *fn_802AEAE8() {
    static EnemyAIState_BkNinjaAI_AppearHome s_state;
    return &s_state;
}

// fn_802AE208: get move disappear state
static inline TEnemyAIState *fn_802AE208() {
    static EnemyAIState_BkNinjaAI_MoveDisappear s_state;
    return &s_state;
}

static inline TEnemyAIState *fn_802AECC4() {
    static EnemyAIState_BkNinjaAI_GunAttack s_state;
    return &s_state;
}

EnemyAIState_BkNinjaAI_WaitWarp::EnemyAIState_BkNinjaAI_WaitWarp() : m_ai(0) {}

void EnemyAIState_BkNinjaAI_WaitWarp::vf_0x0C(EnemyBaseAI *ai) {
    BkNinjaAI *owner = dynamic_cast<BkNinjaAI *>(ai);
    if (owner != 0) {
        m_ai = owner;
    }
}

EnemyAIState_BkNinjaAI_AppearHome::EnemyAIState_BkNinjaAI_AppearHome() : m_ai(0) {}

void EnemyAIState_BkNinjaAI_AppearHome::vf_0x0C(EnemyBaseAI *ai) {
    BkNinjaAI *owner = dynamic_cast<BkNinjaAI *>(ai);
    if (owner != 0) {
        m_ai = owner;
    }
}

EnemyAIState_BkNinjaAI_MoveDisappear::EnemyAIState_BkNinjaAI_MoveDisappear() : m_ai(0) {}

void EnemyAIState_BkNinjaAI_MoveDisappear::vf_0x0C(EnemyBaseAI *ai) {
    BkNinjaAI *owner = dynamic_cast<BkNinjaAI *>(ai);
    if (owner != 0) {
        m_ai = owner;
    }
}

EnemyAIState_BkNinjaAI_GunAttack::EnemyAIState_BkNinjaAI_GunAttack() : m_ai(0) {}

void EnemyAIState_BkNinjaAI_GunAttack::vf_0x0C(EnemyBaseAI *ai) {
    BkNinjaAI *owner = dynamic_cast<BkNinjaAI *>(ai);
    if (owner != 0) {
        m_ai = owner;
    }
}

BkNinjaAI::BkNinjaAI() {
    m_body = dynamic_cast<BkNinja *>(m_enemy->m_disp);
}

BkNinjaAI::~BkNinjaAI() {}

void BkNinjaAI::vfAI_0x38() {
    switch (m_body->m_params.AppearType) {
    case 1:
        fn_8019F944(&m_stateMachine, fn_8019BC58());
        break;
    case 2:
    case 3:
        ChangeState(fn_802AEE94());
        break;
    case 0:
        fn_8019F944(&m_stateMachine, fn_8019BC58());
        break;
    default:
        fn_8019F944(&m_stateMachine, fn_8019BC58());
        break;
    }
}

void BkNinjaAI::vfAI_0x3C() {
    switch (m_body->m_params.AppearType) {
    case 1:
        fn_8019F944(&m_stateMachine, GetWaitState());
        break;
    case 2:
    case 3:
        ChangeState(fn_802AEE94());
        break;
    case 0:
        fn_8019F944(&m_stateMachine, GetWaitState());
        break;
    default:
        fn_8019F944(&m_stateMachine, GetWaitState());
        break;
    }
}

void BkNinjaAI::vfAI_0x48() {
    ChangeState(fn_802AECC4());
}

void EnemyAIState_BkNinjaAI_WaitWarp::vf_0x10() {
    m_ai->m_body->m_hidden = 1;
    m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_body->fn_802AC9A4(), true);
    fn_800091D0(m_ai->m_enemy->fn_8017C690(), &(const Vec3f &)m_ai->m_body->fn_802AD810());
    m_ai->m_enemy->GetRotation()->y = m_ai->m_body->fn_802AD7B4();
    m_ai->m_body->fn_802AC2F8();
    m_ai->SetTimer(1.0f);
    m_ai->m_step = 0;
}

void EnemyAIState_BkNinjaAI_WaitWarp::vf_0x14() {
    m_ai->m_enemy->m_disp->vfDisp_0x3C(false);
    switch (m_ai->m_step) {
    case 0:
        m_ai->m_enemy->m_disp->vfDisp_0x50();
        m_ai->m_step++;
    case 1:
        if (m_ai->IsTimeUp()) {
            if (m_ai->m_body->fn_802AEB94() > 0.0f) {
                m_ai->SetTimer(m_ai->m_body->fn_802AEB94());
                m_ai->m_step = 2;
            } else {
                m_ai->m_step = 100;
            }
            m_ai->m_body->fn_802AC368();
        }
        break;
    case 2:
        if (m_ai->IsTimeUp()) {
            m_ai->SetTimer(0.5f);
            m_ai->m_body->fn_802AC2F8();
            m_ai->m_step = 3;
        }
        break;
    case 3:
        if (m_ai->IsTimeUp()) {
            m_ai->SetTimer(m_ai->m_body->fn_802AD798());
            m_ai->m_step = 4;
        }
        break;
    case 4: {
        void *key = m_ai->vfCtrl_0x10();
        if (m_ai->m_enemy->field_0xA8.fn_801A68C0(key)) {
            m_ai->ChangeState(fn_802AEAE8());
        } else if (m_ai->IsTimeUp()) {
            m_ai->m_body->fn_802AD778();
            m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_body->fn_802AC9A4(), true);
            fn_800091D0(m_ai->m_enemy->fn_8017C690(), &(const Vec3f &)m_ai->m_body->fn_802AD810());
            m_ai->m_enemy->GetRotation()->y = m_ai->m_body->fn_802AD7B4();
            m_ai->SetTimer(1.0f);
            m_ai->m_step = 0;
        }
        break;
    }
    case 100:
        break;
    }
}

void EnemyAIState_BkNinjaAI_WaitWarp::vf_0x18() {
    m_ai->m_body->m_hidden = 0;
    m_ai->m_body->fn_802AC368();
}

void EnemyAIState_BkNinjaAI_MoveDisappear::vf_0x10() {
    m_ai->m_body->m_hidden = 1;
    m_ai->SetTimer(1.0f);
    m_ai->m_step = 0;
    m_ai->m_body->fn_802AC2F8();
}

void EnemyAIState_BkNinjaAI_MoveDisappear::vf_0x14() {
    switch (m_ai->m_step) {
    case 0:
        if (m_ai->IsTimeUp()) {
            fn_800091D0(m_ai->m_enemy->fn_8017C690(),
                        reinterpret_cast<const Vec3f *>(&(const Fn8040CopyVector3 &)m_ai->m_body->fn_802AD404(
                            static_cast<const Vec3f *>(m_ai->vfCtrl_0x10()), 100.0f)));
            m_ai->m_enemy->GetRotation()->y = fn_8019F6D4(&m_ai->m_target);
            m_ai->SetTimer(1.0f);
            m_ai->m_step++;
        }
        break;
    case 1:
        m_ai->m_enemy->m_disp->vfDisp_0x50();
        m_ai->m_step++;
    case 2:
        if (m_ai->IsTimeUp()) {
            m_ai->vfAI_0x48();
        }
        break;
    }
}

void EnemyAIState_BkNinjaAI_MoveDisappear::vf_0x18() {
    m_ai->m_body->m_hidden = 0;
    m_ai->m_body->fn_802AC368();
}

void EnemyAIState_BkNinjaAI_AppearHome::vf_0x10() {
    m_ai->m_enemy->m_status->vfStat_0x20(1, true);
    AssignVector(m_ai->m_enemy->fn_8017C690(), &m_ai->m_enemy->field_0x48);
    *m_ai->m_enemy->GetRotation() = *m_ai->m_enemy->fn_80183EAC();
    m_ai->m_enemy->GetRotation()->y = fn_8019F6D4(&m_ai->m_target);
    m_ai->SetTimer(1.0f);
    m_ai->m_body->fn_802AC2F8();
    m_ai->m_step = 0;
}

void EnemyAIState_BkNinjaAI_AppearHome::vf_0x14() {
    m_ai->m_enemy->m_disp->vfDisp_0x3C(false);
    switch (m_ai->m_step) {
    case 0:
        m_ai->m_enemy->m_disp->vfDisp_0x50();
        m_ai->m_step++;
    case 1:
        if (m_ai->IsTimeUp()) {
            m_ai->m_enemy->m_status->vfStat_0x20(1, true);
            m_ai->m_body->fn_802AC368();
            m_ai->m_step++;
        }
        break;
    case 2:
        if (m_ai->m_enemy->m_status->vfStat_0x28()) {
            void *key = m_ai->vfCtrl_0x10();
            if (!m_ai->m_enemy->field_0xA8.fn_801A68C0(key)) {
                m_ai->vfAI_0x3C();
            } else {
                m_ai->vfAI_0x48();
            }
        }
        break;
    }
}

void EnemyAIState_BkNinjaAI_AppearHome::vf_0x18() {}

void EnemyAIState_BkNinjaAI_GunAttack::vf_0x10() {
    m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_enemy->m_para->vfPara_0x4C(), true);
    m_ai->SetTimer(1.0f);
    m_ai->m_step = 0;
    m_ai->m_shots = 0;
}

void EnemyAIState_BkNinjaAI_GunAttack::vf_0x14() {
    switch (m_ai->m_step) {
    case 0:
        m_ai->m_enemy->m_disp->vfDisp_0x3C(false);
        if (fn_8019F53C(&m_ai->m_turn, (const Vec3f *)fn_8019F65C(&m_ai->m_target)) ||
            m_ai->IsTimeUp()) {
            m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_enemy->m_para->vfPara_0x58(), true);
            m_ai->m_enemy->m_disp->vfDisp_0x3C(true);
            fn_8019A954(m_ai->m_enemy, 0x606A, 1);
            m_ai->m_step++;
        }
        break;
    case 1:
        if (m_ai->m_enemy->m_status->vfStat_0x2C()) {
            void *key = m_ai->vfCtrl_0x10();
            if (!m_ai->m_enemy->field_0xA8.fn_801A68C0(key)) {
                m_ai->vfAI_0x3C();
            } else if (++m_ai->m_shots >= m_ai->m_body->GetShootCount()) {
                m_ai->ChangeState(fn_802AE208());
            } else if (std::fabs(fn_8019F698(&m_ai->m_target)) > fn_8000AB90(10.0f)) {
                m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_enemy->m_para->vfPara_0x4C(), true);
                m_ai->m_enemy->m_disp->vfDisp_0x3C(false);
                m_ai->SetTimer(1.0f);
                m_ai->m_step = 0;
            } else {
                m_ai->m_enemy->m_status->vfStat_0x20(m_ai->m_enemy->m_para->vfPara_0x58(), true);
                m_ai->m_enemy->m_disp->vfDisp_0x3C(true);
                fn_8019A954(m_ai->m_enemy, 0x606A, 1);
            }
        }
        break;
    }
}

void EnemyAIState_BkNinjaAI_GunAttack::vf_0x18() {
    m_ai->m_enemy->m_disp->vfDisp_0x3C(true);
}

} // namespace BkNinja
