/* EnemyParamCommon (class name from RTTI; Game/Enemy.h): the parameter part of an enemy, which
 * hands out the enemy's values from tables indexed by its type (Enemy::m_type): its kind, the files
 * of its resources (Game/EnemyTypeData.cpp), the bone its effects hang from, its body, movement and
 * jump values and the bones it can be hit at. Its motion sequences default to a one-step table. File
 * name inferred from the class. Names marked "(name inferred)" are not original. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first).
 *
 * The slots that call out (0x0C to 0x18 and 0x38) match since wave 40 as const members: retail
 * loads m_enemy's base pointer above the store of the link register, which GC/2.7 does only when
 * the object read is const (EnemyParaFunc's slots are const too). The float slots that read past a
 * record's first value (0x24 to 0x2C, 0x34 and 0x68) match since wave 41: retail keeps the enemy
 * in r4 and builds the table's address in r3, which GC/2.7 does with the enemy in a named copy and
 * copy propagation off for the slot (probes/Game_EnemyParamCommon_W41.py; every earlier form,
 * probes/Game_EnemyParamCommon*.py, swapped the two). */
#include "Game/Enemy.h"
#include "Game/MotionSequenceModule.h"
#include <dolphin/types.h>

/* The enemies' resource files and a count by enemy type (Game/EnemyTypeData.cpp). */
extern const char *const lbl_804CBF2C[15][4];
extern "C" s32 fn_801A04C0(int type);

extern "C" {
/* The resource loader and a value of a slot (see Game/BkLarva.cpp). */
void *fn_800122D4(void);
int fn_80012608(void *loader, int slot, int kind);
}

/* The values the tables hold (names inferred). */
struct EnemyBodyParam {
    /* 0x00 */ float m_radius;
    /* 0x04 */ float field_0x4;
    /* 0x08 */ float m_floorOffset;
    /* 0x0C */ float m_height;
    /* 0x10 */ float field_0x10;
    /* 0x14 */ float field_0x14;
};

struct EnemyMoveParam {
    /* 0x00 */ float field_0x0;
    /* 0x04 */ float field_0x4;
    /* 0x08 */ float field_0x8;
    /* 0x0C */ float field_0xC;
    /* 0x10 */ float field_0x10;
    /* 0x14 */ float field_0x14;
    /* 0x18 */ float m_gravity;
};

struct EnemyJumpParam {
    /* 0x00 */ float m_speed;
    /* 0x04 */ float m_height;
    /* 0x08 */ float field_0x8;
};

struct EnemyHitBone {
    /* 0x00 */ s32 m_bone;
    /* 0x04 */ u32 m_flags;
};

/* The motion sequences an enemy starts with: one sequence of one step (names inferred). */
// lbl_805F5800: default steps
static const MotionSequenceStep lbl_805F5800[] = {{1, -1, -1, 0, 0}};
// lbl_805F5808: default sequences
static const MotionSequence lbl_805F5808[] = {{lbl_805F5800, 1, 0}};
// lbl_805F5810: default sequence table
static const MotionSequenceTable lbl_805F5810 = {lbl_805F5808, 1};

/* The enemies' kinds, by enemy type: 0 GUN, 2 Black Arms, 1 Eggman (name inferred). */
// lbl_804CC260: kinds
static const s32 lbl_804CC260[15] = {0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1};

/* The bone the enemies' effects and target hang from, by enemy type (name inferred). */
// lbl_804CC29C: bones
static const s16 lbl_804CC29C[15] = {40, 1000, 3201, 10, 10, 10, 3151, 4101, 3007, 2000, 5000, 10, 10, 10, 10};

