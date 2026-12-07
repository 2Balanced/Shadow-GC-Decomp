/* The manager of the game's top-level systems (class name unknown; fn_801E2128 in
 * Game/GameSystem.cpp returns it) and the singletons of the game's common systems. The manager keeps
 * the id of the system to start next (1 WaitInitialize, 4 Advertise, 5 StageSequence::Manager) and
 * creates it. The start-up function (fn_801E59C4) creates every singleton once, by calling the
 * functions that return them; this unit holds eighteen of those functions, each making its object on
 * first use, and the destructors of the objects they register for destruction. No RTTI names this
 * unit; the file is named after the manager. Names marked "(name inferred)" are not original.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined first).
 *
 * The singletons are function-local statics in effect (guard, destructor record, object and the
 * pointer the function returns). They are written out as file statics so that .bss and .sbss keep
 * retail's order: the destructor records first, then the objects. GC/2.7 places each record next to
 * its object (see Game/ResourceOneFile.cpp). Most instance pointers are defined in the units that
 * use them first. */
#define MSL_VECTOR_MIDDLE
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_MEMORY_DESTROY_OUTLINE
#define MSL_MULTIMAP_TREE
#include <dolphin/types.h>
#include "size_assert.h"
#include <boost/shared_ptr.hpp>
#include <boost/weak_ptr.hpp>
#include <map>
#include <string>
#include <vector>
#include <set>

#include "Game/FogTable.h"
#include "Game/PjsCsd.h"
#include "Game/VehicleCarResource.h"

class CharInfo;
class UnkHintTarget_801FB180;

namespace AdvReal {
class AdvBase;
} // namespace AdvReal

namespace Effect {
namespace System {
class EffectElement;
} // namespace System
} // namespace Effect

namespace Chao {
namespace CSD {
class UnkCProject_8003E808;
} // namespace CSD
} // namespace Chao

/* The manager of the systems (see Game/GameSystem.cpp): the id of the system to start next. */
class UnkSystemManager_801E2128 {
  public:
    /* 0x0 */ s32 m_next;
    /* 0x4 */ u32 field_0x4;
};
SIZE_ASSERT(UnkSystemManager_801E2128, 0x8);

/* The systems the manager creates (Game/WaitInitialize.cpp, Game/Advertise.cpp,
 * Game/StageSequenceManager.cpp; layouts reduced to their sizes). Their constructors register them
 * as the current system. */
class WaitInitialize {
  public:
    WaitInitialize();

    /* 0x0 */ u8 field_0x0[0x8];
};

class Advertise {
  public:
    Advertise();

    /* 0x0 */ u8 field_0x0[0xC];
};

namespace StageSequence {
class Manager {
  public:
    Manager();

    /* 0x0 */ u8 field_0x0[0x10];
};
} // namespace StageSequence

/* The front-end managers (see Game/AdvFolder.cpp and Game/AdvPhaseManager.h): what the hints are
 * shown through, and the phase manager. */
class UnkManager_801E5D48 {
  public:
    ~UnkManager_801E5D48();

    /* 0x0 */ boost::shared_ptr<UnkHintTarget_801FB180> m_target;
    /* 0x8 */ u32 field_0x8;
};
SIZE_ASSERT(UnkManager_801E5D48, 0xC);

class UnkManager_801E5E00 {
  public:
    ~UnkManager_801E5E00();

    /* 0x00 */ s32 m_request;
    /* 0x04 */ s32 m_current;
    /* 0x08 */ boost::shared_ptr<AdvReal::AdvBase> m_phase;
};
SIZE_ASSERT(UnkManager_801E5E00, 0x10);

/* The CSD project cache (see Game/AdvCsdCache.cpp). */
struct UnkCsdCacheEntry_801E5F0C {
    /* 0x0 */ std::string m_name;
    /* 0xC */ Chao::CSD::UnkCProject_8003E808 *m_project;
};
SIZE_ASSERT(UnkCsdCacheEntry_801E5F0C, 0x10);

