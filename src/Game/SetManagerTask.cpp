/* SetManagerTask (class name from RTTI) and the set manager it ticks: the stage's placement records
 * ("set" data: stgNNNN/stgNNNN_cmn.dat plus the difficulty's and the ds1 file), the gadget owners
 * built from them, the lists of owners per switch number, and the table (setid.bin) of the gadget
 * types each stage uses. The manager is reached through a handle (fn_800C9B84 in
 * Game/SetAdapterState.cpp keeps it as a function-local static); its functions keep their address
 * names, as other units call them. Also here: the game state's initializer (fn_800CBB10), the
 * accessors of the switch bank and of the development defaults, and a byte fill. File name from
 * the class; every other name is inferred.
 *
 * Order: unlike most game units, the functions are defined in address order and compiled as they
 * are read ('#pragma defer_codegen off' below). Retail's .sbss, .bss, .sdata2 and .rodata of this
 * unit follow the functions' address order (the function-local statics, the destructor records,
 * the literals, the set file magic and the task name's string), while GC/2.7 makes function-local
 * statics when it reads a function and pools the literals of deferred functions only when it
 * compiles them, in reverse definition order; compiled at once in address order, both come out
 * as in retail. Inline functions still come out behind their first user, as retail has them. The
 * last two functions are compiled deferred so that the RTTI records come where retail has them
 * (see there). Retail's small-data sections also have holes that GC/2.7 does not leave; the
 * s_unused objects (kept by '#pragma force_active') fill them, and SetManagerTaskZeroOrder pools
 * 0.0f ahead of the magic. */
#define UNKPLACEMENT_800C9CD0_MEMBERS
#define UNKPLACEMENT_800C9CD0_CONSTRUCTORS
#include "Game/CharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/MathTypes.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "Game/SetAdapterState.h"
#include "Game/UnkSwitchBank_800CB69C.h"
#include "size_assert.h"
#include <stdio.h>
#include <string.h>

class SetAdapterEventArgs;
class UnkFileSystem_800371D8;
class UnkCameraManager_80009548;

extern "C" {
/* A 32-bit flag word (see Game/BASwitch.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);

/* Memory and files (see Game/TGameDefaultParam.cpp). */
UnkFileSystem_800371D8 *fn_800371D8(void);
void *fn_8004509C(UnkFileSystem_800371D8 *fileSystem, const char *path, u32 *size);
void *fn_80049B90(u32 size, int heap);
void fn_80049B34(void *block);
/* Byte order: size bytes as 32-bit words, and count records described by a format string. */
void fn_80043D0C(void *value, int size);
void fn_80043C58(void *data, const char *format, int count);
s32 fn_803AC8DC(const void *a, const void *b, u32 n); /* compares n bytes */

void fn_8040CE04(Vec3f *vector, const Vec3f *value); /* -= */

/* The task tree's layers and the camera manager (behaviour inferred). */
void *fn_8001C4F8(void);
void fn_801EB2C4(void *layers);
u8 fn_80177CF8(void);
void *fn_800122D4(void);
UnkCameraManager_80009548 *fn_80009548(void);
const Vec3f *fn_80010244(UnkCameraManager_80009548 *manager, int index);

/* The switch bank's two resets (Game/GadgetSwitch.cpp). */
void fn_80169174(UnkSwitchBank_800CB69C *bank);
void fn_801691F4(UnkSwitchBank_800CB69C *bank);

/* The placement owner (Game/SetAdapterState.cpp). */
void fn_800C99EC(UnkPlacement_800C9CD0 *owner);
void fn_800C9718(void);
void fn_800C96F4(void);
void fn_800C96CC(void);
void fn_800C96A4(void);

/* Parts of the game state set up by fn_800CBB10 (their units). */
void fn_8027DE0C(void *data);
void fn_8033709C(void *timer);
void fn_80206354(void *record);
void fn_80203890(void *record);
}

/* The gadget types (Game/GadgetModelInfo.cpp). */
extern GadgetClassDesc *lbl_8052B080[];


/* The development defaults (Game/TGameDefaultParam.cpp). */
class TGameDefaultParam {
  public:
    TGameDefaultParam();
    ~TGameDefaultParam();

    /* 0x0000 */ u8 field_0x0[0x2E0C];
};

/* The development defaults' instance pointer (Game/TGameDefaultParam.cpp). */
extern TGameDefaultParam *lbl_805EE2F0;

/* The owners of one switch number form a list: field_0x4 is the previous owner (the first owner's
 * is the last), field_0x8 the next. */
inline UnkPlacement_800C9CD0 *&PrevOf(UnkPlacement_800C9CD0 *owner) {
    return *reinterpret_cast<UnkPlacement_800C9CD0 **>(&owner->field_0x4);
}

inline UnkPlacement_800C9CD0 *&NextOf(UnkPlacement_800C9CD0 *owner) {
    return *reinterpret_cast<UnkPlacement_800C9CD0 **>(&owner->field_0x8);
}

/* The gadget type with this id. */
inline GadgetClassDesc *FindType(GadgetClassDesc **types, u32 id) {
    for (s32 i = 0; types[i] != 0; i++) {
        if (id == types[i]->typeId) {
            return types[i];
        }
    }
    return 0;
}


