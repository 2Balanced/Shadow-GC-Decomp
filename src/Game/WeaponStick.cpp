/* Stick (class name from RTTI: Weapon::Stick): the swung weapons whose blade draws a trail through its
 * tip and root while it swings. The unit registers 23 weapons with it, SurvivalKnife, EggSpear and the
 * sticks Stick0100 to Stick0700, which differ in weapon type, resources and model; their records are
 * completed by the static initializer. The code is close to Game/WeaponBlackSword.cpp's. File name
 * from the class name; the other names are inferred. Definitions are in reverse address order
 * (deferred inlining emits functions last-defined first). The unit's code reaches its .data through
 * a pooled base address, so the linker keeps that section whole: Game/TNumEdit.h supplies the RTTI
 * base lists it starts with. */
#include "Game/TNumEdit.h"
#include "Game/CharInfo.h"
#include "Game/EffLocusMultiVtx.h"
#include "Game/GadgetUtil.h"
#include "Game/MathTypes.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponItem.h"
#include "Game/WeaponStickBase.h"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSet_80063428;
using Weapon::UnkWeaponModel_80063428;

extern "C" {
/* Debug output (behaviour inferred). */
void fn_803A953C(const char *format, ...);
/* Loads resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* Enables weapon type type (Game/WeaponTable.cpp). */
void fn_8005B760(int type);
/* The translation of a matrix. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
/* Whether task and all its parents are still running (behaviour inferred). */
bool fn_8004EAC0(Task *task);
}

namespace Weapon {

class Stick : public WeaponStickBase {
  public:
    /* A stick whose model is built without a model number (the knife and the spear), and one
     * with model number model. */
    Stick(const boost::weak_ptr<CharInfo> &owner, int type, const UnkWeaponEffectSet_80063428 *effects)
        : WeaponStickBase(owner, type, 2.0f) {
        m_model = new UnkWeaponModel_80063428(owner, effects);
        m_hidden = false;
        m_trail = 0;
    }
    Stick(const boost::weak_ptr<CharInfo> &owner, int type, int model,
          const UnkWeaponEffectSet_80063428 *effects)
        : WeaponStickBase(owner, type, 2.0f) {
        m_model = new UnkWeaponModel_80063428(owner, model, effects);
        m_hidden = false;
        m_trail = 0;
    }
    virtual ~Stick();
    virtual void SetTransform(const Vec3f *position, const Vec3f *rotation);
    virtual void Tick(float dt);
    virtual void Show();
    virtual void Hide();
    virtual void SwingHeld();
    virtual void SwingReleased();

    /* Moves the blade to the model's tip and root, and the trail's points with it. */
    void UpdateBlade();
    /* Ends the trail. */
    void EndTrail() {
        if (m_trail != 0) {
            m_trail->fn_802DE9DC();
            m_trail = 0;
        }
    }

    /* 0x3C */ u8 m_hidden;
    /* 0x40 */ Vec3f m_points[2]; /* the tip and the root */
    /* 0x58 */ Test::EffLocusMultiVtx *m_trail;
};
SIZE_ASSERT(Stick, 0x5C);

} // namespace Weapon

using Weapon::Stick;

/* The records of the weapons. The names are read by the static initializer. */
/* SurvivalKnife. */
// lbl_805E3D50: name survival knife
static const char *lbl_805E3D50 = "SurvivalKnife";

// lbl_804ADB84: effects survival knife
static const UnkWeaponEffect_80063428 lbl_804ADB84[] = {
    {-1, 0x2328, 0x47, -1, 0, 0},
};

// lbl_805F2088: sounds survival knife
static const u32 lbl_805F2088[] = {0x233C, 0x233D};

// lbl_804ADB9C: effect set survival knife
static const UnkWeaponEffectSet_80063428 lbl_804ADB9C = {lbl_804ADB84, 1, lbl_805F2088, 2};

// lbl_804ADBAC: item effects survival knife
static const UnkWeaponEffect_80063428 lbl_804ADBAC[] = {
    {-1, 0x801, 0x47, -1, 0, 0},
};

// lbl_805F2090: item sounds survival knife
static const u32 lbl_805F2090[] = {0x2328, 0x801};

// lbl_804ADBC4: item effect set survival knife
static const UnkWeaponEffectSet_80063428 lbl_804ADBC4 = {lbl_804ADBAC, 1, lbl_805F2090, 2};

/* EggSpear. */
// lbl_805E3D54: name egg spear
static const char *lbl_805E3D54 = "EggSpear";

// lbl_804ADBE0: effects egg spear
static const UnkWeaponEffect_80063428 lbl_804ADBE0[] = {
    {-1, 0x2328, 0x34, -1, 0, 0},
};

// lbl_805F2098: sounds egg spear
static const u32 lbl_805F2098[] = {0x233C, 0x233D};

// lbl_804ADBF8: effect set egg spear
static const UnkWeaponEffectSet_80063428 lbl_804ADBF8 = {lbl_804ADBE0, 1, lbl_805F2098, 2};

// lbl_804ADC08: item effects egg spear
static const UnkWeaponEffect_80063428 lbl_804ADC08[] = {
    {-1, 0x801, 0x34, -1, 0, 0},
};

// lbl_805F20A0: item sounds egg spear
static const u32 lbl_805F20A0[] = {0x2328, 0x801};

// lbl_804ADC20: item effect set egg spear
static const UnkWeaponEffectSet_80063428 lbl_804ADC20 = {lbl_804ADC08, 1, lbl_805F20A0, 2};

/* Stick0100. */
// lbl_805E3D58: name stick 0100
static const char *lbl_805E3D58 = "Stick0100";

// lbl_804ADC3C: effects stick 0100
static const UnkWeaponEffect_80063428 lbl_804ADC3C[] = {
    {-1, 0x2328, 0x3B, -1, 0, 0},
};

// lbl_805F20A8: sounds stick 0100
static const u32 lbl_805F20A8[] = {0x233C, 0x233D};

// lbl_804ADC54: effect set stick 0100
static const UnkWeaponEffectSet_80063428 lbl_804ADC54 = {lbl_804ADC3C, 1, lbl_805F20A8, 2};

// lbl_804ADC64: item effects stick 0100
static const UnkWeaponEffect_80063428 lbl_804ADC64[] = {
    {-1, 0x801, 0x3B, -1, 0, 0},
};

// lbl_805F20B0: item sounds stick 0100
static const u32 lbl_805F20B0[] = {0x2328, 0x801};

// lbl_804ADC7C: item effect set stick 0100
static const UnkWeaponEffectSet_80063428 lbl_804ADC7C = {lbl_804ADC64, 1, lbl_805F20B0, 2};

