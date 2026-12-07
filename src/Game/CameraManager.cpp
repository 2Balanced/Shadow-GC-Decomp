/* The camera manager (class name unknown; UnkCameraManager_80009548, the function-local static
 * behind fn_80009548): the camera factory and the camera unit of each of the two screens. The
 * unit holds the manager's constructor and destructor and the routines other units call by
 * address: a screen's camera unit (fn_8000D0F0), the frame update, the start of the units with a
 * factory, the shakes, and the setters of a screen's current camera mode; and the game's first
 * copies of std::bad_alloc, the screen accessor fn_8000DCC0 and the setters of a placement's eye
 * and point looked at. It is split from CameraFactory before it at the end of that unit's tree
 * code, and from CameraMode after it by the padding at the end of its .data. File name inferred
 * from the class's role; other names are inferred. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 43. What held it since wave 38 was one crossed pair of shared_ptr control
 * blocks: retail has CameraShake's checked_deleter guard byte first in .sbss (0x805EDFB4, then
 * CameraManagerUnit's at 0x805EDFB8) but CameraManagerUnit's dispose/get_deleter, deleter type name
 * and __RTTI__ record first, which is the order GC/2.7 gives when CameraShake's shared_ptr
 * constructor is instantiated first: MakeShake is an ordinary function (an inline one is
 * instantiated only when it is generated, after fn_8000D1E0), see there. The two control blocks'
 * destructors inline the base destructor, defined inline below the includes (wave 42 had it in
 * the boost header). std::exception's what() is inline again (no MSL_EXCEPTION_WHAT_OUT_OF_LINE):
 * its local vtable is what makes that class's RTTI name come ahead of std::bad_alloc's in .rodata,
 * as in retail; our weak copies of that vtable and of what(), and of the base's vtable and
 * destructor, fold into the game's (0x8051C4A4, 0x8000A198, 0x8051C45C, 0x80009500) and the
 * "exception" string is dropped with them, so the link is byte-identical although objdiff shows
 * them in .data and .rodata. Retail also has an unused function first (stripped), whose instances
 * the vector's begin and end and fn_8000D0F0 are (probes/Game_CameraManager_W42*.py, _W43.py). */
#define BOOST_SP_EXTERN_BASE_DESTRUCTOR
#define MSL_NEW_INLINE_BAD_ALLOC
#define MSL_VECTOR_AT
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_VECTOR_DESTROY_ALL_FIRST
#define MSL_VECTOR_MIDDLE
#define MSL_LIST_ACCESSORS
#include <new>
#include <vector>

#include "Game/CameraShake.h"
#include "Game/CameraModeUser.h"
#include "Game/CameraManagerUnit.h"
#include "Game/CameraState.h"
#include "Game/MathTypes.h"
#include "Game/ScreenHolder.h"
#include "boost/shared_ptr.hpp"

/* The control blocks' base destructor: declared out of line by BOOST_SP_EXTERN_BASE_DESTRUCTOR
 * and defined inline here, so that the two control blocks' destructors inline it as retail's do
 * (its weak copy and vtable fold into the game's at 0x80009500 and 0x8051C45C). */
namespace boost {
namespace detail {
inline sp_counted_base::~sp_counted_base() {}
} // namespace detail
} // namespace boost

using SonicteamUSA::System::Camera::CameraFactory;
using SonicteamUSA::System::Camera::CameraManagerUnit;
using SonicteamUSA::System::Camera::CameraMode;
using SonicteamUSA::System::Camera::CameraShake;

typedef boost::shared_ptr<CameraManagerUnit> UnitPtr;

/* The shake's reset (boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out
 * of line; boost 1.32's body here goes through a helper the game also has out of line). */
// fn_8000D598: reset shake
inline void fn_8000D598(boost::shared_ptr<CameraShake> &shake) {
    boost::shared_ptr<CameraShake>().swap(shake);
}

namespace boost {
template <> inline void shared_ptr<CameraShake>::reset() {
    fn_8000D598(*this);
}
} // namespace boost

/* What fn_80009548 returns (a function-local static of Game/CameraModeStop.cpp). */
class UnkCameraManager_80009548 {
  public:
    UnkCameraManager_80009548();
    ~UnkCameraManager_80009548();