/* The index of the gadget type with this id, or -1. */
inline s32 FindTypeIndex(GadgetClassDesc **types, u16 id) {
    for (s32 i = 0; types[i] != 0; i++) {
        if (id == types[i]->typeId) {
            return i;
        }
    }
    return -1;
}

/* A 32-bit flag word (struct name unknown; see Game/BASwitch.cpp). */
struct UnkFlags_80014E04 {
    UnkFlags_80014E04() {
        fn_80014E04(&m_bits);
    }

    u32 m_bits;
};

/* A row of setid.bin: a gadget type and a bit per stage that uses it. */
struct SetIdEntry {
    /* 0x0 */ u32 m_type;
    /* 0x4 */ u32 m_stages[2];
};
SIZE_ASSERT(SetIdEntry, 0xC);

/* Whether a setid.bin row's gadget type is used in this stage. */
inline u32 UsesStage(const SetIdEntry &entry, int stage) {
    return entry.m_stages[stage / 32] & (1 << (31 - stage % 32));
}

/* A set file's header; the records and then their parameters follow it. */
struct SetFileHeader {
    /* 0x0 */ char m_magic[4];
    /* 0x4 */ u32 m_count;
    /* 0x8 */ u32 m_paramSize;
};

/* setid.bin's header; the rows follow it. */
struct SetIdHeader {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ s32 m_count;
};

/* The callback fn_800C9F68 calls for each owner; 0 stops the walk. */
typedef u32 (*SetOwnerCallback)(UnkPlacement_800C9CD0 *owner, SetAdapterEventArgs *args);

class UnkSetManager_800CAF90 {
  public:
    UnkSetManager_800CAF90();
    ~UnkSetManager_800CAF90();

    /* 0x000 */ s32 m_recordCount;
    /* 0x004 */ s32 m_typeCount;
    /* 0x008 */ s32 m_spawnedCount;
    /* 0x00C */ s32 m_idCount;
    /* 0x010 */ SetIdEntry *m_ids;
    /* 0x014 */ GadgetClassDesc **m_types;
    /* 0x018 */ UnkPlacement_800C9CD0 *m_owners;
    /* 0x01C */ UnkPlacement_800C9CD0 *m_heads[0x100];
    /* 0x41C */ UnkPlacementRecord_800C9CD0 *m_records;
    /* 0x420 */ u32 *m_params;
    /* 0x424 */ s32 m_paramSize;
    /* 0x428 */ UnkFlags_80014E04 m_flags;
};
SIZE_ASSERT(UnkSetManager_800CAF90, 0x42C);

/* The handle fn_800C9B84 returns. */
struct UnkObject_800C9B84 {
    /* 0x0 */ UnkSetManager_800CAF90 *m_manager;
    /* 0x4 */ u8 m_active;
};

/* Settings copied from the development defaults (struct name unknown). */
struct UnkDefaults_800CBA58 {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ u32 field_0x4;
    /* 0x8 */ u32 field_0x8;
};

struct UnkSettings_800CBBD0 {
    /* 0x00 */ u32 field_0x0;
    /* 0x04 */ u32 field_0x4;
    /* 0x08 */ u8 field_0x8;
    /* 0x0C */ u32 field_0xC;
    /* 0x10 */ float field_0x10;
    /* 0x14 */ u32 field_0x14;
    /* 0x18 */ float field_0x18;
    /* 0x1C */ u32 field_0x1C[2];
    /* 0x24 */ float field_0x24;
    /* 0x28 */ s32 field_0x28;
};

/* The game state (struct name unknown; as far as it is used here). */
struct UnkGameState_8057D6A0 {
    UnkGameState_8057D6A0() {}

    /* 0x000 */ u8 field_0x0[0x8];
    /* 0x008 */ u8 field_0x8;
    /* 0x009 */ u8 field_0x9;
    /* 0x00A */ u8 field_0xA;
    /* 0x00C */ UnkSettings_800CBBD0 field_0xC;
    /* 0x038 */ UnkDefaults_800CBA58 field_0x38;
    /* 0x044 */ u8 field_0x44[0x60 - 0x44];
    /* 0x060 */ u8 field_0x60[0x78 - 0x60];
    /* 0x078 */ s32 field_0x78;
    /* 0x07C */ u8 field_0x7C[3];
    /* 0x07F */ u8 field_0x7F;
    /* 0x080 */ u8 field_0x80;
    /* 0x081 */ u8 field_0x81;
    /* 0x082 */ u8 field_0x82;
    /* 0x083 */ u8 field_0x83[0x88 - 0x83];
    /* 0x088 */ u8 field_0x88[0xA8 - 0x88];
    /* 0x0A8 */ u8 field_0xA8[0xB2 - 0xA8];
    /* 0x0B2 */ u8 m_twoPlayer;
    /* 0x0B3 */ u8 field_0xB3[0xCC - 0xB3];
    /* 0x0CC */ u8 field_0xCC[0x125 - 0xCC];
    /* 0x125 */ u8 m_hard;
    /* 0x126 */ u8 field_0x126[0x148 - 0x126];
    /* 0x148 */ u8 field_0x148[3];
    /* 0x14B */ u8 field_0x14B[0x150 - 0x14B];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

/* The rumble setting's constructor (Game/SystemSettings.cpp), called by name on the game state's
 * member: a placement new would test the place for null first. */
extern "C" void __ct__28UnkVibrationSetting_80305AD8Fv(void *setting);

class UnkSoundSetting_80305B34 {
  public:
    void fn_80305B34();
};

class SetManagerTask : public Task {
  public:
    SetManagerTask(Task *parent);
    virtual ~SetManagerTask();
    virtual void Tick(float dt);