/* Stick0200. */
// lbl_805E3D5C: name stick 0200
static const char *lbl_805E3D5C = "Stick0200";

// lbl_804ADC98: effects stick 0200
static const UnkWeaponEffect_80063428 lbl_804ADC98[] = {
    {-1, 0x2328, 0x2F, -1, 0, 0},
    {0x233C, -1, 0x30, -1, 0, 0},
};

// lbl_805F20B8: sounds stick 0200
static const u32 lbl_805F20B8[] = {0x233C, 0x233D};

// lbl_804ADCC8: effect set stick 0200
static const UnkWeaponEffectSet_80063428 lbl_804ADCC8 = {lbl_804ADC98, 2, lbl_805F20B8, 2};

// lbl_804ADCD8: item effects stick 0200
static const UnkWeaponEffect_80063428 lbl_804ADCD8[] = {
    {-1, 0x801, 0x2F, -1, 0, 0},
    {0x233C, -1, 0x30, -1, 0, 0},
};

// lbl_805F20C0: item sounds stick 0200
static const u32 lbl_805F20C0[] = {0x2328, 0x801};

// lbl_804ADD08: item effect set stick 0200
static const UnkWeaponEffectSet_80063428 lbl_804ADD08 = {lbl_804ADCD8, 2, lbl_805F20C0, 2};

/* Stick0201. */
// lbl_805E3D60: name stick 0201
static const char *lbl_805E3D60 = "Stick0201";

// lbl_804ADD24: effects stick 0201
static const UnkWeaponEffect_80063428 lbl_804ADD24[] = {
    {-1, 0x2328, 0x24, -1, 0, 0},
};

// lbl_805F20C8: sounds stick 0201
static const u32 lbl_805F20C8[] = {0x233C, 0x233D};

// lbl_804ADD3C: effect set stick 0201
static const UnkWeaponEffectSet_80063428 lbl_804ADD3C = {lbl_804ADD24, 1, lbl_805F20C8, 2};

// lbl_804ADD4C: item effects stick 0201
static const UnkWeaponEffect_80063428 lbl_804ADD4C[] = {
    {-1, 0x801, 0x24, -1, 0, 0},
};

// lbl_805F20D0: item sounds stick 0201
static const u32 lbl_805F20D0[] = {0x2328, 0x801};

// lbl_804ADD64: item effect set stick 0201
static const UnkWeaponEffectSet_80063428 lbl_804ADD64 = {lbl_804ADD4C, 1, lbl_805F20D0, 2};

/* Stick0202. */
// lbl_805E3D64: name stick 0202
static const char *lbl_805E3D64 = "Stick0202";

// lbl_804ADD80: effects stick 0202
static const UnkWeaponEffect_80063428 lbl_804ADD80[] = {
    {-1, 0x2328, 0x4D, -1, 0, 0},
};

// lbl_805F20D8: sounds stick 0202
static const u32 lbl_805F20D8[] = {0x233C, 0x233D};

// lbl_804ADD98: effect set stick 0202
static const UnkWeaponEffectSet_80063428 lbl_804ADD98 = {lbl_804ADD80, 1, lbl_805F20D8, 2};

// lbl_804ADDA8: item effects stick 0202
static const UnkWeaponEffect_80063428 lbl_804ADDA8[] = {
    {-1, 0x801, 0x4D, -1, 0, 0},
};

// lbl_805F20E0: item sounds stick 0202
static const u32 lbl_805F20E0[] = {0x2328, 0x801};

// lbl_804ADDC0: item effect set stick 0202
static const UnkWeaponEffectSet_80063428 lbl_804ADDC0 = {lbl_804ADDA8, 1, lbl_805F20E0, 2};

/* Stick0301. */
// lbl_805E3D68: name stick 0301
static const char *lbl_805E3D68 = "Stick0301";

// lbl_804ADDDC: effects stick 0301
static const UnkWeaponEffect_80063428 lbl_804ADDDC[] = {
    {-1, 0x2328, 0x32, -1, 0, 0},
    {0x233C, -1, 0x33, -1, 0, 0},
};

// lbl_805F20E8: sounds stick 0301
static const u32 lbl_805F20E8[] = {0x233C, 0x233D};

// lbl_804ADE0C: effect set stick 0301
static const UnkWeaponEffectSet_80063428 lbl_804ADE0C = {lbl_804ADDDC, 2, lbl_805F20E8, 2};

// lbl_804ADE1C: item effects stick 0301
static const UnkWeaponEffect_80063428 lbl_804ADE1C[] = {
    {-1, 0x801, 0x32, -1, 0, 0},
    {0x233C, -1, 0x33, -1, 0, 0},
};

// lbl_805F20F0: item sounds stick 0301
static const u32 lbl_805F20F0[] = {0x2328, 0x801};

// lbl_804ADE4C: item effect set stick 0301
static const UnkWeaponEffectSet_80063428 lbl_804ADE4C = {lbl_804ADE1C, 2, lbl_805F20F0, 2};

/* Stick0302. */
// lbl_805E3D6C: name stick 0302
static const char *lbl_805E3D6C = "Stick0302";

// lbl_804ADE68: effects stick 0302
static const UnkWeaponEffect_80063428 lbl_804ADE68[] = {
    {-1, 0x2328, 0x42, -1, 0, 0},
};

// lbl_805F20F8: sounds stick 0302
static const u32 lbl_805F20F8[] = {0x233C, 0x233D};

// lbl_804ADE80: effect set stick 0302
static const UnkWeaponEffectSet_80063428 lbl_804ADE80 = {lbl_804ADE68, 1, lbl_805F20F8, 2};

// lbl_804ADE90: item effects stick 0302
static const UnkWeaponEffect_80063428 lbl_804ADE90[] = {
    {-1, 0x801, 0x42, -1, 0, 0},
};

// lbl_805F2100: item sounds stick 0302
static const u32 lbl_805F2100[] = {0x2328, 0x801};

// lbl_804ADEA8: item effect set stick 0302
static const UnkWeaponEffectSet_80063428 lbl_804ADEA8 = {lbl_804ADE90, 1, lbl_805F2100, 2};

/* Stick0400. */
// lbl_805E3D70: name stick 0400
static const char *lbl_805E3D70 = "Stick0400";

// lbl_804ADEC4: effects stick 0400
static const UnkWeaponEffect_80063428 lbl_804ADEC4[] = {
    {-1, 0x2328, 0x4E, -1, 0, 0},
};

// lbl_805F2108: sounds stick 0400
static const u32 lbl_805F2108[] = {0x233C, 0x233D};

// lbl_804ADEDC: effect set stick 0400
static const UnkWeaponEffectSet_80063428 lbl_804ADEDC = {lbl_804ADEC4, 1, lbl_805F2108, 2};

