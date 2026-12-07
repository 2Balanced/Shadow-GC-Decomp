/* The Chao CSD library's scene observers (the unit after Game/csdmScenePlayMode.cpp; its file name
 * is not known): what a scene observer does when it goes away. The class and member names are
 * inferred (see Game/CsdScene.h).
 *
 * Code generation follows Game/csdmScene.cpp: deferred inlining, so the functions are defined in
 * the reverse of their address order. CSD_SCENE_OBSERVER makes the observer's OnEnd and OnStart
 * this unit's functions, and CSD_PTRLIST_ITERATOR_COPY gives UnkCPtrList_80365094's iterator the copy
 * constructor the game calls out of line here. */
#define CSD_OBJECT_LAYER
#define CSD_SCENE_OBSERVER
#define CSD_PTRLIST_ITERATOR_COPY
#include "Game/CsdScene.h"

#pragma pool_data off
#pragma auto_inline off

namespace Chao {
namespace CSD {

/* Stops observing every scene it observes. */
UnkCSceneObserver_80365018::~UnkCSceneObserver_80365018() {
    UnkCPtrList_80365094<CScene>::iterator it;
    for (it = m_subjects.begin(); it != m_subjects.end();) {
        (*it++)->fn_80365958(this);
    }
}

void UnkCSceneObserver_80365018::OnStart(CScene *scene) {}

void UnkCSceneObserver_80365018::OnEnd(CScene *scene) {}

} // namespace CSD
} // namespace Chao