/* The vector's destructor is specialized for the entries so that it comes out where retail has it:
 * GC/2.7 emits the template's own definition after the tree members of <map_impl>, retail before
 * them. The body is the template's. */
namespace std {
template <>
__vec_base<UnkCsdCacheEntry_801E5F0C, allocator<UnkCsdCacheEntry_801E5F0C> >::~__vec_base();
} // namespace std

class UnkCsdCache_801E5F0C {
  public:
    ~UnkCsdCache_801E5F0C();

    /* 0x0 */ std::vector<UnkCsdCacheEntry_801E5F0C> m_entries;
};
SIZE_ASSERT(UnkCsdCache_801E5F0C, 0xC);

/* The light colliders' shared state (see Game/LightColli.cpp). */
#include "Game/LightColliState.h"

/* The electric panels' tables (see Game/ElecPanel.h). */
#include "Game/ElecPanel.h"

/* The stage title (class name unknown; see Game/StageTitleTask.cpp). */
class UnkObject_801E67EC {
  public:
    ~UnkObject_801E67EC();

    /* 0x00 */ TPjsCsd m_csd;
    /* 0x54 */ u32 field_0x54[2];
};
SIZE_ASSERT(UnkObject_801E67EC, 0x5C);

/* The instance pointer of a class made on first use (name invented; see
 * Game/NpcControlSonicType.cpp). */
template <class T> struct Instance {
    static T *s_instance;
};

class UnkPair_800A26E0;

/* The objects whose constructors (and destructors) other units define, reduced to their sizes. */
struct UnkObject4_801E5C8C {
    /* 0x0 */ u32 field_0x0[2];
};

struct UnkObject14_801E6488 {
    /* 0x00 */ u32 field_0x0[0x30 / 4];
};

struct UnkObject18_801E68A4 {
    /* 0x0 */ u8 field_0x0;
};

struct UnkReset_801DDE9C {
    /* 0x0 */ u8 field_0x0;
};

extern "C" {
void *__register_global_object(void *object, void *destructor, void *record);
/* Clears the frame's state (behaviour inferred, see Game/NowLoading.cpp). */
void fn_802BEB90(void);

/* The constructors and destructors of the singletons' objects. */
void *__ct__26UnkCardCtrlHolder_801E5B80Fv(void *object);
void *__ct__16UnkPair_800A26E0Fv(void *object);
void __dt__16UnkPair_800A26E0Fv(void *object, short flag);
void *fn_800C18AC(void *object);
void *__ct__21UnkBgmPlayer_801E5CA8Fv(void *object);
void *__ct__18UnkHolder_801E5CF8Fv(void *object);
void *__ct__19UnkManager_801E5D48Fv(void *object);
void __dt__19UnkManager_801E5D48Fv(void *object, short flag);
void *__ct__19UnkManager_801E5E00Fv(void *object);
void __dt__19UnkManager_801E5E00Fv(void *object, short flag);
void *__ct__20UnkCsdCache_801E5F0CFv(void *object);
void __dt__20UnkCsdCache_801E5F0CFv(void *object, short flag);
void *__ct__21UnkBuildDate_801E4700Fv(void *object);
void *fn_801E29CC(void *object);
void *__ct__17UnkReset_801DDE9CFv(void *object);
void *__ct__27UnkElecPanelTables_801E6114Fv(void *object);
void __dt__27UnkElecPanelTables_801E6114Fv(void *object, short flag);
void *fn_8001C5C8(void *object);
void *__ct__27UnkLightColliState_801E6500Fv(void *object);
void __dt__27UnkLightColliState_801E6500Fv(void *object, short flag);
void *__ct__18UnkObject_801E67ECFv(void *object);
void __dt__18UnkObject_801E67ECFv(void *object, short flag);

/* The other singletons the start-up function creates. */
void *fn_80074194(void);
void *fn_8006F754(void);
void *fn_800522A8(void);
void *fn_8006D6A8(void);
void *fn_800C9B84(void);
void *fn_800122D4(void);
void *fn_80028B30(void);
void *fn_8001FD38(void);
void *fn_800264A8(void);
void *fn_8001FB68(void);
void *fn_80020054(void);
void *fn_80117578(void);
void *fn_80170D8C(void);
void *fn_800289B0(void);
void *fn_80013BC4(void);
void *fn_802E05A8(void);
void *fn_80020D40(void);
void *fn_8001B494(void);
void *fn_800218E4(void);
void *fn_80014534(void);
void *fn_80044254(void);
void *fn_800371D8(void);
void *fn_80045AD0(void);
void *fn_80045A00(void);
void *fn_80014B90(void);
void *fn_8003A840(void);
void *fn_8004B13C(void);
void *fn_80009548(void);
void *fn_8000DCC0(void);
void *fn_800144C8(void);
void *fn_80170234(void);
void *fn_8003F8D4(void);
void *fn_801702E4(void);
void *fn_8009978C(void);
void *fn_800DDF20(void);
void *fn_801E2844(void);
void *fn_800CBAA4(void);
void *fn_80051734(void);
void *fn_80046178(void);
void *fn_800BB74C(void);
void *fn_801E2128(void);
void *fn_80060058(void);
void *fn_8001C4F8(void);
void *fn_801D3CC8(void);
void *fn_80053164(void);
void *fn_800D51EC(void);
void *fn_80099954(void);
void *fn_80021B08(void);
void *fn_800A31F0(void);
void *fn_80119178(void);
void *fn_80117514(void);
void *fn_80074470(void);
void *fn_800B74B4(void);
void *fn_80079808(void);
void *fn_80178678(void);
void *fn_801723E0(void);
void *fn_801D3140(void);
void *fn_8016F990(void);
void *fn_8009B6A0(void);
void *fn_801E265C(void);
}