/* The bodies' sizes, by enemy type (names inferred). */
// lbl_804CC2BC: bodies
static const EnemyBodyParam lbl_804CC2BC[15] = {
    {7.0f, 22.0f, 0.0f, 10.0f, 5.0f, 4.0f}, /* GUN_SOLDIER */
    {15.0f, 22.0f, -8.0f, 0.0f, 9.0f, 8.0f}, /* GUN_BEETLE */
    {20.0f, 40.0f, 0.0f, 0.0f, 20.0f, 18.0f}, /* GUN_BIGFOOT */
    {18.0f, 30.0f, 0.0f, 0.0f, 15.0f, 12.0f}, /* GUN_ROBOT */
    {15.0f, 50.0f, 0.0f, 20.0f, 13.0f, 12.0f}, /* BK_GIANT */
    {10.0f, 30.0f, 0.0f, 20.0f, 7.0f, 6.0f}, /* BK_SOLDIER */
    {15.0f, 20.0f, -4.0f, 0.0f, 5.0f, 7.0f}, /* BK_WINGLARGE */
    {10.0f, 15.0f, -4.0f, 0.0f, 3.0f, 4.0f}, /* BK_WINGSMALL */
    {10.0f, 40.0f, 0.0f, 0.0f, 10.0f, 10.0f}, /* BK_WORM */
    {8.0f, 10.0f, 0.0f, 0.0f, 8.0f, 8.0f}, /* BK_LARVA */
    {8.0f, 10.0f, 0.0f, 0.0f, 12.0f, 12.0f}, /* BK_CHAOS */
    {8.0f, 40.0f, 0.0f, 15.0f, 8.0f, 7.0f}, /* BK_NINJA */
    {12.0f, 24.0f, 0.0f, 12.0f, 8.0f, 8.0f}, /* EGG_PAWN */
    {12.0f, 24.0f, 0.0f, 12.0f, 8.0f, 8.0f}, /* EGG_PIERROT */
    {7.0f, 20.0f, 0.0f, 5.0f, 3.0f, 3.0f}, /* EGG_SHADOWANDROID */
};

/* The movement values, by enemy type (names inferred; Game/BkLarva.cpp reads the table by its
 * address name). */
extern const EnemyMoveParam lbl_804CC424[15] = {
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 6.0f, 120.0f}, /* GUN_SOLDIER */
    {50.0f, 50.0f, 50.0f, 50.0f, 50.0f, 3.0f, 0.0f}, /* GUN_BEETLE */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 1.0f, 120.0f}, /* GUN_BIGFOOT */
    {50.0f, 50.0f, 50.0f, 0.0f, 0.0f, 3.0f, 120.0f}, /* GUN_ROBOT */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 3.0f, 120.0f}, /* BK_GIANT */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 6.0f, 120.0f}, /* BK_SOLDIER */
    {50.0f, 50.0f, 50.0f, 50.0f, 50.0f, 6.0f, 0.0f}, /* BK_WINGLARGE */
    {50.0f, 50.0f, 50.0f, 50.0f, 50.0f, 6.0f, 0.0f}, /* BK_WINGSMALL */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 6.0f, 120.0f}, /* BK_WORM */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 6.0f, 120.0f}, /* BK_LARVA */
    {10.0f, 10.0f, 10.0f, 0.0f, 0.0f, 8.0f, 0.0f}, /* BK_CHAOS */
    {50.0f, 50.0f, 50.0f, 0.0f, 0.0f, 6.0f, 120.0f}, /* BK_NINJA */
    {50.0f, 50.0f, 50.0f, 0.0f, 0.0f, 3.0f, 120.0f}, /* EGG_PAWN */
    {50.0f, 50.0f, 50.0f, 0.0f, 0.0f, 3.0f, 120.0f}, /* EGG_PIERROT */
    {50.0f, 50.0f, 50.0f, 0.0f, 0.0f, 3.0f, 120.0f}, /* EGG_SHADOWANDROID */
};

/* A value by enemy type (meaning unknown; name inferred). */
// lbl_804CC5C8: values
static const float lbl_804CC5C8[15] = {2.0f, 2.0f, 18.0f, 8.0f, 24.0f, 4.0f, 6.0f, 2.0f, 12.0f, 1.0f, 1.0f, 16.0f, 4.0f, 10.0f, 8.0f};

/* The jumps, by enemy type (names inferred; Game/BkLarva.cpp reads the table by its address
 * name). */