    static const char *lbl_805E4DA0;
};
SIZE_ASSERT(SetManagerTask, 0x28);

extern "C" {
void fn_800C9F68(UnkSetManager_800CAF90 *manager, SetOwnerCallback callback, SetAdapterEventArgs *args);
void fn_800CA048(UnkSetManager_800CAF90 *manager);
void fn_800CA070(UnkSetManager_800CAF90 *manager);
void fn_800CA098(UnkSetManager_800CAF90 *manager);
void fn_800CA0CC(UnkSetManager_800CAF90 *manager);
void fn_800CA194(UnkSetManager_800CAF90 *manager);
void fn_800CA1E0(UnkSetManager_800CAF90 *manager);
void fn_800CA258(UnkSetManager_800CAF90 *manager);
UnkPlacement_800C9CD0 *fn_800CA2A4(UnkSetManager_800CAF90 *manager, int id);
void fn_800CA2CC(UnkSetManager_800CAF90 *manager);
void fn_800CA338(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types);
void fn_800CA398(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types);
bool fn_800CA408(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types, int stage);
bool fn_800CA4F0(UnkSetManager_800CAF90 *manager, UnkPlacement_800C9CD0 *owner, const Vec3f *position);
bool fn_800CA588(UnkSetManager_800CAF90 *manager, UnkPlacement_800C9CD0 *owner, const Vec3f *position);
void fn_800CA644(UnkSetManager_800CAF90 *manager, const Vec3f *position, const Vec3f *position2);
void fn_800CA820(UnkSetManager_800CAF90 *manager, const Vec3f *position);
void fn_800CA9C8(UnkSetManager_800CAF90 *manager, int id, UnkPlacement_800C9CD0 *owner);
void fn_800CAA3C(UnkSetManager_800CAF90 *manager, int id);
void fn_800CAAC4(UnkSetManager_800CAF90 *manager);
void fn_800CAB08(UnkSetManager_800CAF90 *manager);
void fn_800CAB50(UnkSetManager_800CAF90 *manager);
bool fn_800CAC5C(UnkSetManager_800CAF90 *manager, const char *path);
bool fn_800CAD04(UnkSetManager_800CAF90 *manager, const char *path, u32 set, u32 clear);
bool fn_800CADBC(UnkSetManager_800CAF90 *manager, const char *path);
void fn_800CB244(char *buffer, int size, int stage);
void fn_800CB274(char *buffer, int size, int stage);
void fn_800CB2A4(char *buffer, int size, int stage);
void fn_800CB2D4(char *buffer, int size, int stage);
void fn_800CB304(SetIdEntry *entry);
void fn_800CB340(SetIdHeader *header);
void fn_800CB368(SetFileHeader *header);
void fn_800CB47C(UnkObject_800C9B84 *handle, SetOwnerCallback callback, SetAdapterEventArgs *args);
void fn_800CB4A8(UnkObject_800C9B84 *handle);
void fn_800CB4D8(UnkObject_800C9B84 *handle);
void fn_800CB508(UnkObject_800C9B84 *handle);
void fn_800CB534(UnkObject_800C9B84 *handle, int id, UnkPlacement_800C9CD0 *owner);
UnkPlacement_800C9CD0 *fn_800CB560(UnkObject_800C9B84 *handle, int id);
void fn_800CB594(UnkObject_800C9B84 *handle, float dt);
void fn_800CB654(UnkObject_800C9B84 *handle);
void fn_800CB758(UnkObject_800C9B84 *handle);
void fn_800CB798(UnkObject_800C9B84 *handle);
void fn_800CB7E0(UnkObject_800C9B84 *handle);
void fn_800CB820(UnkObject_800C9B84 *handle);
void fn_800CB86C(UnkObject_800C9B84 *handle, int stage, int stageBit);
UnkObject_800C9B84 *fn_800CB9A0(UnkObject_800C9B84 *handle, short flags);
UnkObject_800C9B84 *fn_800CBA08(UnkObject_800C9B84 *handle);
void fn_800CBB10(UnkGameState_8057D6A0 *state);

TGameDefaultParam *fn_800CBAA4(void);
UnkSwitchBank_800CB69C *fn_800CB6D0(void);
void fn_800CBA58(UnkDefaults_800CBA58 *defaults);
void fn_800CBBA8(u8 *flags);
void fn_800CBBD0(UnkSettings_800CBBD0 *settings);
void fn_800CBBFC(u8 *dest, u8 value, u32 count);
UnkObject_800C9B84 *fn_800C9B84(void);
}

/* The game state (defined below). */
extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* Clears the owners and gives each its record, then clears the records. */
inline void LinkOwners(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        fn_800C99EC(&manager->m_owners[i]);
        manager->m_owners[i].m_record = &manager->m_records[i];
    }
    memset(manager->m_records, 0, 0x800 * sizeof(UnkPlacementRecord_800C9CD0));
}