// lbl_804ADEEC: item effects stick 0400
static const UnkWeaponEffect_80063428 lbl_804ADEEC[] = {
    {-1, 0x801, 0x4E, -1, 0, 0},
};

// lbl_805F2110: item sounds stick 0400
static const u32 lbl_805F2110[] = {0x2328, 0x801};

// lbl_804ADF04: item effect set stick 0400
static const UnkWeaponEffectSet_80063428 lbl_804ADF04 = {lbl_804ADEEC, 1, lbl_805F2110, 2};

/* Stick0401. */
// lbl_805E3D74: name stick 0401
static const char *lbl_805E3D74 = "Stick0401";

// lbl_804ADF20: effects stick 0401
static const UnkWeaponEffect_80063428 lbl_804ADF20[] = {
    {-1, 0x2328, 0x35, -1, 0, 0},
    {0x233C, -1, 0x36, -1, 0, 0},
};

// lbl_805F2118: sounds stick 0401
static const u32 lbl_805F2118[] = {0x233C, 0x233D};

// lbl_804ADF50: effect set stick 0401
static const UnkWeaponEffectSet_80063428 lbl_804ADF50 = {lbl_804ADF20, 2, lbl_805F2118, 2};

// lbl_804ADF60: item effects stick 0401
static const UnkWeaponEffect_80063428 lbl_804ADF60[] = {
    {-1, 0x801, 0x35, -1, 0, 0},
    {0x233C, -1, 0x36, -1, 0, 0},
};

// lbl_805F2120: item sounds stick 0401
static const u32 lbl_805F2120[] = {0x2328, 0x801};

// lbl_804ADF90: item effect set stick 0401
static const UnkWeaponEffectSet_80063428 lbl_804ADF90 = {lbl_804ADF60, 2, lbl_805F2120, 2};

/* Stick0402. */
// lbl_805E3D78: name stick 0402
static const char *lbl_805E3D78 = "Stick0402";

// lbl_804ADFAC: effects stick 0402
static const UnkWeaponEffect_80063428 lbl_804ADFAC[] = {
    {-1, 0x2328, 0x24, -1, 0, 0},
};

// lbl_805F2128: sounds stick 0402
static const u32 lbl_805F2128[] = {0x233C, 0x233D};

// lbl_804ADFC4: effect set stick 0402
static const UnkWeaponEffectSet_80063428 lbl_804ADFC4 = {lbl_804ADFAC, 1, lbl_805F2128, 2};

// lbl_804ADFD4: item effects stick 0402
static const UnkWeaponEffect_80063428 lbl_804ADFD4[] = {
    {-1, 0x801, 0x24, -1, 0, 0},
};

// lbl_805F2130: item sounds stick 0402
static const u32 lbl_805F2130[] = {0x2328, 0x801};

// lbl_804ADFEC: item effect set stick 0402
static const UnkWeaponEffectSet_80063428 lbl_804ADFEC = {lbl_804ADFD4, 1, lbl_805F2130, 2};

/* Stick0403. */
// lbl_805E3D7C: name stick 0403
static const char *lbl_805E3D7C = "Stick0403";

// lbl_804AE008: effects stick 0403
static const UnkWeaponEffect_80063428 lbl_804AE008[] = {
    {-1, 0x2328, 0x2F, -1, 0, 0},
    {0x233C, -1, 0x30, -1, 0, 0},
};

// lbl_805F2138: sounds stick 0403
static const u32 lbl_805F2138[] = {0x233C, 0x233D};

// lbl_804AE038: effect set stick 0403
static const UnkWeaponEffectSet_80063428 lbl_804AE038 = {lbl_804AE008, 2, lbl_805F2138, 2};

// lbl_804AE048: item effects stick 0403
static const UnkWeaponEffect_80063428 lbl_804AE048[] = {
    {-1, 0x801, 0x2F, -1, 0, 0},
    {0x233C, -1, 0x30, -1, 0, 0},
};

// lbl_805F2140: item sounds stick 0403
static const u32 lbl_805F2140[] = {0x2328, 0x801};

// lbl_804AE078: item effect set stick 0403
static const UnkWeaponEffectSet_80063428 lbl_804AE078 = {lbl_804AE048, 2, lbl_805F2140, 2};

/* Stick0404. */
// lbl_805E3D80: name stick 0404
static const char *lbl_805E3D80 = "Stick0404";

// lbl_804AE094: effects stick 0404
static const UnkWeaponEffect_80063428 lbl_804AE094[] = {
    {-1, 0x2328, 0x34, -1, 0, 0},
    {0x233C, -1, 0x35, -1, 0, 0},
};

// lbl_805F2148: sounds stick 0404
static const u32 lbl_805F2148[] = {0x233C, 0x233D};

// lbl_804AE0C4: effect set stick 0404
static const UnkWeaponEffectSet_80063428 lbl_804AE0C4 = {lbl_804AE094, 2, lbl_805F2148, 2};

// lbl_804AE0D4: item effects stick 0404
static const UnkWeaponEffect_80063428 lbl_804AE0D4[] = {
    {-1, 0x801, 0x34, -1, 0, 0},
    {0x233C, -1, 0x35, -1, 0, 0},
};

// lbl_805F2150: item sounds stick 0404
static const u32 lbl_805F2150[] = {0x2328, 0x801};

// lbl_804AE104: item effect set stick 0404
static const UnkWeaponEffectSet_80063428 lbl_804AE104 = {lbl_804AE0D4, 2, lbl_805F2150, 2};

/* Stick0501. */
// lbl_805E3D84: name stick 0501
static const char *lbl_805E3D84 = "Stick0501";

// lbl_804AE120: effects stick 0501
static const UnkWeaponEffect_80063428 lbl_804AE120[] = {
    {-1, 0x2328, 0x34, -1, 0, 0},
};

// lbl_805F2158: sounds stick 0501
static const u32 lbl_805F2158[] = {0x233C, 0x233D};

// lbl_804AE138: effect set stick 0501
static const UnkWeaponEffectSet_80063428 lbl_804AE138 = {lbl_804AE120, 1, lbl_805F2158, 2};

// lbl_804AE148: item effects stick 0501
static const UnkWeaponEffect_80063428 lbl_804AE148[] = {
    {-1, 0x801, 0x34, -1, 0, 0},
};

// lbl_805F2160: item sounds stick 0501
static const u32 lbl_805F2160[] = {0x2328, 0x801};

// lbl_804AE160: item effect set stick 0501
static const UnkWeaponEffectSet_80063428 lbl_804AE160 = {lbl_804AE148, 1, lbl_805F2160, 2};