    /* 0x0 */ CameraFactory *m_factory;
    /* 0x4 */ std::vector<UnitPtr> m_units; /* one per screen */
};
SIZE_ASSERT(UnkCameraManager_80009548, 0x10);

typedef UnkCameraManager_80009548 CameraManager;
typedef UnkCameraState_8000AA70 CameraState;

extern "C" {
void *__register_global_object(void *object, void *destructor, void *record);
/* The screen (Game/ScreenHolder.h): its constructor and destructor. */
void *__ct__24UnkScreenHolder_8000DCC0Fv(void *object);
void __dt__24UnkScreenHolder_8000DCC0Fv(void *object, int flags);
/* A shake of a kind (Game/CameraShake.cpp). */
boost::shared_ptr<CameraShake> fn_8000EDD0(int kind, float strength);
/* Placement setters (Game/CameraState.cpp, Game/CameraAdjust.cpp). */
void fn_8000A3F0(CameraState *state, float value);
void fn_8000AF60(CameraState *state, const UnkVec2f_8000A9E8 *window);
}

/* The screen accessor's statics: the pointer ends the unit's .sbss, behind the instance pointers of
 * three other units' accessors (defined at the end of the file). */
extern UnkScreenHolder_8000DCC0 *lbl_805EDFC8;
// lbl_805EDFB0: screen guard
static s8 lbl_805EDFB0;
// lbl_8056EE50: screen record
static u32 lbl_8056EE50[3];
static u32 lbl_8056EE5C[0x6C / 4];

/* The placement of a mode. */
// fn_8000DA1C: mode state
inline CameraState *fn_8000DA1C(const boost::shared_ptr<CameraMode> &mode) {
    return reinterpret_cast<CameraState *>(mode.get());
}

inline CameraState *Placement(CameraMode *mode) {
    return reinterpret_cast<CameraState *>(mode);
}

// fn_8000DAB0: set fov
inline void fn_8000DAB0(CameraMode *mode, float fov) {
    Placement(mode)->m_fov = fov;
}


/* The camera unit of a screen. */
extern "C" inline UnitPtr fn_8000D0F0(CameraManager *manager, int index) {
    return manager->m_units.at(index);
}

/* An empty inline function: calling it keeps the caller out of line (deferred inlining is one
 * level deep). */
inline void fn_800A82E8() {}

/* The game's screen (a function-local static). */
extern "C" inline UnkScreenHolder_8000DCC0 *fn_8000DCC0(void) {
    if (lbl_805EDFC8 == 0) {
        if (!lbl_805EDFB0) {
            __register_global_object(__ct__24UnkScreenHolder_8000DCC0Fv(lbl_8056EE5C),
                                     (void *)__dt__24UnkScreenHolder_8000DCC0Fv, lbl_8056EE50);
            lbl_805EDFB0 = 1;
        }
        lbl_805EDFC8 = reinterpret_cast<UnkScreenHolder_8000DCC0 *>(lbl_8056EE5C);
    }
    fn_800A82E8();
    return lbl_805EDFC8;
}

UnkCameraManager_80009548::UnkCameraManager_80009548() : m_factory(0) {
    m_units.clear();
    m_units.reserve(2);
    fn_8000DCC0()->fn_80271DB0();
}

UnkCameraManager_80009548::~UnkCameraManager_80009548() {
    if (m_factory != 0) {
        delete m_factory;
        m_factory = 0;
    }
}

/* A placement's eye and point looked at (the point looked at, then the eye, kept). */
extern "C" void fn_8000DB78(CameraState *state, const Vec3f *eye) {
    fn_8000A5D4(reinterpret_cast<CameraMode *>(state), eye, &state->m_target);
}

extern "C" void fn_8000DB50(CameraState *state, const Vec3f *target) {
    fn_8000A5D4(reinterpret_cast<CameraMode *>(state), &state->m_eye, target);
}

/* Sets the eye and the point looked at of a screen's current mode. */
extern "C" void fn_8000DAB8(CameraManager *manager, const Vec3f *eye, const Vec3f *target, int index) {
    boost::shared_ptr<CameraMode> mode(fn_8000D0F0(manager, index)->fn_802709D8());
    if (mode) {
        fn_8000A5D4(reinterpret_cast<CameraMode *>(fn_8000DA1C(mode)), eye, target);
    }
}

