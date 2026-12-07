/* The effects that follow the frames of stage clumps (class, struct and file names unknown; all
 * names are inferred). Attaching a clump walks its frames and starts an effect at every frame whose
 * id is in s_frameEffects; the effect follows a matrix of its own that Tick copies from the
 * frame's LTM each frame. Up to 128 effects are kept; Clear stops them all. The manager is an empty
 * singleton (its getter is 0x8016F990); everything it keeps is static. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). */
#include "Effect/System/EffectElement.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using Effect::System::EffectElement;

/* The RenderWare types used here, declared locally (as in HeavyDog0410CtrlUnit.cpp). */
extern "C" {
typedef struct RwObject {
    u8 type;
    u8 subKind;
    u8 flags;
    u8 privateFlags;
    void *parent;
} RwObject;

typedef struct RwFrame RwFrame;
typedef struct RwMatrix RwMatrix;

typedef struct RpClump {
    /* 0x00 */ RwObject object; /* the parent is the clump's frame */
} RpClump;

typedef RwFrame *(*RwFrameCallBack)(RwFrame *frame, void *data);

RwMatrix *RwFrameGetLTM(RwFrame *frame);
/* RwFrameForAllChildren (behaviour inferred). */
RwFrame *fn_8048752C(RwFrame *frame, RwFrameCallBack callback, void *data);
/* The id of a frame (behaviour inferred). */
s32 fn_8044758C(RwFrame *frame);

/* A RenderWare matrix as the game's matrix (behaviour inferred). */
Mtx34f fn_800635A4(const RwMatrix *matrix);
/* Starts an effect that follows matrix (see EggLastMechSlotSwitch.cpp). */
boost::weak_ptr<EffectElement> fn_801D2C28(int arg0, void *matrix, int id, void *arg3);
}

/* Passes a returned matrix on by address (as in DevilDoomCtrlUnit.cpp). */
inline const Mtx34f &RefM(const Mtx34f &matrix) {
    return matrix;
}

/* The frame ids that get an effect, and the effect each gets. */
struct UnkFrameEffect {
    /* 0x0 */ s32 m_frameId;
    /* 0x4 */ s32 m_kind;
    /* 0x8 */ s32 m_effect;
};

// lbl_8050D888: frame effects
static const UnkFrameEffect lbl_8050D888[3] = {
    {25000, 0, 0x22},
    {25001, 0, 0x1B},
    {25002, 0, 0x1F},
};

/* An effect and the frame matrix it follows. */
struct UnkFrameEffectEntry_80328570 {
    /* 0x0 */ boost::weak_ptr<EffectElement> m_effect;
    /* 0x8 */ RwMatrix *m_ltm;
    /* 0xC */ Mtx34f *m_matrix;
};

// lbl_80584F5C: entries
static UnkFrameEffectEntry_80328570 lbl_80584F5C[128];

/* The number of effects the last Attach started. */
static s32 lbl_805F0B50;

class UnkFrameEffects_803284B4 {
  public:
    UnkFrameEffects_803284B4();
    void fn_80328474();
    void fn_80328494();
    void fn_80328384();
    s32 fn_80328344(RpClump *clump);
    void fn_80328290();

    static RwFrame *fn_803281B0(RwFrame *frame, void *data);
    static bool fn_803280E8(const boost::weak_ptr<EffectElement> &effect, RwMatrix *ltm, Mtx34f *matrix);
};

UnkFrameEffects_803284B4::UnkFrameEffects_803284B4() {
    for (int i = 0; i < 128; i++) {
        lbl_80584F5C[i].m_matrix = 0;
    }
}

void UnkFrameEffects_803284B4::fn_80328494() {
    fn_80328384();
}

void UnkFrameEffects_803284B4::fn_80328474() {
    fn_80328384();
}

void UnkFrameEffects_803284B4::fn_80328384() {
    for (int i = 0; i < 128; i++) {
        boost::shared_ptr<EffectElement> effect(lbl_80584F5C[i].m_effect.lock());
        if (effect) {
            effect->Stop();
            effect->Kill();
            effect->Retire();
        }
        lbl_80584F5C[i].m_effect.reset();
        if (lbl_80584F5C[i].m_matrix != 0) {
            delete lbl_80584F5C[i].m_matrix;
            lbl_80584F5C[i].m_matrix = 0;
        }
    }
}

s32 UnkFrameEffects_803284B4::fn_80328344(RpClump *clump) {
    lbl_805F0B50 = 0;
    fn_8048752C((RwFrame *)clump->object.parent, fn_803281B0, 0);
    return lbl_805F0B50;
}

void UnkFrameEffects_803284B4::fn_80328290() {
    for (int i = 0; i < 128; i++) {
        boost::shared_ptr<EffectElement> effect(lbl_80584F5C[i].m_effect.lock());
        if (effect && lbl_80584F5C[i].m_matrix != 0 && lbl_80584F5C[i].m_ltm != 0) {
            fn_8040C148(lbl_80584F5C[i].m_matrix, &RefM(fn_800635A4(lbl_80584F5C[i].m_ltm)));
        }
    }
}

// fn_803281B0: attach frame
RwFrame *UnkFrameEffects_803284B4::fn_803281B0(RwFrame *frame, void *data) {
    Mtx34f *matrix;
    const UnkFrameEffect *entry;
    for (u32 i = 0; i < 3; i++) {
        /* The first id read is dropped; the assignment in the test gives retail's registers. */
        fn_8044758C(frame);
        if ((entry = &lbl_8050D888[i])->m_frameId == fn_8044758C(frame)) {
            RwMatrix *ltm = RwFrameGetLTM(frame);
            matrix = new Mtx34f;
            fn_8040C148(matrix, &RefM(fn_800635A4(ltm)));
            fn_803280E8(fn_801D2C28(entry->m_kind, matrix, entry->m_effect, 0), ltm, matrix);
            lbl_805F0B50++;
        }
    }
    return frame;
}

bool UnkFrameEffects_803284B4::fn_803280E8(const boost::weak_ptr<EffectElement> &effect, RwMatrix *ltm,
                                   Mtx34f *matrix) {
    for (int i = 0; i < 128; i++) {
        boost::shared_ptr<EffectElement> current(lbl_80584F5C[i].m_effect.lock());
        if (!current) {
            lbl_80584F5C[i].m_effect = effect;
            lbl_80584F5C[i].m_ltm = ltm;
            lbl_80584F5C[i].m_matrix = matrix;
            return true;
        }
    }
    return false;
}