/* Stick0502. */
// lbl_805E3D88: name stick 0502
static const char *lbl_805E3D88 = "Stick0502";

// lbl_804AE17C: effects stick 0502
static const UnkWeaponEffect_80063428 lbl_804AE17C[] = {
    {-1, 0x2328, 0x2A, -1, 0, 0},
};

// lbl_805F2168: sounds stick 0502
static const u32 lbl_805F2168[] = {0x233C, 0x233D};

// lbl_804AE194: effect set stick 0502
static const UnkWeaponEffectSet_80063428 lbl_804AE194 = {lbl_804AE17C, 1, lbl_805F2168, 2};

// lbl_804AE1A4: item effects stick 0502
static const UnkWeaponEffect_80063428 lbl_804AE1A4[] = {
    {-1, 0x801, 0x2A, -1, 0, 0},
};

// lbl_805F2170: item sounds stick 0502
static const u32 lbl_805F2170[] = {0x2328, 0x801};

// lbl_804AE1BC: item effect set stick 0502
static const UnkWeaponEffectSet_80063428 lbl_804AE1BC = {lbl_804AE1A4, 1, lbl_805F2170, 2};

/* Stick0503. */
// lbl_805E3D8C: name stick 0503
static const char *lbl_805E3D8C = "Stick0503";

// lbl_804AE1D8: effects stick 0503
static const UnkWeaponEffect_80063428 lbl_804AE1D8[] = {
    {-1, 0x2328, 0x4D, -1, 0, 0},
    {0x233C, -1, 0x4E, -1, 0, 0},
};

// lbl_805F2178: sounds stick 0503
static const u32 lbl_805F2178[] = {0x233C, 0x233D};

// lbl_804AE208: effect set stick 0503
static const UnkWeaponEffectSet_80063428 lbl_804AE208 = {lbl_804AE1D8, 2, lbl_805F2178, 2};

// lbl_804AE218: item effects stick 0503
static const UnkWeaponEffect_80063428 lbl_804AE218[] = {
    {-1, 0x801, 0x4D, -1, 0, 0},
    {0x233C, -1, 0x4E, -1, 0, 0},
};

// lbl_805F2180: item sounds stick 0503
static const u32 lbl_805F2180[] = {0x2328, 0x801};

// lbl_804AE248: item effect set stick 0503
static const UnkWeaponEffectSet_80063428 lbl_804AE248 = {lbl_804AE218, 2, lbl_805F2180, 2};

/* Stick0504. */
// lbl_805E3D90: name stick 0504
static const char *lbl_805E3D90 = "Stick0504";

// lbl_804AE264: effects stick 0504
static const UnkWeaponEffect_80063428 lbl_804AE264[] = {
    {-1, 0x2328, 0x34, -1, 0, 0},
    {0x233C, -1, 0x35, -1, 0, 0},
};

// lbl_805F2188: sounds stick 0504
static const u32 lbl_805F2188[] = {0x233C, 0x233D};

// lbl_804AE294: effect set stick 0504
static const UnkWeaponEffectSet_80063428 lbl_804AE294 = {lbl_804AE264, 2, lbl_805F2188, 2};

// lbl_804AE2A4: item effects stick 0504
static const UnkWeaponEffect_80063428 lbl_804AE2A4[] = {
    {-1, 0x801, 0x34, -1, 0, 0},
    {0x233C, -1, 0x35, -1, 0, 0},
};

// lbl_805F2190: item sounds stick 0504
static const u32 lbl_805F2190[] = {0x2328, 0x801};

// lbl_804AE2D4: item effect set stick 0504
static const UnkWeaponEffectSet_80063428 lbl_804AE2D4 = {lbl_804AE2A4, 2, lbl_805F2190, 2};

/* Stick0600. */
// lbl_805E3D94: name stick 0600
static const char *lbl_805E3D94 = "Stick0600";

// lbl_804AE2F0: effects stick 0600
static const UnkWeaponEffect_80063428 lbl_804AE2F0[] = {
    {-1, 0x2328, 0x35, -1, 0, 0},
};

// lbl_805F2198: sounds stick 0600
static const u32 lbl_805F2198[] = {0x233C, 0x233D};

// lbl_804AE308: effect set stick 0600
static const UnkWeaponEffectSet_80063428 lbl_804AE308 = {lbl_804AE2F0, 1, lbl_805F2198, 2};

// lbl_804AE318: item effects stick 0600
static const UnkWeaponEffect_80063428 lbl_804AE318[] = {
    {-1, 0x801, 0x35, -1, 0, 0},
};

// lbl_805F21A0: item sounds stick 0600
static const u32 lbl_805F21A0[] = {0x2328, 0x801};

// lbl_804AE330: item effect set stick 0600
static const UnkWeaponEffectSet_80063428 lbl_804AE330 = {lbl_804AE318, 1, lbl_805F21A0, 2};

/* Stick0601. */
// lbl_805E3D98: name stick 0601
static const char *lbl_805E3D98 = "Stick0601";

// lbl_804AE34C: effects stick 0601
static const UnkWeaponEffect_80063428 lbl_804AE34C[] = {
    {-1, 0x2328, 0x4C, -1, 0, 0},
};

// lbl_805F21A8: sounds stick 0601
static const u32 lbl_805F21A8[] = {0x233C, 0x233D};

// lbl_804AE364: effect set stick 0601
static const UnkWeaponEffectSet_80063428 lbl_804AE364 = {lbl_804AE34C, 1, lbl_805F21A8, 2};

// lbl_804AE374: item effects stick 0601
static const UnkWeaponEffect_80063428 lbl_804AE374[] = {
    {-1, 0x801, 0x4C, -1, 0, 0},
};

// lbl_805F21B0: item sounds stick 0601
static const u32 lbl_805F21B0[] = {0x2328, 0x801};

// lbl_804AE38C: item effect set stick 0601
static const UnkWeaponEffectSet_80063428 lbl_804AE38C = {lbl_804AE374, 1, lbl_805F21B0, 2};

/* Stick0602. */
// lbl_805E3D9C: name stick 0602
static const char *lbl_805E3D9C = "Stick0602";

// lbl_804AE3A8: effects stick 0602
static const UnkWeaponEffect_80063428 lbl_804AE3A8[] = {
    {-1, 0x2328, 0x4E, -1, 0, 0},
};

// lbl_805F21B8: sounds stick 0602
static const u32 lbl_805F21B8[] = {0x233C, 0x233D};

// lbl_804AE3C0: effect set stick 0602
static const UnkWeaponEffectSet_80063428 lbl_804AE3C0 = {lbl_804AE3A8, 1, lbl_805F21B8, 2};