extern const EnemyJumpParam lbl_804CC604[15] = {
    {50.0f, 1.3f, 1.0f}, /* GUN_SOLDIER */
    {2.0f, 2.0f, 1.0f}, /* GUN_BEETLE */
    {0.0f, 0.0f, 0.0f}, /* GUN_BIGFOOT */
    {0.0f, 0.0f, 0.0f}, /* GUN_ROBOT */
    {0.0f, 0.0f, 0.0f}, /* BK_GIANT */
    {50.0f, 1.3f, 1.0f}, /* BK_SOLDIER */
    {0.0f, 0.0f, 1.0f}, /* BK_WINGLARGE */
    {0.0f, 0.0f, 1.0f}, /* BK_WINGSMALL */
    {0.0f, 0.0f, 0.0f}, /* BK_WORM */
    {50.0f, 1.2f, 1.0f}, /* BK_LARVA */
    {0.0f, 0.0f, 0.0f}, /* BK_CHAOS */
    {50.0f, 1.3f, 1.0f}, /* BK_NINJA */
    {40.0f, 1.2f, 1.0f}, /* EGG_PAWN */
    {0.0f, 0.0f, 0.0f}, /* EGG_PIERROT */
    {50.0f, 1.3f, 1.0f}, /* EGG_SHADOWANDROID */
};

/* The bones the enemies can be hit at, by enemy type: lists of a bone and the attack flags that
 * hit it, each ended by -1 (meanings and names inferred). The lists are defined in this order. */
// lbl_804CC6B8: hit bones gun soldier
static const EnemyHitBone lbl_804CC6B8[] = {{40, 0xC80}, {-1, 0x0}};
// lbl_804CC6C8: hit bones bk soldier
static const EnemyHitBone lbl_804CC6C8[] = {{10, 0xC80}, {-1, 0x0}};
// lbl_804CC6D8: hit bones egg pawn
static const EnemyHitBone lbl_804CC6D8[] = {{10, 0xC80}, {-1, 0x0}};
// lbl_804CC6E8: hit bones gun beetle
static const EnemyHitBone lbl_804CC6E8[] = {{1000, 0xC80}, {-1, 0x0}};
// lbl_804CC6F8: hit bones bk wingsmall
static const EnemyHitBone lbl_804CC6F8[] = {{4101, 0xC80}, {-1, 0x0}};
// lbl_804CC708: hit bones bk winglarge
static const EnemyHitBone lbl_804CC708[] = {{3151, 0xC80}, {-1, 0x0}};
// lbl_804CC718: hit bones bk larva
static const EnemyHitBone lbl_804CC718[] = {{2000, 0xC80}, {-1, 0x0}};
// lbl_804CC728: hit bones gun robot
static const EnemyHitBone lbl_804CC728[] = {{30, 0x1400}, {10, 0x800}, {-1, 0x0}};
// lbl_804CC740: hit bones gun bigfoot
static const EnemyHitBone lbl_804CC740[] = {{9000, 0x1400}, {3201, 0x800}, {-1, 0x0}};
// lbl_804CC758: hit bones bk worm
static const EnemyHitBone lbl_804CC758[] = {{3007, 0xC80}, {3007, 0x1000}, {-1, 0x0}};
// lbl_804CC770: hit bones bk giant
static const EnemyHitBone lbl_804CC770[] = {{30, 0x1400}, {10, 0x800}, {-1, 0x0}};
// lbl_804CC788: hit bones bk chaos
static const EnemyHitBone lbl_804CC788[] = {{5000, 0xC80}, {-1, 0x0}};
// lbl_804CC798: hit bones bk ninja
static const EnemyHitBone lbl_804CC798[] = {{30, 0x1400}, {10, 0x800}, {-1, 0x0}};
// lbl_804CC7B0: hit bones egg pierrot
static const EnemyHitBone lbl_804CC7B0[] = {{10, 0x480}, {-1, 0x0}};
// lbl_804CC7C0: hit bones egg shadowandroid
static const EnemyHitBone lbl_804CC7C0[] = {{10, 0xC80}, {-1, 0x0}};

// lbl_8053AA40: hit bones
static const EnemyHitBone *lbl_8053AA40[15] = {
    lbl_804CC6B8,
    lbl_804CC6E8,
    lbl_804CC740,
    lbl_804CC728,
    lbl_804CC770,
    lbl_804CC6C8,
    lbl_804CC708,
    lbl_804CC6F8,
    lbl_804CC758,
    lbl_804CC718,
    lbl_804CC788,
    lbl_804CC798,
    lbl_804CC6D8,
    lbl_804CC7B0,
    lbl_804CC7C0,
};

