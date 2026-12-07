/* PJSCamera::PJSCameraFactory (class name and base from RTTI; Game/PJSCameraFactory.h): the game's
 * camera factory, which registers the game's camera modes (mode kinds -1 to 14) and adjusts
 * (types -1 to 4). File name from the class; other names are inferred. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). The unit's .rodata is
 * reached through one base and so kept whole. */
#define MSL_LIST_ACCESSORS
#include <list>

/* The unreferenced constant block of the original headers before the CharaColliBase names (as in
 * Gong.cpp; the bytes are reproduced). */
// lbl_804CF480: zeros
static const float lbl_804CF480[7] = {0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f};
#include "Game/CharaColliBaseCharInfo.h"

#include "Game/PJSCameraFactory.h"
#include "Game/CameraManagerUnit.h"
#include "Game/CameraModeFixEye.h"
#include "Game/CameraModeFixEye2.h"
#include "Game/CameraModeFixLook.h"
#include "Game/CameraModeFixLook2.h"
#include "Game/CameraModeFixLookChar.h"
#include "Game/CameraModeFree.h"
#include "Game/CameraModeGeneral.h"
#include "Game/CameraModeLookFront.h"
#include "Game/CameraModeSetCamEdit.h"
#include "Game/CameraModeSetEditor.h"
#include "Game/CameraModeTestPlayer.h"
#include "Game/CameraModeTestPlayerNoRot.h"
#include "Game/PJSCameraAdjust.h"
#include "Game/PJSCameraTargetInfo.h"
#include "size_assert.h"

using PJSCamera::PJSCameraFactory;
using SonicteamUSA::System::Camera::CameraMode;
using SonicteamUSA::System::Camera::CameraTargetInfo;

PJSCameraFactory::PJSCameraFactory() {
    fn_8000B904(-1, "Null", 0, 0);
    fn_8000B904(0, "Command", 0, 0);
    fn_8000B904(1, "Free", PJSCamera::CameraModeFree::fn_801C188C, 0);
    fn_8000B904(2, "TestPlayer", PJSCamera::CameraModeTestPlayer::fn_801C6070, 0);
    fn_8000B904(3, "TestPlayerNoRot", PJSCamera::CameraModeTestPlayerNoRot::fn_801C64B4, 0);
    fn_8000B904(5, "SetEditor", PJSCamera::CameraModeSetEditor::fn_801C5D58, 0);
    fn_8000B904(6, "SetCamEdit", PJSCamera::CameraModeSetCamEdit::fn_801C55DC, 0);
    fn_8000B904(7, "FixEye", PJSCamera::CameraModeFixEye::fn_801C0AE8, 2);
    fn_8000B904(8, "FixLook", PJSCamera::CameraModeFixLook::fn_801C0FE8, 0);
    fn_8000B904(10, "General", PJSCamera::CameraModeGeneral::fn_801C200C, 0);
    fn_8000B904(11, "LookFront", PJSCamera::CameraModeLookFront::fn_801C4D68, 0);
    fn_8000B904(12, "FixEye2", PJSCamera::CameraModeFixEye2::fn_801C0CA4, 3);
    fn_8000B904(13, "FixLook2", PJSCamera::CameraModeFixLook2::fn_801C1330, 1);
    fn_8000B904(14, "FixLookChar", PJSCamera::CameraModeFixLookChar::fn_801FA718, 0);
    fn_8000B76C(-1, "Void", 0);
    fn_8000B76C(0, "None", 0);
    fn_8000B76C(1, "LinerWorld", PJSCamera::AdjustLinerWorld::fn_801CFB30);
    fn_8000B76C(2, "LinerLocal", PJSCamera::AdjustLinerLocal::fn_801CF758);
    fn_8000B76C(3, "OnlyAov", PJSCamera::AdjustOnlyAov::fn_801CFCD4);
    fn_8000B76C(4, "CosRot", PJSCamera::AdjustCosRot::fn_80358BD0);
}

PJSCameraFactory::~PJSCameraFactory() {}

// fn_801D03FC: create target
CameraTargetInfo *PJSCameraFactory::fn_801D03FC() {
    return new PJSCamera::PJSCameraTargetInfo();
}