// lbl_804AE3D0: item effects stick 0602
static const UnkWeaponEffect_80063428 lbl_804AE3D0[] = {
    {-1, 0x801, 0x4E, -1, 0, 0},
};

// lbl_805F21C0: item sounds stick 0602
static const u32 lbl_805F21C0[] = {0x2328, 0x801};

// lbl_804AE3E8: item effect set stick 0602
static const UnkWeaponEffectSet_80063428 lbl_804AE3E8 = {lbl_804AE3D0, 1, lbl_805F21C0, 2};

/* Stick0603. */
// lbl_805E3DA0: name stick 0603
static const char *lbl_805E3DA0 = "Stick0603";

// lbl_804AE404: effects stick 0603
static const UnkWeaponEffect_80063428 lbl_804AE404[] = {
    {-1, 0x2328, 0x4B, -1, 0, 0},
    {0x233C, -1, 0x4C, -1, 0, 0},
};

// lbl_805F21C8: sounds stick 0603
static const u32 lbl_805F21C8[] = {0x233C, 0x233D};

// lbl_804AE434: effect set stick 0603
static const UnkWeaponEffectSet_80063428 lbl_804AE434 = {lbl_804AE404, 2, lbl_805F21C8, 2};

// lbl_804AE444: item effects stick 0603
static const UnkWeaponEffect_80063428 lbl_804AE444[] = {
    {-1, 0x801, 0x4B, -1, 0, 0},
    {0x233C, -1, 0x4C, -1, 0, 0},
};

// lbl_805F21D0: item sounds stick 0603
static const u32 lbl_805F21D0[] = {0x2328, 0x801};

// lbl_804AE474: item effect set stick 0603
static const UnkWeaponEffectSet_80063428 lbl_804AE474 = {lbl_804AE444, 2, lbl_805F21D0, 2};

/* Stick0604. */
// lbl_805E3DA4: name stick 0604
static const char *lbl_805E3DA4 = "Stick0604";

// lbl_804AE490: effects stick 0604
static const UnkWeaponEffect_80063428 lbl_804AE490[] = {
    {-1, 0x2328, 0x4C, -1, 0, 0},
};

// lbl_805F21D8: sounds stick 0604
static const u32 lbl_805F21D8[] = {0x233C, 0x233D};

// lbl_804AE4A8: effect set stick 0604
static const UnkWeaponEffectSet_80063428 lbl_804AE4A8 = {lbl_804AE490, 1, lbl_805F21D8, 2};

// lbl_804AE4B8: item effects stick 0604
static const UnkWeaponEffect_80063428 lbl_804AE4B8[] = {
    {-1, 0x801, 0x4C, -1, 0, 0},
};

// lbl_805F21E0: item sounds stick 0604
static const u32 lbl_805F21E0[] = {0x2328, 0x801};

// lbl_804AE4D0: item effect set stick 0604
static const UnkWeaponEffectSet_80063428 lbl_804AE4D0 = {lbl_804AE4B8, 1, lbl_805F21E0, 2};

/* Stick0700. */
// lbl_805E3DA8: name stick 0700
static const char *lbl_805E3DA8 = "Stick0700";

// lbl_804AE4EC: effects stick 0700
static const UnkWeaponEffect_80063428 lbl_804AE4EC[] = {
    {-1, 0x2328, 0x4C, -1, 0, 0},
};

// lbl_805F21E8: sounds stick 0700
static const u32 lbl_805F21E8[] = {0x233C, 0x233D};

// lbl_804AE504: effect set stick 0700
static const UnkWeaponEffectSet_80063428 lbl_804AE504 = {lbl_804AE4EC, 1, lbl_805F21E8, 2};

// lbl_804AE514: item effects stick 0700
static const UnkWeaponEffect_80063428 lbl_804AE514[] = {
    {-1, 0x801, 0x4C, -1, 0, 0},
};

// lbl_805F21F0: item sounds stick 0700
static const u32 lbl_805F21F0[] = {0x2328, 0x801};

// lbl_804AE52C: item effect set stick 0700
static const UnkWeaponEffectSet_80063428 lbl_804AE52C = {lbl_804AE514, 1, lbl_805F21F0, 2};

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

Stick::~Stick() {
    delete m_model;
    EndTrail();
}

void Stick::SetTransform(const Vec3f *position, const Vec3f *rotation) {
    WeaponBase::SetTransform(position, rotation);
    m_model->fn_800632E8(position, rotation);
}

void Stick::Tick(float dt) {
    WeaponStickBase::Tick(dt);
    m_model->fn_800632A0(dt);
    UpdateBlade();
}

void Stick::Show() {
    if (m_model != 0) {
        m_model->fn_80063130();
    }
    if (m_trail != 0) {
        m_trail->fn_802DE9BC();
    }
    m_hidden = false;
}

void Stick::Hide() {
    if (m_model != 0) {
        m_model->fn_80063154();
    }
    if (m_trail != 0) {
        m_trail->fn_802DE9CC();
    }
    m_hidden = true;
}

void Stick::SwingHeld() {
    if (m_trail == 0 && !m_hidden) {
        UnkColor_8040D2EC color(0x80, 0x20, 0);
        m_trail = new Test::EffLocusMultiVtx(10, 2, m_points, 0, &color);
        UpdateBlade();
    }
    WeaponStickBase::SwingHeld();
}

void Stick::SwingReleased() {
    EndTrail();
    WeaponStickBase::SwingReleased();
}

void Stick::UpdateBlade() {
    Vec3f tip;
    fn_800091EC(&tip, &(const Vec3f &)fn_8040FB08(m_model->fn_80063234(0)));
    Vec3f root;
    fn_800091EC(&root, &(const Vec3f &)fn_8040FB08(m_model->fn_80063234(1)));
    fn_80067870(&tip, &root);
    if (m_trail != 0) {
        if (!fn_8004EAC0(m_trail)) {
            m_trail = 0;
        } else {
            fn_800091D0(&m_points[0], &tip);
            fn_800091D0(&m_points[1], &root);
        }
    }
}

} // namespace Weapon

/* SurvivalKnife's callbacks (names inferred). */
// fn_80067298: initialize survival knife
static void fn_80067298() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D50);
    fn_8006B50C(0x47, 0);
    fn_8005B760(0x1E);
}

// fn_80067268: finalize survival knife
static void fn_80067268() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D50);
}

// fn_800671B8: instantiate survival knife
static Weapon::WeaponBase *fn_800671B8(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x1E, &lbl_804ADB9C);
}

// fn_80067178: create item survival knife
static Weapon::Item *fn_80067178() {
    return new Weapon::Item(&lbl_804ADBC4);
}