void *fn_8005A91C();
void *fn_80109D64();
void *fn_8012D064();
void *fn_80130B2C();
void *fn_8010A458();

/* The instance pointers other units define. */
class UnkCardCtrlHolder_801E5B80; /* its instance pointer is defined in Game/Npc.cpp */
extern void *lbl_805EE6A8;
extern void *lbl_805EFA00;
extern void *lbl_805EF9E8;
extern void *lbl_805EF2C0;
extern void *lbl_805EE130;
extern void *lbl_805EE02C;
extern void *lbl_805EF208;
extern void *lbl_805EF314;
extern void *lbl_805EE624;

/* The destructor records, then the objects (.bss). */
// lbl_80583918: stage title record
static u32 lbl_80583918[3];
// lbl_80583924: light colli state record
static u32 lbl_80583924[3];
// lbl_80583930: elec panel tables record
static u32 lbl_80583930[3];
// lbl_8058393C: csd cache record
static u32 lbl_8058393C[3];
// lbl_80583948: phase manager record
static u32 lbl_80583948[3];
// lbl_80583954: manager 801 e 5 d 48 record
static u32 lbl_80583954[3];
// lbl_80583960: pair record
static u32 lbl_80583960[3];
// lbl_8058396C: stage title
static u32 lbl_8058396C[0x5C / 4];
// lbl_805839C8: light colli state
static u32 lbl_805839C8[0x40 / 4];
// lbl_80583A08: object 801 e 64 a 8
static u32 lbl_80583A08[0xC / 4];
// lbl_80583A14: object 801 e 6488
static UnkObject14_801E6488 lbl_80583A14;
// lbl_80583A44: elec panel tables
static u32 lbl_80583A44[0x30 / 4];
// lbl_80583A74: object 801 e 606 c
static u32 lbl_80583A74[0xC / 4];
// lbl_80583A80: build date
static u32 lbl_80583A80[0x40 / 4];
// lbl_80583AC0: csd cache
static u32 lbl_80583AC0[0xC / 4];
// lbl_80583ACC: phase manager
static u32 lbl_80583ACC[0x10 / 4];
// lbl_80583ADC: manager 801 e 5 d 48
static u32 lbl_80583ADC[0xC / 4];
// lbl_80583AE8: object 801 e 5 c 34
static u32 lbl_80583AE8[0x10 / 4];