/* The switch bank (its class is Game/GadgetSwitch.cpp's; only its destructor is needed here). */
class UnkSwitchBank_800CB69C {
  public:
    ~UnkSwitchBank_800CB69C() {}

    /* 0x0 */ void *m_switches;
};

/* From here on each function is compiled as soon as it is read (see the top of the file). */
#pragma defer_codegen off

void fn_800C9F68(UnkSetManager_800CAF90 *manager, SetOwnerCallback callback, SetAdapterEventArgs *args) {
    if (*(s32 *)args >= 0) {
        u8 id = *(s32 *)args;
        for (s32 i = 0; i < 0x800; i++) {
            UnkPlacementRecord_800C9CD0 *record = manager->m_owners[i].m_record;
            if ((record->field_0x1C & 1) && id == record->m_switch) {
                if (!callback(&manager->m_owners[i], args)) {
                    return;
                }
            }
        }
    } else {
        for (s32 i = 0; i < 0x800; i++) {
            UnkPlacementRecord_800C9CD0 *record = manager->m_owners[i].m_record;
            if (record->field_0x1C & 1) {
                if (!callback(&manager->m_owners[i], args)) {
                    return;
                }
            }
        }
    }
}

void fn_800CA048(UnkSetManager_800CAF90 *manager) {
    fn_8006127C(&manager->m_flags.m_bits, 0);
}

void fn_800CA070(UnkSetManager_800CAF90 *manager) {
    fn_80014E1C(&manager->m_flags.m_bits, 0);
}

void fn_800CA098(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        if (manager->m_records[i].m_flags & 8) {
            manager->m_records[i].m_flags |= 0x200;
        }
    }
}

void fn_800CA0CC(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        u32 saved = manager->m_records[i].field_0x1C;
        if (saved & 0x200) {
            continue;
        }
        u32 flags = manager->m_records[i].m_flags;
        if (flags & 0x200) {
            continue;
        }
        if (saved & 0x400) {
            manager->m_records[i].m_flags = saved;
            manager->m_records[i].m_flags &= ~1;
        } else if (flags & 0x2000000) {
            manager->m_records[i].m_flags = saved;
            manager->m_records[i].m_flags |= 0x2000000;
        } else {
            manager->m_records[i].m_flags = saved;
            fn_800C9894(&manager->m_owners[i]);
        }
    }
    fn_800CAAC4(manager);
}

void fn_800CA194(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        manager->m_records[i].m_flags |= 4;
    }
    fn_801EB2C4(fn_8001C4F8());
}

void fn_800CA1E0(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        manager->m_records[i].m_flags = manager->m_records[i].field_0x1C;
    }
    for (s32 i = 0; i < 0x800; i++) {
        fn_800C9894(&manager->m_owners[i]);
    }
    fn_800CAAC4(manager);
}

void fn_800CA258(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        manager->m_records[i].m_flags |= 4;
    }
    fn_801EB2C4(fn_8001C4F8());
}

UnkPlacement_800C9CD0 *fn_800CA2A4(UnkSetManager_800CAF90 *manager, int id) {
    if (id >= 0 && id < 0x100) {
        return manager->m_heads[id];
    }
    return 0;
}

void fn_800CA2CC(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        UnkPlacement_800C9CD0 *owner = &manager->m_owners[i];
        if (owner->m_record != 0) {
            owner->m_type = FindTypeIndex(manager->m_types, owner->m_record->field_0x20);
        }
    }
}

void fn_800CA338(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types) {
    for (s32 i = 0; types[i] != 0; i++) {
        GadgetClassDesc *type = types[i];
        if ((type->field_0x1B & 1) && type->dropFiles != 0) {
            type->dropFiles();
        }
    }
}

void fn_800CA398(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types) {
    s32 count = 0;
    for (s32 i = 0; types[i] != 0; i++) {
        GadgetClassDesc *type = types[i];
        if ((type->field_0x1B & 1) && type->loadFiles != 0) {
            type->loadFiles();
        }
        count++;
    }
    manager->m_typeCount = count;
}

bool fn_800CA408(UnkSetManager_800CAF90 *manager, GadgetClassDesc **types, int stage) {
    if (manager->m_ids == 0) {
        return false;
    }
    for (s32 i = 0; types[i] != 0; i++) {
        types[i]->field_0x1B &= ~1;
    }
    for (s32 i = 0; i < manager->m_idCount; i++) {
        if (UsesStage(manager->m_ids[i], stage)) {
            GadgetClassDesc *type = FindType(types, manager->m_ids[i].m_type);
            if (type != 0) {
                type->field_0x1B |= 1;
            }
        }
    }
    return true;
}

bool fn_800CA4F0(UnkSetManager_800CAF90 *manager, UnkPlacement_800C9CD0 *owner, const Vec3f *position) {
    UnkPlacementRecord_800C9CD0 *record = owner->m_record;
    if ((record->m_flags & 2) || (record->m_flags & 0x20000)) {
        return false;
    }
    if (fn_800CA588(manager, owner, position)) {
        record->m_flags &= ~0x80040;
        manager->m_types[owner->m_type]->spawn(owner);
        return true;
    }
    return false;
}