/* EggSpear's callbacks (names inferred). */
// fn_80067134: initialize egg spear
static void fn_80067134() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D54);
    fn_8006B50C(0x34, 0);
    fn_8005B760(0x21);
}

// fn_80067104: finalize egg spear
static void fn_80067104() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D54);
}

// fn_80067054: instantiate egg spear
static Weapon::WeaponBase *fn_80067054(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x21, &lbl_804ADBF8);
}

// fn_80067014: create item egg spear
static Weapon::Item *fn_80067014() {
    return new Weapon::Item(&lbl_804ADC20);
}

/* Stick0100's callbacks (names inferred). */
// fn_80066FD0: initialize stick 0100
static void fn_80066FD0() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D58);
    fn_8006B50C(0x3B, 0);
    fn_8005B760(0x22);
}

// fn_80066FA0: finalize stick 0100
static void fn_80066FA0() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D58);
}

// fn_80066EEC: instantiate stick 0100
static Weapon::WeaponBase *fn_80066EEC(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x22, 1, &lbl_804ADC54);
}

// fn_80066EA8: create item stick 0100
static Weapon::Item *fn_80066EA8() {
    return new Weapon::Item((void *)1, &lbl_804ADC7C);
}

/* Stick0200's callbacks (names inferred). */
// fn_80066E58: initialize stick 0200
static void fn_80066E58() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D5C);
    fn_8006B50C(0x2F, 0);
    fn_8006B50C(0x30, 0);
    fn_8005B760(0x23);
}

// fn_80066E28: finalize stick 0200
static void fn_80066E28() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D5C);
}

// fn_80066D74: instantiate stick 0200
static Weapon::WeaponBase *fn_80066D74(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x23, 1, &lbl_804ADCC8);
}

// fn_80066D30: create item stick 0200
static Weapon::Item *fn_80066D30() {
    return new Weapon::Item((void *)1, &lbl_804ADD08);
}

/* Stick0201's callbacks (names inferred). */
// fn_80066CEC: initialize stick 0201
static void fn_80066CEC() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D60);
    fn_8006B50C(0x24, 0);
    fn_8005B760(0x24);
}

// fn_80066CBC: finalize stick 0201
static void fn_80066CBC() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D60);
}

// fn_80066C08: instantiate stick 0201
static Weapon::WeaponBase *fn_80066C08(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x24, 1, &lbl_804ADD3C);
}

// fn_80066BC4: create item stick 0201
static Weapon::Item *fn_80066BC4() {
    return new Weapon::Item((void *)1, &lbl_804ADD64);
}

/* Stick0202's callbacks (names inferred). */
// fn_80066B80: initialize stick 0202
static void fn_80066B80() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D64);
    fn_8006B50C(0x4D, 0);
    fn_8005B760(0x25);
}

// fn_80066B50: finalize stick 0202
static void fn_80066B50() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D64);
}

// fn_80066A9C: instantiate stick 0202
static Weapon::WeaponBase *fn_80066A9C(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x25, 1, &lbl_804ADD98);
}

// fn_80066A58: create item stick 0202
static Weapon::Item *fn_80066A58() {
    return new Weapon::Item((void *)1, &lbl_804ADDC0);
}

/* Stick0301's callbacks (names inferred). */
// fn_80066A08: initialize stick 0301
static void fn_80066A08() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D68);
    fn_8006B50C(0x32, 0);
    fn_8006B50C(0x33, 0);
    fn_8005B760(0x27);
}

// fn_800669D8: finalize stick 0301
static void fn_800669D8() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D68);
}

// fn_80066924: instantiate stick 0301
static Weapon::WeaponBase *fn_80066924(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x27, 1, &lbl_804ADE0C);
}

// fn_800668E0: create item stick 0301
static Weapon::Item *fn_800668E0() {
    return new Weapon::Item((void *)1, &lbl_804ADE4C);
}

/* Stick0302's callbacks (names inferred). */
// fn_8006689C: initialize stick 0302
static void fn_8006689C() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D6C);
    fn_8006B50C(0x42, 0);
    fn_8005B760(0x28);
}

// fn_8006686C: finalize stick 0302
static void fn_8006686C() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D6C);
}

// fn_800667B8: instantiate stick 0302
static Weapon::WeaponBase *fn_800667B8(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x28, 1, &lbl_804ADE80);
}

// fn_80066774: create item stick 0302
static Weapon::Item *fn_80066774() {
    return new Weapon::Item((void *)1, &lbl_804ADEA8);
}

/* Stick0400's callbacks (names inferred). */
// fn_80066730: initialize stick 0400
static void fn_80066730() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D70);
    fn_8006B50C(0x4E, 0);
    fn_8005B760(0x29);
}

// fn_80066700: finalize stick 0400
static void fn_80066700() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D70);
}

// fn_8006664C: instantiate stick 0400
static Weapon::WeaponBase *fn_8006664C(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x29, 1, &lbl_804ADEDC);
}

// fn_80066608: create item stick 0400
static Weapon::Item *fn_80066608() {
    return new Weapon::Item((void *)1, &lbl_804ADF04);
}

/* Stick0401's callbacks (names inferred). */
// fn_800665B8: initialize stick 0401
static void fn_800665B8() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D74);
    fn_8006B50C(0x35, 0);
    fn_8006B50C(0x36, 0);
    fn_8005B760(0x2A);
}

// fn_80066588: finalize stick 0401
static void fn_80066588() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D74);
}

// fn_800664D4: instantiate stick 0401
static Weapon::WeaponBase *fn_800664D4(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x2A, 1, &lbl_804ADF50);
}

// fn_80066490: create item stick 0401
static Weapon::Item *fn_80066490() {
    return new Weapon::Item((void *)1, &lbl_804ADF90);
}

/* Stick0402's callbacks (names inferred). */
// fn_8006644C: initialize stick 0402
static void fn_8006644C() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D78);
    fn_8006B50C(0x24, 0);
    fn_8005B760(0x2B);
}

// fn_8006641C: finalize stick 0402
static void fn_8006641C() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D78);
}

// fn_80066368: instantiate stick 0402
static Weapon::WeaponBase *fn_80066368(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x2B, 1, &lbl_804ADFC4);
}

// fn_80066324: create item stick 0402
static Weapon::Item *fn_80066324() {
    return new Weapon::Item((void *)1, &lbl_804ADFEC);
}

/* Stick0403's callbacks (names inferred). */
// fn_800662D4: initialize stick 0403
static void fn_800662D4() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D7C);
    fn_8006B50C(0x2F, 0);
    fn_8006B50C(0x30, 0);
    fn_8005B760(0x2C);
}

// fn_800662A4: finalize stick 0403
static void fn_800662A4() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D7C);
}