/* The guards, the small objects and this unit's instance pointers (.sbss). */
// lbl_805EFA08: object 801 e 68 a 4
static UnkObject18_801E68A4 lbl_805EFA08;
// lbl_805EFA09: stage title initialized
static s8 lbl_805EFA09;
// lbl_805EFA0A: light colli state initialized
static s8 lbl_805EFA0A;
// lbl_805EFA0B: object 801 e 64 a 8 initialized
static s8 lbl_805EFA0B;
// lbl_805EFA0C: elec panel tables initialized
static s8 lbl_805EFA0C;
// lbl_805EFA0D: reset initialized
static s8 lbl_805EFA0D;
// lbl_805EFA10: reset
static UnkReset_801DDE9C lbl_805EFA10;
// lbl_805EFA11: object 801 e 606 c initialized
static s8 lbl_805EFA11;
// lbl_805EFA12: build date initialized
static s8 lbl_805EFA12;
// lbl_805EFA13: csd cache initialized
static s8 lbl_805EFA13;
// lbl_805EFA14: phase manager initialized
static s8 lbl_805EFA14;
// lbl_805EFA15: manager 801 e 5 d 48 initialized
static s8 lbl_805EFA15;
// lbl_805EFA16: holder initialized
static s8 lbl_805EFA16;
// lbl_805EFA18: holder
static u32 lbl_805EFA18;
// lbl_805EFA1C: bgm player initialized
static s8 lbl_805EFA1C;
// lbl_805EFA20: bgm player
static u32 lbl_805EFA20;
// lbl_805EFA24: object 801 e 5 c 8 c
static UnkObject4_801E5C8C lbl_805EFA24;
// lbl_805EFA2C: object 801 e 5 c 34 initialized
static s8 lbl_805EFA2C;
// lbl_805EFA2D: pair initialized
static s8 lbl_805EFA2D;
// lbl_805EFA30: pair
static u32 lbl_805EFA30[2];
// lbl_805EFA38: card ctrl holder initialized
static s8 lbl_805EFA38;
// lbl_805EFA3C: card ctrl holder
static u32 lbl_805EFA3C[2];
// lbl_805EFA44: object 801 e 5 c 8 c instance
static UnkObject4_801E5C8C *lbl_805EFA44;
// lbl_805EFA48: bgm player instance
static void *lbl_805EFA48;
// lbl_805EFA4C: holder instance
static void *lbl_805EFA4C;
// lbl_805EFA50: manager 801 e 5 d 48 instance
static UnkManager_801E5D48 *lbl_805EFA50;
// lbl_805EFA54: phase manager instance
static UnkManager_801E5E00 *lbl_805EFA54;
// lbl_805EFA58: csd cache instance
static UnkCsdCache_801E5F0C *lbl_805EFA58;
// lbl_805EFA5C: elec panel tables instance
static UnkElecPanelTables_801E6114 *lbl_805EFA5C;

namespace std {
template <>
__vec_base<UnkCsdCacheEntry_801E5F0C, allocator<UnkCsdCacheEntry_801E5F0C> >::~__vec_base() {
    destroy_all();
    if (data_ != 0) {
        cap_.first().deallocate(data(), cap_.second());
    }
}
} // namespace std

extern "C" {

void *fn_801E68A4(void) {
    if (lbl_805EE624 == 0) {
        lbl_805EE624 = &lbl_805EFA08;
    }
    return lbl_805EE624;
}

}

UnkObject_801E67EC::~UnkObject_801E67EC() {}

/* The stage title. */
extern "C" void *fn_801E67EC(void) {
    if (lbl_805EF314 == 0) {
        if (!lbl_805EFA09) {
            __register_global_object(__ct__18UnkObject_801E67ECFv(lbl_8058396C),
                                     __dt__18UnkObject_801E67ECFv, lbl_80583918);
            lbl_805EFA09 = 1;
        }
        lbl_805EF314 = lbl_8058396C;
    }
    return lbl_805EF314;
}

UnkLightColliState_801E6500::~UnkLightColliState_801E6500() {}