bool fn_800CA588(UnkSetManager_800CAF90 *manager, UnkPlacement_800C9CD0 *owner, const Vec3f *position) {
    UnkPlacementRecord_800C9CD0 *record = owner->m_record;
    if (record->m_flags & 0x80800) {
        return true;
    }
    Vec3f offset(record->m_position.x, record->m_position.y, record->m_position.z);
    fn_8040CE04(&offset, position);
    float range = 10000.0f * (float)(record->m_range * record->m_range);
    return fn_8040CF2C(&offset) <= range;
}

void fn_800CA644(UnkSetManager_800CAF90 *manager, const Vec3f *position, const Vec3f *position2) {
    UnkPlacement_800C9CD0 *owner;
    UnkPlacementRecord_800C9CD0 *record;
    s32 i;
    if (manager->m_types == 0) {
        return;
    }
    owner = manager->m_owners;
    manager->m_spawnedCount = 0;
    for (i = 0; i < 0x800; i++, owner++) {
        record = owner->m_record;
        if (fn_80014E34(&manager->m_flags.m_bits, 0) && record != 0 && !(record->m_flags & 0x8000)) {
            continue;
        }
        if (record != 0 && (record->m_flags & 2)) {
            manager->m_spawnedCount++;
            continue;
        }
        u32 flags = record->m_flags;
        if (!(flags & 1)) {
            u32 saved = record->field_0x1C;
            if (saved & 1) {
                if (flags & 0x40) {
                    if (flags & 0x208) {
                        record->m_flags = saved;
                        record->m_flags |= (flags & 0x208) | 1;
                        record->m_flags &= ~0x40;
                    } else {
                        record->m_flags = saved;
                        record->m_flags |= 1;
                        record->m_flags &= ~0x40;
                    }
                    fn_800CAA3C(manager, record->m_switch);
                } else if (flags & 0x800000) {
                    record->m_flags = saved;
                    record->m_flags |= 1;
                    record->m_flags &= ~0x20040;
                    fn_800CAA3C(manager, record->m_switch);
                } else if (flags & 0x10000) {
                    if (!fn_800CA588(manager, owner, position) && !fn_800CA588(manager, owner, position2)) {
                        record->m_flags |= 0x40;
                    }
                }
            }
        } else if (owner->m_type >= 0) {
            if (!fn_800CA4F0(manager, owner, position)) {
                fn_800CA4F0(manager, owner, position2);
            }
        }
    }
}

void fn_800CA820(UnkSetManager_800CAF90 *manager, const Vec3f *position) {
    UnkPlacement_800C9CD0 *owner;
    UnkPlacementRecord_800C9CD0 *record;
    s32 i;
    if (manager->m_types == 0) {
        return;
    }
    owner = manager->m_owners;
    manager->m_spawnedCount = 0;
    for (i = 0; i < 0x800; i++, owner++) {
        record = owner->m_record;
        if (fn_80014E34(&manager->m_flags.m_bits, 0) && record != 0 && !(record->m_flags & 0x8000)) {
            continue;
        }
        if (record != 0 && (record->m_flags & 2)) {
            manager->m_spawnedCount++;
            continue;
        }
        u32 flags = record->m_flags;
        if (!(flags & 1)) {
            u32 saved = record->field_0x1C;
            if (saved & 1) {
                if (flags & 0x40) {
                    if (flags & 0x208) {
                        record->m_flags = saved;
                        record->m_flags |= (flags & 0x208) | 1;
                        record->m_flags &= ~0x40;
                    } else {
                        record->m_flags = saved;
                        record->m_flags |= 1;
                        record->m_flags &= ~0x40;
                    }
                    fn_800CAA3C(manager, record->m_switch);
                } else if (flags & 0x800000) {
                    record->m_flags = saved;
                    record->m_flags |= 1;
                    record->m_flags &= ~0x20040;
                    fn_800CAA3C(manager, record->m_switch);
                } else if (flags & 0x10000) {
                    if (!fn_800CA588(manager, owner, position)) {
                        record->m_flags |= 0x40;
                    }
                }
            }
        } else if (owner->m_type >= 0) {
            fn_800CA4F0(manager, owner, position);
        }
    }
}

void fn_800CA9C8(UnkSetManager_800CAF90 *manager, int id, UnkPlacement_800C9CD0 *owner) {
    if (owner == 0) {
        return;
    }
    UnkPlacement_800C9CD0 *prev = PrevOf(owner);
    if (prev == 0) {
        return;
    }
    if (manager->m_heads[id] == owner) {
        prev = PrevOf(manager->m_heads[id]);
        manager->m_heads[id] = NextOf(owner);
        if (manager->m_heads[id] != 0) {
            PrevOf(manager->m_heads[id]) = prev;
        }
    } else {
        NextOf(prev) = NextOf(owner);
        if (NextOf(owner) != 0) {
            PrevOf(NextOf(owner)) = PrevOf(owner);
        }
    }
    PrevOf(owner) = 0;
    NextOf(owner) = 0;
}