/* Sets the field of view of a screen's current mode. */
extern "C" void fn_8000DA24(CameraManager *manager, int index, float fov) {
    boost::shared_ptr<CameraMode> mode(fn_8000D0F0(manager, index)->fn_802709D8());
    if (mode.get() != 0) {
        fn_8000DAB0(mode.get(), fov);
    }
}

/* Resets the view window of a screen's current mode. */
extern "C" void fn_8000D988(CameraManager *manager, int index, float value) {
    boost::shared_ptr<CameraMode> mode(fn_8000D0F0(manager, index)->fn_802709D8());
    if (mode) {
        fn_8000A3F0(fn_8000DA1C(mode), value);
    }
}

extern "C" void fn_8000D968(CameraState *state, const UnkVec2f_8000A9E8 *window) {
    fn_8000AF60(state, window);
}

/* Starts a shake of a kind on a screen's camera. */
extern "C" void fn_8000D8EC(CameraManager *manager, int kind, int index, float strength) {
    fn_8000D0F0(manager, index)->m_shake = fn_8000EDD0(kind, strength);
}

/* A shake from its values (0x8000D728). An ordinary function, not an inline one: its use of the
 * shared_ptr<CameraShake> constructor is then instantiated when it is read, ahead of
 * fn_8000D1E0's use of the CameraManagerUnit one, which numbers CameraShake's checked_deleter
 * temporary and control block first, as retail's .sbss, dispose order and .sdata records show
 * (wave 43, probes/Game_CameraManager_W43.py). It is still emitted behind fn_8000D664. */
// fn_8000D728: make shake
boost::shared_ptr<CameraShake> fn_8000D728(float duration, float amplitude, float frequency) {
    return boost::shared_ptr<CameraShake>(new CameraShake(duration, amplitude, frequency));
}

/* Starts a shake on a screen's camera. */
extern "C" void fn_8000D664(CameraManager *manager, int index, float duration, float amplitude,
                            float frequency) {
    fn_8000D0F0(manager, index)->m_shake = fn_8000D728(duration, amplitude, frequency);
}

/* Stops a screen's shake. */
extern "C" void fn_8000D534(CameraManager *manager, int index) {
    fn_8000D0F0(manager, index)->m_shake.reset();
}

/* Turns a screen's camera on. */
extern "C" inline void fn_8000D270(CameraManager *manager, int index) {
    fn_8000D0F0(manager, index)->field_0x0 = 1;
}

/* Makes the camera units with the factory, once. */
extern "C" void fn_8000D1E0(CameraManager *manager, CameraFactory *factory) {
    if (manager->m_factory == 0) {
        manager->m_factory = factory;
        for (u32 i = 0; i < 2; i++) {
            UnitPtr unit(new CameraManagerUnit(i));
            manager->m_units.push_back(unit);
        }
        fn_8000D270(manager, 0);
    }
}

/* The frame update of the cameras that are on. */
extern "C" void fn_8000D170(CameraManager *manager, float dt) {
    for (UnitPtr *it = manager->m_units.begin(); it != manager->m_units.end(); it++) {
        if ((*it)->field_0x0) {
            (*it)->fn_80270618(dt);
        }
    }
}

/* Not called anywhere: the linker strips it from the game. Retail emits the vector's begin and end
 * and fn_8000D0F0 before the frame update, where the instances of a function defined here would go
 * (inferred). */
void UnusedUpdate_8000D094(CameraManager *manager, float dt) {
    fn_8000D0F0(manager, 0);
    for (UnitPtr *it = manager->m_units.begin(); it != manager->m_units.end(); it++) {
    }
}

#include <vector_impl>

/* The end of the unit's .sbss (0x805EDFBC..0x805EDFD0): the instance pointers of the objects that
 * Game/TBlockManage.cpp, Game/LandManager.cpp and Game/TMovieManager.cpp create on first use, then
 * the screen accessor's (above). The link keeps this unit's copies; here they are defined in their
 * place, after the guards (wave 51). Names unknown. */
void *lbl_805EDFBC;
void *lbl_805EDFC0;
void *lbl_805EDFC4;
UnkScreenHolder_8000DCC0 *lbl_805EDFC8;
