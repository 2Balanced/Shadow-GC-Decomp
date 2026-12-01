/* A one-function unit between AdvSelectMode and ElecCircuitExit: it returns a RenderWare frame's
 * world (LTM) matrix converted to the game's matrix type. Nothing in .rodata, .data or the small
 * data sections belongs to it. Its callers are model classes elsewhere (DiablonPartsModelBase,
 * EnemyShield, WeaponModel, UnkMotion_8022F058), all through the C name fn_802C8068, so it keeps
 * that name. No RTTI names the file; its name is this project's own. */
#include "Game/MathTypes.h"

struct RwFrame;
struct RwMatrix;

extern "C" {
RwMatrix *RwFrameGetLTM(RwFrame *frame);
/* A RenderWare matrix as the game's matrix (see ClumpFrameEffects.cpp). */
Mtx34f fn_800635A4(const RwMatrix *matrix);

Mtx34f fn_802C8068(RwFrame *frame) {
    RwMatrix *ltm = RwFrameGetLTM(frame);
    return fn_800635A4(ltm);
}
}