void fn_800CAA3C(UnkSetManager_800CAF90 *manager, int id) {
    manager->m_heads[id] = 0;
    for (int i = 0; i < 0x800; i++) {
        UnkPlacement_800C9CD0 *owner = &manager->m_owners[i];
        UnkPlacementRecord_800C9CD0 *record = owner->m_record;
        if ((record->m_flags & 1) && id == record->m_switch) {
            if (manager->m_heads[id] == 0) {
                manager->m_heads[id] = owner;
                PrevOf(owner) = owner;
                NextOf(owner) = 0;
            } else {
                UnkPlacement_800C9CD0 *last = PrevOf(manager->m_heads[id]);
                NextOf(last) = owner;
                PrevOf(owner) = last;
                NextOf(owner) = 0;
                PrevOf(manager->m_heads[id]) = owner;
            }
        }
    }
}

void fn_800CAAC4(UnkSetManager_800CAF90 *manager) {
    for (int i = 0; i < 0x100; i++) {
        fn_800CAA3C(manager, i);
    }
}

void fn_800CAB08(UnkSetManager_800CAF90 *manager) {
    if (manager->m_ids != 0) {
        fn_80049B34(manager->m_ids);
        manager->m_ids = 0;
    }
    manager->m_idCount = 0;
}

void fn_800CAB50(UnkSetManager_800CAF90 *manager) {
    for (s32 i = 0; i < 0x800; i++) {
        if (manager->m_records[i].field_0x1C & 0x200000) {
            fn_80049B34(manager->m_records[i].m_params);
            manager->m_records[i].m_params = 0;
            manager->m_records[i].m_paramSize = 0;
        }
    }
    memset(manager->m_records, 0, 0x800 * sizeof(UnkPlacementRecord_800C9CD0));
    for (s32 i = 0; i < 0x800; i++) {
        fn_800C99EC(&manager->m_owners[i]);
    }
    manager->m_recordCount = 0;
    manager->m_paramSize = 0;
    LinkOwners(manager);
}

bool fn_800CAC5C(UnkSetManager_800CAF90 *manager, const char *path) {
    u32 size;
    SetIdHeader *data = (SetIdHeader *)fn_8004509C(fn_800371D8(), path, &size);
    fn_800CB340(data);
    s32 bytes = data->m_count * sizeof(SetIdEntry);
    manager->m_idCount = data->m_count;
    manager->m_ids = (SetIdEntry *)fn_80049B90(bytes, 2);
    memcpy(manager->m_ids, data + 1, bytes);
    for (s32 i = 0; i < manager->m_idCount; i++) {
        fn_800CB304(&manager->m_ids[i]);
    }
    fn_80049B34(data);
    return true;
}

bool fn_800CAD04(UnkSetManager_800CAF90 *manager, const char *path, u32 set, u32 clear) {
    s32 first = manager->m_recordCount;
    if (fn_800CADBC(manager, path)) {
        for (s32 i = first; i < manager->m_recordCount; i++) {
            manager->m_records[i].m_flags |= set;
            manager->m_records[i].m_flags &= ~clear;
            manager->m_records[i].field_0x1C |= set;
            manager->m_records[i].field_0x1C &= ~clear;
        }
        return true;
    }
    return false;
}

/* Never called; the linker strips it. Compiled where it stands, it pools 0.0f (which the records'
 * constructor below uses) ahead of the set file magic, as in retail's .sdata2. */
void SetManagerTaskZeroOrder(float *out) {
    *out = 0.0f;
}

/* Never used: retail's .sdata2 has these four bytes between 0.0f and the magic. */
#pragma force_active on
static const u8 s_unused0[4] = {0};
#pragma force_active reset

/* The first four bytes of a set file. */
// lbl_805F30D8: set magic
static const char *const lbl_805F30D8 = "sky2";

bool fn_800CADBC(UnkSetManager_800CAF90 *manager, const char *path) {
    SetFileHeader *data = (SetFileHeader *)fn_8004509C(fn_800371D8(), path, 0);
    if (data != 0) {
        fn_800CB368(data);
        if (fn_803AC8DC(data, lbl_805F30D8, 4) != 0) {
            fn_80049B34(data);
            return false;
        }
        s32 first = manager->m_recordCount;
        s32 param = manager->m_paramSize;
        if (data->m_count != 0) {
            memcpy(&manager->m_records[first], data + 1, data->m_count * sizeof(UnkPlacementRecord_800C9CD0));
            manager->m_recordCount += data->m_count;
            static const char *s_format = "ffffffiisccii";
            fn_80043C58(&manager->m_records[first], s_format, data->m_count);
            for (s32 i = 0, count = data->m_count; i < count; i++) {
                manager->m_records[first + i].m_flags = manager->m_records[first + i].field_0x1C;
            }
        }
        if (data->m_paramSize != 0) {
            param /= 4;
            memcpy(&manager->m_params[param],
                   (u8 *)(data + 1) + data->m_count * sizeof(UnkPlacementRecord_800C9CD0),
                   data->m_paramSize);
            fn_80043D0C(&manager->m_params[param], data->m_paramSize);
            for (s32 i = 0, count = data->m_count; i < count; i++) {
                manager->m_records[first + i].m_params = &manager->m_params[param];
                s32 size = manager->m_records[first + i].m_paramSize;
                param += size / 4;
                manager->m_paramSize += size;
            }
        }
        fn_80049B34(data);
        fn_800CAAC4(manager);
        return true;
    }
    return false;
}

UnkSetManager_800CAF90::~UnkSetManager_800CAF90() {
    if (m_params != 0) {
        fn_80049B34(m_params);
        m_params = 0;
    }
    if (m_records != 0) {
        delete[] m_records;
        m_records = 0;
    }
    if (m_owners != 0) {
        delete[] m_owners;
        m_owners = 0;
    }
    m_types = 0;
    m_recordCount = 0;
    m_paramSize = 0;
}