/* A motion by enemy type (EnemyBaseAI plays it; name inferred). */
static const u16 lbl_804CC7D0[15] = {48, 3, 0, 12, 0, 22, 6, 5, 8, 0, 0, 5, 22, 8, 1};

EnemyParamCommon::EnemyParamCommon() {
    field_0x8 = reinterpret_cast<int>(&lbl_805F5810);
}

EnemyParamCommon::~EnemyParamCommon() {}

int EnemyParamCommon::vfPara_0x08() {
    return lbl_804CC260[m_enemy->m_type];
}

/* The enemy's type (name inferred). An empty inline call keeps it out of line, as retail has it. */
inline void UnkEnemyParamNothing() {}
// fn_801A642C: enemy type of
inline s32 fn_801A642C(Enemy *enemy) {
    UnkEnemyParamNothing();
    return enemy->m_type;
}

/* The enemy's resource files (names inferred from Game/EnemyTypeData.cpp). */
int EnemyParamCommon::vfPara_0x0C() const {
    return reinterpret_cast<int>(lbl_804CBF2C[fn_801A642C(m_enemy)][0]);
}

int EnemyParamCommon::vfPara_0x10() const {
    s32 type = fn_801A642C(m_enemy);
    return reinterpret_cast<int>(lbl_804CBF2C[type][1]);
}

int EnemyParamCommon::vfPara_0x14() const {
    s32 type = fn_801A642C(m_enemy);
    return reinterpret_cast<int>(lbl_804CBF2C[type][2]);
}

int EnemyParamCommon::vfPara_0x18() const {
    s32 type = fn_801A642C(m_enemy);
    return reinterpret_cast<int>(lbl_804CBF2C[type][3]);
}

int EnemyParamCommon::vfPara_0x38() const {
    return fn_801A04C0(m_enemy->m_type);
}

int EnemyParamCommon::vfPara_0x3C() {
    return lbl_804CC29C[m_enemy->m_type];
}

int EnemyParamCommon::vfPara_0x1C() {
    return reinterpret_cast<int>(&lbl_804CC2BC[m_enemy->m_type]);
}

float EnemyParamCommon::vfPara_0x20() {
    return lbl_804CC424[m_enemy->m_type].field_0x0;
}

#pragma opt_propagation off
float EnemyParamCommon::vfPara_0x24() {
    Enemy *enemy = m_enemy;
    return lbl_804CC424[enemy->m_type].field_0x4;
}
#pragma opt_propagation reset

#pragma opt_propagation off
float EnemyParamCommon::vfPara_0x28() {
    Enemy *enemy = m_enemy;
    return lbl_804CC424[enemy->m_type].field_0x8;
}
#pragma opt_propagation reset

#pragma opt_propagation off
float EnemyParamCommon::vfPara_0x2C() {
    Enemy *enemy = m_enemy;
    return lbl_804CC424[enemy->m_type].field_0xC;
}
#pragma opt_propagation reset

float EnemyParamCommon::vfPara_0x30() {
    return lbl_804CC424[m_enemy->m_type].field_0x0;
}

#pragma opt_propagation off
float EnemyParamCommon::vfPara_0x34() {
    Enemy *enemy = m_enemy;
    return lbl_804CC424[enemy->m_type].field_0x14;
}
#pragma opt_propagation reset

#pragma opt_propagation off
float EnemyParamCommon::vfPara_0x68() {
    Enemy *enemy = m_enemy;
    return lbl_804CC424[enemy->m_type].m_gravity;
}
#pragma opt_propagation reset

float EnemyParamCommon::vfPara_0x6C() {
    return lbl_804CC5C8[m_enemy->m_type];
}

int EnemyParamCommon::vfPara_0x70() {
    return reinterpret_cast<int>(&lbl_804CC604[m_enemy->m_type]);
}

int EnemyParamCommon::vfPara_0x74() {
    return reinterpret_cast<int>(lbl_8053AA40[m_enemy->m_type]);
}

/* The motion EnemyBaseAI plays for enemy type type; the Shadow android's comes from its resources
 * (name inferred). */
extern "C" u16 fn_801A61E4(int type) {
    if (type == 14) {
        return fn_80012608(fn_800122D4(), 0x15, 7);
    }
    return lbl_804CC7D0[type];
}