// fn_800661F0: instantiate stick 0403
static Weapon::WeaponBase *fn_800661F0(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x2C, 1, &lbl_804AE038);
}

// fn_800661AC: create item stick 0403
static Weapon::Item *fn_800661AC() {
    return new Weapon::Item((void *)1, &lbl_804AE078);
}

/* Stick0404's callbacks (names inferred). */
// fn_8006615C: initialize stick 0404
static void fn_8006615C() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D80);
    fn_8006B50C(0x34, 0);
    fn_8006B50C(0x35, 0);
    fn_8005B760(0x2D);
}

// fn_8006612C: finalize stick 0404
static void fn_8006612C() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D80);
}

// fn_80066078: instantiate stick 0404
static Weapon::WeaponBase *fn_80066078(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x2D, 1, &lbl_804AE0C4);
}

// fn_80066034: create item stick 0404
static Weapon::Item *fn_80066034() {
    return new Weapon::Item((void *)1, &lbl_804AE104);
}

/* Stick0501's callbacks (names inferred). */
// fn_80065FF0: initialize stick 0501
static void fn_80065FF0() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D84);
    fn_8006B50C(0x34, 0);
    fn_8005B760(0x2F);
}

// fn_80065FC0: finalize stick 0501
static void fn_80065FC0() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D84);
}

// fn_80065F0C: instantiate stick 0501
static Weapon::WeaponBase *fn_80065F0C(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x2F, 1, &lbl_804AE138);
}

// fn_80065EC8: create item stick 0501
static Weapon::Item *fn_80065EC8() {
    return new Weapon::Item((void *)1, &lbl_804AE160);
}

/* Stick0502's callbacks (names inferred). */
// fn_80065E84: initialize stick 0502
static void fn_80065E84() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D88);
    fn_8006B50C(0x2A, 0);
    fn_8005B760(0x30);
}

// fn_80065E54: finalize stick 0502
static void fn_80065E54() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D88);
}

// fn_80065DA0: instantiate stick 0502
static Weapon::WeaponBase *fn_80065DA0(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x30, 1, &lbl_804AE194);
}

// fn_80065D5C: create item stick 0502
static Weapon::Item *fn_80065D5C() {
    return new Weapon::Item((void *)1, &lbl_804AE1BC);
}

/* Stick0503's callbacks (names inferred). */
// fn_80065D0C: initialize stick 0503
static void fn_80065D0C() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D8C);
    fn_8006B50C(0x4D, 0);
    fn_8006B50C(0x4E, 0);
    fn_8005B760(0x31);
}

// fn_80065CDC: finalize stick 0503
static void fn_80065CDC() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D8C);
}

// fn_80065C28: instantiate stick 0503
static Weapon::WeaponBase *fn_80065C28(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x31, 1, &lbl_804AE208);
}

// fn_80065BE4: create item stick 0503
static Weapon::Item *fn_80065BE4() {
    return new Weapon::Item((void *)1, &lbl_804AE248);
}

/* Stick0504's callbacks (names inferred). */
// fn_80065B94: initialize stick 0504
static void fn_80065B94() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D90);
    fn_8006B50C(0x34, 0);
    fn_8006B50C(0x35, 0);
    fn_8005B760(0x32);
}

// fn_80065B64: finalize stick 0504
static void fn_80065B64() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D90);
}

// fn_80065AB0: instantiate stick 0504
static Weapon::WeaponBase *fn_80065AB0(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x32, 1, &lbl_804AE294);
}

// fn_80065A6C: create item stick 0504
static Weapon::Item *fn_80065A6C() {
    return new Weapon::Item((void *)1, &lbl_804AE2D4);
}

/* Stick0600's callbacks (names inferred). */
// fn_80065A28: initialize stick 0600
static void fn_80065A28() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D94);
    fn_8006B50C(0x35, 0);
    fn_8005B760(0x33);
}

// fn_800659F8: finalize stick 0600
static void fn_800659F8() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D94);
}

// fn_80065944: instantiate stick 0600
static Weapon::WeaponBase *fn_80065944(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x33, 1, &lbl_804AE308);
}

// fn_80065900: create item stick 0600
static Weapon::Item *fn_80065900() {
    return new Weapon::Item((void *)1, &lbl_804AE330);
}

/* Stick0601's callbacks (names inferred). */
// fn_800658BC: initialize stick 0601
static void fn_800658BC() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D98);
    fn_8006B50C(0x4C, 0);
    fn_8005B760(0x34);
}

// fn_8006588C: finalize stick 0601
static void fn_8006588C() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D98);
}

// fn_800657D8: instantiate stick 0601
static Weapon::WeaponBase *fn_800657D8(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x34, 1, &lbl_804AE364);
}

// fn_80065794: create item stick 0601
static Weapon::Item *fn_80065794() {
    return new Weapon::Item((void *)1, &lbl_804AE38C);
}

/* Stick0602's callbacks (names inferred). */
// fn_80065750: initialize stick 0602
static void fn_80065750() {
    fn_803A953C("%s::Initialize\n", lbl_805E3D9C);
    fn_8006B50C(0x4E, 0);
    fn_8005B760(0x35);
}

// fn_80065720: finalize stick 0602
static void fn_80065720() {
    fn_803A953C("%s::Finalize\n", lbl_805E3D9C);
}

// fn_8006566C: instantiate stick 0602
static Weapon::WeaponBase *fn_8006566C(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x35, 1, &lbl_804AE3C0);
}

// fn_80065628: create item stick 0602
static Weapon::Item *fn_80065628() {
    return new Weapon::Item((void *)1, &lbl_804AE3E8);
}

/* Stick0603's callbacks (names inferred). */
// fn_800655D8: initialize stick 0603
static void fn_800655D8() {
    fn_803A953C("%s::Initialize\n", lbl_805E3DA0);
    fn_8006B50C(0x4B, 0);
    fn_8006B50C(0x4C, 0);
    fn_8005B760(0x36);
}

// fn_800655A8: finalize stick 0603
static void fn_800655A8() {
    fn_803A953C("%s::Finalize\n", lbl_805E3DA0);
}

// fn_800654F4: instantiate stick 0603
static Weapon::WeaponBase *fn_800654F4(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x36, 1, &lbl_804AE434);
}

// fn_800654B0: create item stick 0603
static Weapon::Item *fn_800654B0() {
    return new Weapon::Item((void *)1, &lbl_804AE474);
}

/* Stick0604's callbacks (names inferred). */
// fn_8006546C: initialize stick 0604
static void fn_8006546C() {
    fn_803A953C("%s::Initialize\n", lbl_805E3DA4);
    fn_8006B50C(0x4C, 0);
    fn_8005B760(0x37);
}

