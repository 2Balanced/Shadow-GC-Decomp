/* DebugMissionClearCollision (class name from RTTI): the debug version of MissionClearCollision
 * (gadget type "DebugDebugMissionClearCollision"). It clears the mission of its side ("0:DK 1:NM
 * 2:HR 3:BOSS") when the first character comes within s_radius, and draws itself in the debug view
 * as a turning sphere with an "M" in the side's colour. File name inferred from the class. Method,
 * member and static names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). The unit's code reaches its .data and .bss
 * through one base address each, so the linker keeps those sections whole. */
#include "Game/CharInfo.h"
#include "Game/DebugDisp.h"
#include "Game/DebugDraw.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetUtil.h"

#include "Game/Mission.h"
#include "Game/TNumEdit.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

class UnkPlayerManager_8006D6A8;

/* What fn_80074470 returns (class unknown; see Game/Mission.cpp). */
struct UnkObject_80074470;

/* fn_8040CD74 called as returning a - b by value (see MissionClearCollision.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* A line segment's storage, built by fn_80020A20 (see Game/DebugDisp.h). */
struct UnkLineStorage {
    /* 0x00 */ Vec3f m_start;
    /* 0x0C */ Vec3f m_end;
};

extern "C" {
/* A character of the manager at fn_80074194 by index (see MissionClearCollision.cpp). */
boost::weak_ptr<CharInfo> fn_800A8C54(UnkCharaList_80074194 *manager, int index);
/* The manager and its entry by index (see MissionClearCollision.cpp). */
UnkPlayerManager_8006D6A8 *fn_8006D6A8(void);
boost::weak_ptr<Mission::Mission> fn_800740E4(UnkPlayerManager_8006D6A8 *manager, int index);
void fn_8016B2A4(Mission::Mission *player);
void fn_800C9B34(UnkPlacement_800C9CD0 *owner);
/* Ends the stage (behaviour inferred; see Game/Mission.cpp). */
UnkObject_80074470 *fn_80074470(void);
void fn_80175EEC(UnkObject_80074470 *object, int arg1, int arg2);

/* Draws a line (see DebugDisp.cpp; fn_80020A20, which builds one, is in Game/GadgetUtil.h). */
void fn_802E0AA0(const UnkDebugLine_80020A20 *line, const UnkColor_8040D2D8 *color, float width);
}

inline const Vec3f &Ref(const Vec3f &vector) {
    return vector;
}

/* A length (name inferred). As a call it is not a constant expression, so the statics below are
 * stored by the static initializer, as in retail (as in MissionClearCollision.cpp). */
inline float Span(float length) {
    return length;
}