extern "C" {

/* The light colliders' shared state. */
UnkLightColliState_801E6500 *fn_801E6500(void) {
    if (lbl_805EF208 == 0) {
        if (!lbl_805EFA0A) {
            __register_global_object(__ct__27UnkLightColliState_801E6500Fv(lbl_805839C8),
                                     __dt__27UnkLightColliState_801E6500Fv,
                                     lbl_80583924);
            lbl_805EFA0A = 1;
        }
        lbl_805EF208 = lbl_805839C8;
    }
    return reinterpret_cast<UnkLightColliState_801E6500 *>(lbl_805EF208);
}

void *fn_801E64A8(void) {
    if (lbl_805EE02C == 0) {
        if (!lbl_805EFA0B) {
            fn_8001C5C8(lbl_80583A08);
            lbl_805EFA0B = 1;
        }
        lbl_805EE02C = lbl_80583A08;
    }
    return lbl_805EE02C;
}

void *fn_801E6488(void) {
    if (lbl_805EE130 == 0) {
        lbl_805EE130 = &lbl_80583A14;
    }
    return lbl_805EE130;
}

}

UnkElecPanelTables_801E6114::~UnkElecPanelTables_801E6114() {}

/* The electric panels' tables. */
extern "C" UnkElecPanelTables_801E6114 *fn_801E6114(void) {
    if (lbl_805EFA5C == 0) {
        if (!lbl_805EFA0C) {
            __register_global_object(__ct__27UnkElecPanelTables_801E6114Fv(lbl_80583A44),
                                     __dt__27UnkElecPanelTables_801E6114Fv,
                                     lbl_80583930);
            lbl_805EFA0C = 1;
        }
        lbl_805EFA5C =
            reinterpret_cast<UnkElecPanelTables_801E6114 *>(lbl_80583A44);
    }
    return lbl_805EFA5C;
}

extern "C" {

void *fn_801E60C4(void) {
    if (lbl_805EF2C0 == 0) {
        if (!lbl_805EFA0D) {
            __ct__17UnkReset_801DDE9CFv(&lbl_805EFA10);
            lbl_805EFA0D = 1;
        }
        lbl_805EF2C0 = &lbl_805EFA10;
    }
    return lbl_805EF2C0;
}

void *fn_801E606C(void) {
    if (lbl_805EF9E8 == 0) {
        if (!lbl_805EFA11) {
            fn_801E29CC(lbl_80583A74);
            lbl_805EFA11 = 1;
        }
        lbl_805EF9E8 = lbl_80583A74;
    }
    return lbl_805EF9E8;
}

/* The build date. */
void *fn_801E6014(void) {
    if (lbl_805EFA00 == 0) {
        if (!lbl_805EFA12) {
            __ct__21UnkBuildDate_801E4700Fv(lbl_80583A80);
            lbl_805EFA12 = 1;
        }
        lbl_805EFA00 = lbl_80583A80;
    }
    return lbl_805EFA00;
}

}

UnkCsdCache_801E5F0C::~UnkCsdCache_801E5F0C() {}

/* The CSD project cache. */
extern "C" UnkCsdCache_801E5F0C *fn_801E5F0C(void) {
    if (lbl_805EFA58 == 0) {
        if (!lbl_805EFA13) {
            __register_global_object(__ct__20UnkCsdCache_801E5F0CFv(lbl_80583AC0),
                                     __dt__20UnkCsdCache_801E5F0CFv, lbl_8058393C);
            lbl_805EFA13 = 1;
        }
        lbl_805EFA58 = reinterpret_cast<UnkCsdCache_801E5F0C *>(lbl_80583AC0);
    }
    return lbl_805EFA58;
}

UnkManager_801E5E00::~UnkManager_801E5E00() {}

/* The front-end phase manager. */
extern "C" UnkManager_801E5E00 *fn_801E5E00(void) {
    if (lbl_805EFA54 == 0) {
        if (!lbl_805EFA14) {
            __register_global_object(__ct__19UnkManager_801E5E00Fv(lbl_80583ACC),
                                     __dt__19UnkManager_801E5E00Fv, lbl_80583948);
            lbl_805EFA14 = 1;
        }
        lbl_805EFA54 = reinterpret_cast<UnkManager_801E5E00 *>(lbl_80583ACC);
    }
    return lbl_805EFA54;
}