UnkSetManager_800CAF90::UnkSetManager_800CAF90() {
    m_types = 0;
    m_recordCount = 0;
    m_paramSize = 0;
    m_spawnedCount = 0;
    m_owners = new UnkPlacement_800C9CD0[0x800];
    m_records = new UnkPlacementRecord_800C9CD0[0x800];
    m_params = (u32 *)fn_80049B90(0x10000, 2);
    fn_80014E10(&m_flags.m_bits);
    for (int i = 0; i < 0x100; i++) {
        m_heads[i] = 0;
    }
    LinkOwners(this);
}


void fn_800CB244(char *buffer, int size, int stage) {
    sprintf(buffer, "stg%04d/stg%04d_ds1.dat", stage, stage);
}

void fn_800CB274(char *buffer, int size, int stage) {
    sprintf(buffer, "stg%04d/stg%04d_hrd.dat", stage, stage);
}

void fn_800CB2A4(char *buffer, int size, int stage) {
    sprintf(buffer, "stg%04d/stg%04d_nrm.dat", stage, stage);
}

void fn_800CB2D4(char *buffer, int size, int stage) {
    sprintf(buffer, "stg%04d/stg%04d_cmn.dat", stage, stage);
}

void fn_800CB304(SetIdEntry *entry) {
    fn_80043D0C(&entry->m_type, 4);
    fn_80043D0C(entry->m_stages, 8);
}

void fn_800CB340(SetIdHeader *header) {
    fn_80043D0C(&header->m_count, 4);
}

void fn_800CB368(SetFileHeader *header) {
    static const char *s_format = "ccccii";
    fn_80043C58(header, s_format, 1);
}

/* Never used: retail's .sdata2 has these four bytes between the format and "Task", and its .sbss
 * these three behind the format's guard (one- and two-byte objects keep their own alignment). */
#pragma force_active on
static const u8 s_unused1[4] = {0};
static u8 s_unused2;
static u16 s_unused3;
#pragma force_active reset

const char *SetManagerTask::lbl_805E4DA0 = "SetManagerTask";

void SetManagerTask::Tick(float dt) {
    fn_800CB594(fn_800C9B84(), dt);
}

SetManagerTask::~SetManagerTask() {}

SetManagerTask::SetManagerTask(Task *parent) : Task(parent) {
    m_name = lbl_805E4DA0;
}

void fn_800CB47C(UnkObject_800C9B84 *handle, SetOwnerCallback callback, SetAdapterEventArgs *args) {
    if (handle->m_manager != 0) {
        fn_800C9F68(handle->m_manager, callback, args);
    }
}

void fn_800CB4A8(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA048(handle->m_manager);
    }
    fn_800C96A4();
}

void fn_800CB4D8(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA070(handle->m_manager);
    }
    fn_800C96CC();
}

void fn_800CB508(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA098(handle->m_manager);
    }
}

void fn_800CB534(UnkObject_800C9B84 *handle, int id, UnkPlacement_800C9CD0 *owner) {
    if (handle->m_manager != 0) {
        fn_800CA9C8(handle->m_manager, id, owner);
    }
}

UnkPlacement_800C9CD0 *fn_800CB560(UnkObject_800C9B84 *handle, int id) {
    if (handle->m_manager != 0) {
        return fn_800CA2A4(handle->m_manager, id);
    }
    return 0;
}

void fn_800CB594(UnkObject_800C9B84 *handle, float dt) {
    if (handle->m_active && handle->m_manager != 0 && fn_80177CF8() &&
        *(s32 *)((u8 *)fn_800122D4() + 0x10) == 0) {
        if (lbl_8057D6A0.m_twoPlayer) {
            const Vec3f *position = fn_80010244(fn_80009548(), 0);
            const Vec3f *position2 = fn_80010244(fn_80009548(), 1);
            fn_800CA644(handle->m_manager, position, position2);
        } else {
            const Vec3f *position = fn_80010244(fn_80009548(), 0);
            fn_800CA820(handle->m_manager, position);
        }
    }
}

void fn_800CB654(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA0CC(handle->m_manager);
        handle->m_active = 1;
    }
    fn_80169174(fn_800CB69C());
}

/* The switch bank (defined below). */
// lbl_805EE6F8: switch bank
extern UnkSwitchBank_800CB69C *lbl_805EE6F8;

UnkSwitchBank_800CB69C *fn_800CB69C(void) {
    if (lbl_805EE6F8 == 0) {
        lbl_805EE6F8 = fn_800CB6D0();
    }
    return lbl_805EE6F8;
}


/* The switch bank itself (a function-local static object). */
UnkSwitchBank_800CB69C *fn_800CB6D0(void) {
    static UnkSwitchBank_800CB69C s_bank;
    return &s_bank;
}

UnkSwitchBank_800CB69C *lbl_805EE6F8;

/* Never used: retail's .sbss has these four bytes behind the switch bank pointer. */
#pragma force_active on
static u32 s_unused4;
#pragma force_active reset

void fn_800CB758(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA194(handle->m_manager);
        handle->m_active = 0;
    }
}