// fn_8006543C: finalize stick 0604
static void fn_8006543C() {
    fn_803A953C("%s::Finalize\n", lbl_805E3DA4);
}

// fn_80065388: instantiate stick 0604
static Weapon::WeaponBase *fn_80065388(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x37, 1, &lbl_804AE4A8);
}

// fn_80065344: create item stick 0604
static Weapon::Item *fn_80065344() {
    return new Weapon::Item((void *)1, &lbl_804AE4D0);
}

/* Stick0700's callbacks (names inferred). */
// fn_80065300: initialize stick 0700
static void fn_80065300() {
    fn_803A953C("%s::Initialize\n", lbl_805E3DA8);
    fn_8006B50C(0x4C, 0);
    fn_8005B760(0x38);
}

// fn_800652D0: finalize stick 0700
static void fn_800652D0() {
    fn_803A953C("%s::Finalize\n", lbl_805E3DA8);
}

// fn_8006521C: instantiate stick 0700
static Weapon::WeaponBase *fn_8006521C(const boost::weak_ptr<CharInfo> &owner) {
    return new Stick(owner, 0x38, 1, &lbl_804AE504);
}

// fn_800651D8: create item stick 0700
static Weapon::Item *fn_800651D8() {
    return new Weapon::Item((void *)1, &lbl_804AE52C);
}

UnkWeaponTaskInfo lbl_8051EFC4 = {
    lbl_805E3D50, fn_80067298, fn_80067268, 0, 0, 0x80, 0x00FA0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051EFE8 = {
    lbl_805E3D50, fn_800671B8, fn_80067178, 0, Span(1.0f), Span(5.0f), 6, 2,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F018 = {
    lbl_805E3D54, fn_80067134, fn_80067104, 0, 0, 0x80, 0x00FD0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F03C = {
    lbl_805E3D54, fn_80067054, fn_80067014, 0, Span(1.0f), Span(5.0f), 6, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F06C = {
    lbl_805E3D58, fn_80066FD0, fn_80066FA0, 0, 0, 0x80, 0x00FE0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F090 = {
    lbl_805E3D58, fn_80066EEC, fn_80066EA8, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F0C0 = {
    lbl_805E3D5C, fn_80066E58, fn_80066E28, 0, 0, 0x80, 0x00FF0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F0E4 = {
    lbl_805E3D5C, fn_80066D74, fn_80066D30, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F114 = {
    lbl_805E3D60, fn_80066CEC, fn_80066CBC, 0, 0, 0x80, 0x01000400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F138 = {
    lbl_805E3D60, fn_80066C08, fn_80066BC4, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F168 = {
    lbl_805E3D64, fn_80066B80, fn_80066B50, 0, 0, 0x80, 0x01010400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F18C = {
    lbl_805E3D64, fn_80066A9C, fn_80066A58, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F1BC = {
    lbl_805E3D68, fn_80066A08, fn_800669D8, 0, 0, 0x80, 0x01030400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F1E0 = {
    lbl_805E3D68, fn_80066924, fn_800668E0, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F210 = {
    lbl_805E3D6C, fn_8006689C, fn_8006686C, 0, 0, 0x80, 0x01040400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F234 = {
    lbl_805E3D6C, fn_800667B8, fn_80066774, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F264 = {
    lbl_805E3D70, fn_80066730, fn_80066700, 0, 0, 0x80, 0x01050400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F288 = {
    lbl_805E3D70, fn_8006664C, fn_80066608, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F2B8 = {
    lbl_805E3D74, fn_800665B8, fn_80066588, 0, 0, 0x80, 0x01060400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F2DC = {
    lbl_805E3D74, fn_800664D4, fn_80066490, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F30C = {
    lbl_805E3D78, fn_8006644C, fn_8006641C, 0, 0, 0x80, 0x01070400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F330 = {
    lbl_805E3D78, fn_80066368, fn_80066324, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F360 = {
    lbl_805E3D7C, fn_800662D4, fn_800662A4, 0, 0, 0x80, 0x01080400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F384 = {
    lbl_805E3D7C, fn_800661F0, fn_800661AC, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F3B4 = {
    lbl_805E3D80, fn_8006615C, fn_8006612C, 0, 0, 0x80, 0x01090400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F3D8 = {
    lbl_805E3D80, fn_80066078, fn_80066034, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F408 = {
    lbl_805E3D84, fn_80065FF0, fn_80065FC0, 0, 0, 0x80, 0x010B0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F42C = {
    lbl_805E3D84, fn_80065F0C, fn_80065EC8, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F45C = {
    lbl_805E3D88, fn_80065E84, fn_80065E54, 0, 0, 0x80, 0x010C0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F480 = {
    lbl_805E3D88, fn_80065DA0, fn_80065D5C, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F4B0 = {
    lbl_805E3D8C, fn_80065D0C, fn_80065CDC, 0, 0, 0x80, 0x010D0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F4D4 = {
    lbl_805E3D8C, fn_80065C28, fn_80065BE4, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F504 = {
    lbl_805E3D90, fn_80065B94, fn_80065B64, 0, 0, 0x80, 0x010E0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F528 = {
    lbl_805E3D90, fn_80065AB0, fn_80065A6C, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F558 = {
    lbl_805E3D94, fn_80065A28, fn_800659F8, 0, 0, 0x80, 0x010F0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F57C = {
    lbl_805E3D94, fn_80065944, fn_80065900, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F5AC = {
    lbl_805E3D98, fn_800658BC, fn_8006588C, 0, 0, 0x80, 0x01100400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F5D0 = {
    lbl_805E3D98, fn_800657D8, fn_80065794, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F600 = {
    lbl_805E3D9C, fn_80065750, fn_80065720, 0, 0, 0x80, 0x01110400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F624 = {
    lbl_805E3D9C, fn_8006566C, fn_80065628, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F654 = {
    lbl_805E3DA0, fn_800655D8, fn_800655A8, 0, 0, 0x80, 0x01120400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F678 = {
    lbl_805E3DA0, fn_800654F4, fn_800654B0, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F6A8 = {
    lbl_805E3DA4, fn_8006546C, fn_8006543C, 0, 0, 0x80, 0x01130400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F6CC = {
    lbl_805E3DA4, fn_80065388, fn_80065344, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};

UnkWeaponTaskInfo lbl_8051F6FC = {
    lbl_805E3DA8, fn_80065300, fn_800652D0, 0, 0, 0x80, 0x01140400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F720 = {
    lbl_805E3DA8, fn_8006521C, fn_800651D8, 0, Span(1.0f), Span(5.0f), 4, 3,
    0x2001, 0.0f, 0.0f, 0,
};