UnkManager_801E5D48::~UnkManager_801E5D48() {}

extern "C" UnkManager_801E5D48 *fn_801E5D48(void) {
    if (lbl_805EFA50 == 0) {
        if (!lbl_805EFA15) {
            __register_global_object(__ct__19UnkManager_801E5D48Fv(lbl_80583ADC),
                                     __dt__19UnkManager_801E5D48Fv, lbl_80583954);
            lbl_805EFA15 = 1;
        }
        lbl_805EFA50 = reinterpret_cast<UnkManager_801E5D48 *>(lbl_80583ADC);
    }
    return lbl_805EFA50;
}

extern "C" {

void *fn_801E5CF8(void) {
    if (lbl_805EFA4C == 0) {
        if (!lbl_805EFA16) {
            __ct__18UnkHolder_801E5CF8Fv(&lbl_805EFA18);
            lbl_805EFA16 = 1;
        }
        lbl_805EFA4C = &lbl_805EFA18;
    }
    return lbl_805EFA4C;
}

/* The front end's music player. */
void *fn_801E5CA8(void) {
    if (lbl_805EFA48 == 0) {
        if (!lbl_805EFA1C) {
            __ct__21UnkBgmPlayer_801E5CA8Fv(&lbl_805EFA20);
            lbl_805EFA1C = 1;
        }
        lbl_805EFA48 = &lbl_805EFA20;
    }
    return lbl_805EFA48;
}

UnkObject4_801E5C8C *fn_801E5C8C(void) {
    if (lbl_805EFA44 == 0) {
        lbl_805EFA44 = &lbl_805EFA24;
    }
    return lbl_805EFA44;
}

void *fn_801E5C34(void) {
    if (lbl_805EE6A8 == 0) {
        if (!lbl_805EFA2C) {
            fn_800C18AC(lbl_80583AE8);
            lbl_805EFA2C = 1;
        }
        lbl_805EE6A8 = lbl_80583AE8;
    }
    return lbl_805EE6A8;
}

UnkPair_800A26E0 *fn_801E5BD0(void) {
    if (Instance<UnkPair_800A26E0>::s_instance == 0) {
        if (!lbl_805EFA2D) {
            __register_global_object(__ct__16UnkPair_800A26E0Fv(lbl_805EFA30),
                                     __dt__16UnkPair_800A26E0Fv, lbl_80583960);
            lbl_805EFA2D = 1;
        }
        Instance<UnkPair_800A26E0>::s_instance = reinterpret_cast<UnkPair_800A26E0 *>(lbl_805EFA30);
    }
    return Instance<UnkPair_800A26E0>::s_instance;
}

/* The memory card controller's holder. */
void *fn_801E5B80(void) {
    if (Instance<UnkCardCtrlHolder_801E5B80>::s_instance == 0) {
        if (!lbl_805EFA38) {
            __ct__26UnkCardCtrlHolder_801E5B80Fv(lbl_805EFA3C);
            lbl_805EFA38 = 1;
        }
        Instance<UnkCardCtrlHolder_801E5B80>::s_instance = (UnkCardCtrlHolder_801E5B80 *)lbl_805EFA3C;
    }
    return Instance<UnkCardCtrlHolder_801E5B80>::s_instance;
}

/* Creates every singleton (name inferred). */
void fn_801E59C4(void) {
    fn_80074194();
    fn_8006F754();
    fn_800522A8();
    fn_8006D6A8();
    fn_800C9B84();
    fn_800122D4();
    fn_80028B30();
    fn_8005A91C();
    fn_8001FD38();
    fn_800264A8();
    fn_8001FB68();
    fn_80020054();
    fn_80109D64();
    fn_80117578();
    fn_801E68A4();
    fn_801E67EC();
    fn_80170D8C();
    UnkFogTable_8016A108::fn_8016A4C8();
    UnkCarResource_801B9950::fn_801B8828();
    fn_800289B0();
    fn_801E6500();
    fn_80013BC4();
    fn_802E05A8();
    fn_80020D40();
    fn_8001FD38();
    fn_800264A8();
    fn_8001FB68();
    fn_801E64A8();
    fn_8001B494();
    fn_80020054();
    fn_800218E4();
    fn_80014534();
    fn_80044254();
    fn_800371D8();
    fn_80045AD0();
    fn_80045A00();
    fn_80014B90();
    fn_8003A840();
    fn_8004B13C();
    fn_801E6488();
    fn_80009548();
    fn_8000DCC0();
    fn_800144C8();
    fn_80170234();
    fn_8003F8D4();
    fn_801702E4();
    fn_801E6114();
    fn_8009978C();
    fn_8012D064();
    fn_8009978C();
    fn_800DDF20();
    fn_801E68A4();
    fn_801E60C4();
    fn_80130B2C();
    fn_801E2844();
    fn_800CBAA4();
    fn_80051734();
    fn_801E606C();
    fn_80109D64();
    fn_801E6014();
    fn_80046178();
    fn_800BB74C();
    fn_801E2128();
    fn_80060058();
    fn_8001C4F8();
    fn_8010A458();
    fn_801E5F0C();
    fn_801E5E00();
    fn_801E5D48();
    fn_801E5CF8();
    fn_801E5CA8();
    fn_801E5C8C();
    fn_801D3CC8();
    fn_80053164();
    fn_800D51EC();
    fn_80099954();
    fn_801E5C34();
    fn_80021B08();
    fn_800A31F0();
    fn_80119178();
    fn_80117578();
    fn_801E67EC();
    fn_801E5BD0();
    fn_801E5B80();
    fn_80117514();
    fn_800C9B84();
    fn_80074470();
    fn_800B74B4();
    fn_80079808();
    fn_80178678();
    fn_801723E0();
    fn_801D3140();
    fn_801702E4();
    fn_8016F990();
    fn_80170D8C();
    fn_8009B6A0();
    UnkFogTable_8016A108::fn_8016A4C8();
    fn_8012D064();
    fn_801E6500();
    fn_801E6114();
    fn_8006D6A8();
    fn_801E265C();
    UnkCarResource_801B9950::fn_801B8828();
    fn_800522A8();
}

/* The manager's constructor (name inferred). */
void fn_801E59B8(UnkSystemManager_801E2128 *manager) {
    manager->m_next = 0;
}

/* Creates system id (name inferred). */
void fn_801E590C(UnkSystemManager_801E2128 *manager, int id) {
    fn_802BEB90();
    switch (id) {
    case 1:
        new WaitInitialize;
        break;
    case 4:
        new Advertise;
        break;
    case 5:
        new StageSequence::Manager;
        break;
    case 13:
        break;
    }
    manager->m_next = 0;
}

/* Creates the system requested next (name inferred). */
void fn_801E5860(UnkSystemManager_801E2128 *manager) {
    int id = manager->m_next;
    fn_802BEB90();
    switch (id) {
    case 1:
        new WaitInitialize;
        break;
    case 4:
        new Advertise;
        break;
    case 5:
        new StageSequence::Manager;
        break;
    case 13:
        break;
    }
    manager->m_next = 0;
}

/* Requests system id next (name inferred). */
void fn_801E5858(UnkSystemManager_801E2128 *manager, int id) {
    manager->m_next = id;
}

/* The system to start after the start-up wait: the front end (name inferred). */
int fn_801E5850(UnkSystemManager_801E2128 *manager, int arg1) {
    return 4;
}

/* Requests the front end (name inferred). */
int fn_801E5840(UnkSystemManager_801E2128 *manager) {
    manager->m_next = 4;
    return manager->m_next;
}

}

#include <map_impl>
#include <set_impl>
#include <vector_impl>

/* The end of the unit's .bss (0x80583AF8): the index of the disc's file list by first letter that
 * Game/GameSystem.cpp fills (fn_801E2878) and reads. The link keeps it here; it is defined in its
 * place (wave 51). Name unknown. */
s32 lbl_80583AF8[0x70 / 4];