void fn_800CB798(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA1E0(handle->m_manager);
        handle->m_active = 1;
    }
    fn_801691F4(fn_800CB69C());
}

void fn_800CB7E0(UnkObject_800C9B84 *handle) {
    if (handle->m_manager != 0) {
        fn_800CA258(handle->m_manager);
        handle->m_active = 0;
    }
}

void fn_800CB820(UnkObject_800C9B84 *handle) {
    fn_800CA338(handle->m_manager, lbl_8052B080);
    fn_800CAB50(handle->m_manager);
    fn_800CAB08(handle->m_manager);
    fn_800C96F4();
}

void fn_800CB86C(UnkObject_800C9B84 *handle, int stage, int stageBit) {
    char common[0x20];
    char hard[0x20];
    char normal[0x20];
    char ds1[0x20];
    fn_800C9718();
    fn_800CAC5C(handle->m_manager, "setid.bin");
    fn_800CA408(handle->m_manager, lbl_8052B080, stageBit);
    fn_800CB2D4(common, sizeof(common), stage);
    fn_800CADBC(handle->m_manager, common);
    if (lbl_8057D6A0.m_hard) {
        fn_800CB274(hard, sizeof(hard), stage);
        fn_800CAD04(handle->m_manager, hard, 0x4000, 0xB000);
    } else {
        fn_800CB2A4(normal, sizeof(normal), stage);
        fn_800CAD04(handle->m_manager, normal, 0x2000, 0xD000);
    }
    fn_800CB244(ds1, sizeof(ds1), stage);
    fn_800CAD04(handle->m_manager, ds1, 0x8000, 0x7000);
    fn_800CA398(handle->m_manager, lbl_8052B080);
    handle->m_manager->m_types = lbl_8052B080;
    fn_800CA2CC(handle->m_manager);
    handle->m_active = 1;
}

UnkObject_800C9B84 *fn_800CB9A0(UnkObject_800C9B84 *handle, short flags) {
    if (handle != 0) {
        if (handle->m_manager != 0) {
            delete handle->m_manager;
            handle->m_manager = 0;
        }
        handle->m_active = 0;
        if (flags > 0) {
            operator delete(handle);
        }
    }
    return handle;
}

UnkObject_800C9B84 *fn_800CBA08(UnkObject_800C9B84 *handle) {
    handle->m_manager = new UnkSetManager_800CAF90;
    handle->m_active = 1;
    return handle;
}

void fn_800CBA58(UnkDefaults_800CBA58 *defaults) {
    defaults->field_0x0 = ((UnkDefaults_800CBA58 *)fn_800CBAA4())->field_0x0;
    defaults->field_0x4 = ((UnkDefaults_800CBA58 *)fn_800CBAA4())->field_0x4;
    defaults->field_0x8 = ((UnkDefaults_800CBA58 *)fn_800CBAA4())->field_0x8;
}

/* Never used: retail's .bss has these four bytes between the two destructor records. */
#pragma force_active on
__declspec(section ".data") static u8 s_unused5[4];
#pragma force_active reset

TGameDefaultParam *fn_800CBAA4(void) {
    if (lbl_805EE2F0 == 0) {
        static TGameDefaultParam s_defaults;
        lbl_805EE2F0 = &s_defaults;
    }
    return lbl_805EE2F0;
}

/* Never used: retail's .sbss ends with these seven bytes. */
#pragma force_active on
static u8 s_unused6;
static u16 s_unused7;
static u32 s_unused8;
#pragma force_active reset

/* The game state. */
UnkGameState_8057D6A0 lbl_8057D6A0;

void fn_800CBB10(UnkGameState_8057D6A0 *state) {
    state->field_0x8 = 1;
    state->field_0x9 = 1;
    state->field_0xA = 1;
    fn_800CBA58(&state->field_0x38);
    fn_800CBBD0(&state->field_0xC);
    fn_8027DE0C(state->field_0x60);
    __ct__28UnkVibrationSetting_80305AD8Fv(state->field_0x7C);
    ((UnkSoundSetting_80305B34 *)&state->field_0x78)->fn_80305B34();
    state->field_0x7F = 1;
    state->field_0x80 = 1;
    state->field_0x81 = 0;
    state->field_0x82 = 0;
    fn_8033709C(state->field_0x88);
    fn_800CBBA8(state->field_0x148);
    fn_80206354(state->field_0xCC);
    fn_80203890(state->field_0xA8);
}

void fn_800CBBA8(u8 *flags) {
    fn_800CBBFC(flags, 0, 3);
}

/* The last two functions are compiled deferred, in reverse definition order, after every other
 * function: GC/2.7 makes the vtables' RTTI records ahead of that last batch, which puts "Task"
 * between the format above and 1.0f in .sdata2 as in retail. */
#pragma defer_codegen on


void fn_800CBBFC(u8 *dest, u8 value, u32 count) {
    for (; count != 0; count--) {
        *dest++ = value;
    }
}

void fn_800CBBD0(UnkSettings_800CBBD0 *settings) {
    settings->field_0x4 = 1;
    settings->field_0x8 = 0;
    settings->field_0x24 = 1.0f;
    settings->field_0x10 = 1.0f;
    settings->field_0x18 = 1.0f;
    settings->field_0x28 = 3;
}