/* Degrees to radians (name inferred). */
inline float ToRadian(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* The radius that clears the mission, the size of the "M", and the width of its lines. */
static const float lbl_805F05B0 = Span(10.0f);
static const float lbl_805F05B4 = Span(5.0f);
// lbl_805F05B8: width
static const float lbl_805F05B8 = Span(1.0f);

/* Nothing reads it (its meaning is unknown). */
// lbl_805845A0: unused
static Vec3f lbl_805845A0;

/* A vector filled in member by member (no constructor, so that the lines' constructor below has
 * no inline calls and is inlined into the static initializer; as in BlackDoomCtrlUnit.cpp). */
struct UnkVector {
    float x;
    float y;
    float z;
};

/* A line of the "M" (name inferred), built by fn_80020A20 in the static initializer. */
struct DebugMissionLine {
    DebugMissionLine(float y0, float x0, float y1, float x1) {
        UnkVector end;
        UnkVector start;
        end.x = x1;
        end.y = y1;
        end.z = 0.0f;
        start.x = x0;
        start.y = y0;
        start.z = 0.0f;
        fn_80020A20(this, (Vec3f *)&start, (Vec3f *)&end);
    }

    float m_start[3];
    float m_end[3];
};

static DebugMissionLine lbl_805845AC(-lbl_805F05B4, -lbl_805F05B4, lbl_805F05B4, -lbl_805F05B4);
static DebugMissionLine lbl_805845C4(lbl_805F05B4, -lbl_805F05B4, 0.0f, 0.0f);
static DebugMissionLine lbl_805845DC(0.0f, 0.0f, lbl_805F05B4, lbl_805F05B4);
static DebugMissionLine lbl_805845F4(lbl_805F05B4, lbl_805F05B4, -lbl_805F05B4, lbl_805F05B4);

/* The lines' and the sphere's colours of the dark, normal, hero and boss sides. */
static UnkColor_8040D2D8 lbl_805F05BC(0xC0, 0xE0, 0x10, 0x00);
static UnkColor_8040D2D8 lbl_805F05C0(0x80, 0xE0, 0x10, 0x00);
static UnkColor_8040D2D8 lbl_805F05C4(0xC0, 0xFF, 0xFF, 0x10);
static UnkColor_8040D2D8 lbl_805F05C8(0x80, 0xFF, 0xFF, 0x10);
static UnkColor_8040D2D8 lbl_805F05CC(0xC0, 0x35, 0xAD, 0xFF);
static UnkColor_8040D2D8 lbl_805F05D0(0x80, 0x35, 0xAD, 0xFF);
static UnkColor_8040D2D8 lbl_805F05D4(0xC0, 0xFF, 0xFF, 0xFF);
static UnkColor_8040D2D8 lbl_805F05D8(0x80, 0xFF, 0xFF, 0xFF);

/* How fast the "M" turns, in radians a second. */
static const float lbl_805F05DC = ToRadian(90.0f);

// lbl_80557BD4: line table
static DebugMissionLine *lbl_80557BD4[4] = {&lbl_805845AC, &lbl_805845C4, &lbl_805845DC, &lbl_805845F4};
// lbl_80557BE4: sphere colors
static UnkColor_8040D2D8 *lbl_80557BE4[4] = {&lbl_805F05C0, &lbl_805F05C8, &lbl_805F05D0,
                                                &lbl_805F05D8};
// lbl_80557BF4: line colors
static UnkColor_8040D2D8 *lbl_80557BF4[4] = {&lbl_805F05BC, &lbl_805F05C4, &lbl_805F05CC, &lbl_805F05D4};

class DebugMissionClearCollision : public Gadget {
  public:
    DebugMissionClearCollision(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~DebugMissionClearCollision();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    /* Creates the gadget under task layer 11. */
    static void fn_802C87C8(UnkPlacement_800C9CD0 *owner);

    /* Copies the owner's position, rotation and parameters into the gadget. */
    void fn_802C8564(UnkPlacement_800C9CD0 *owner);
    /* Draws the sphere and the "M" in the colour of its side. */
    void fn_802C846C();

    static const char *lbl_805EC058;

    /* 0x30 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x38 */ struct {
        u32 side; /* 0 dark, 1 normal, 2 hero, 3 boss */
    } m_params;
    /* 0x3C */ u32 pad_0x3C; /* the class size is a multiple of 8 */
};
SIZE_ASSERT(DebugMissionClearCollision, 0x40);

const char *DebugMissionClearCollision::lbl_805EC058 = "DebugMissionClearCollision";

DebugMissionClearCollision::DebugMissionClearCollision(Task *parent, UnkPlacement_800C9CD0 *owner)
    : Gadget(parent, owner) {
    m_name = lbl_805EC058;
    m_chara = fn_8015CD90(0x84, 4);
    fn_802C8564(owner);
}

DebugMissionClearCollision::~DebugMissionClearCollision() {}

extern "C" void fn_802C8820(void) {}

extern "C" void fn_802C881C(void) {}

void DebugMissionClearCollision::fn_802C87C8(UnkPlacement_800C9CD0 *owner) {
    new DebugMissionClearCollision(fn_801EB304(fn_8001C4F8(), 11), owner);
}

void DebugMissionClearCollision::vf_0x10(float dt) {
    boost::shared_ptr<CharInfo> character = fn_800A8C54(fn_80074194(), 0).lock();
    if (character.get() != 0) {
        Vec3f offset;

        fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                 &character->m_position, &m_chara->m_position));
        if (fn_8040CF50(&offset) < lbl_805F05B0) {
            u32 side = m_params.side;
            if (side == 3) {
                fn_80175EEC(fn_80074470(), 6, 0);
                fn_800C9B34(m_owner);
                m_flags |= 1;
                return;
            }
            boost::shared_ptr<Mission::Mission> player = fn_800740E4(fn_8006D6A8(), side).lock();
            if (player.get() != 0 && !player->IsState(1)) {
                player->fn_80337300();
                fn_8016B2A4(player.get());
                fn_800C9B34(m_owner);
                m_flags |= 1;
                return;
            }
        }
    }
    m_chara->m_rotation.y += lbl_805F05DC * dt;
    fn_802C846C();
}

void DebugMissionClearCollision::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    fn_802C8564(owner);
    fn_802C846C();
}

void DebugMissionClearCollision::fn_802C8564(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
}

void DebugMissionClearCollision::fn_802C846C() {
    fn_802E0E84(&m_chara->m_position, (const UnkDrawColor_802E0E84 *)lbl_80557BE4[m_params.side],
                lbl_805F05B0);
    Mtx34f matrix;
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    for (u32 i = 0; i < 4; i++) {
        UnkDebugLine_80020A20 line(*(UnkDebugLine_80020A20 *)lbl_80557BD4[i]);
        fn_800091D0(&line.m_start, &Ref(fn_8040B67C(&matrix, &line.m_start)));
        fn_800091D0(&line.m_end, &Ref(fn_8040B67C(&matrix, &line.m_end)));
        fn_802E0AA0(&line, lbl_80557BF4[m_params.side], lbl_805F05B8);
    }
}

static GadgetParamDesc lbl_80557C04[] = {
    {2, "0:DK 1:NM 2:HR 3:BOSS", 0, 0, 3, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {0},
};

GadgetClassDesc lbl_80557C54 = {
    "DebugDebugMissionClearCollision", fn_802C8820, fn_802C881C,
    DebugMissionClearCollision::fn_802C87C8, 0, 0, 0x2592, 1, 0, 10, lbl_80557C04,
};

/* Never used: retail's .bss ends with 0x114 bytes nothing references (0x8058460C); kept so that the
 * sections after it keep their places (wave 51). */
#pragma force_active on
// lbl_8058460C: unused bss
static u8 lbl_8058460C[0x114];
#pragma force_active reset

/* Then the stage information the adventure modes fill and read (Game/AdvBattleMode.cpp,
 * Game/AdvSelectMode.cpp, Game/AdvStoryLibrary.cpp, Game/AdvSynopsis.cpp, Game/AdvTitle.cpp,
 * Game/FlashbackAction.cpp and the stage sequences). Nothing in this unit uses it; it is placed
 * here because it follows the unused bytes, and could start a .bss of its own as well (wave 51).
 * Name unknown. */
s32 lbl_80584720[0x230 / 4];
