#ifndef GAME_PJSEVENTACTIONSCENE_H
#define GAME_PJSEVENTACTIONSCENE_H

/* The event scene (TPjsEventActionScene, class name from RTTI) and the parts it plays: the event
 * models, their prop and character lists and the event camera. The range 0x8016F67C to 0x80172F48
 * holds six translation units (wave 52: each has its own copies of equal constants in .sdata2 and
 * its data sections end 8-aligned): Game/UnkEventModel_80170A9C.cpp, Game/PjsEventActionScene.cpp,
 * Game/UnkEventCamera_80171F80.cpp, Game/UnkEventPropList_8017251C.cpp,
 * Game/UnkEventCharaList_80172D4C.cpp and Game/UnkEventState_80172EE8.cpp. Class names other than
 * TPjsEventActionScene and TPjsEventActionData are not original. */
#include <cstdio>
#include <cstring>

#include "Effect/System/EffectElement.h"
#include "Game/CameraModeUser.h"
#include "Game/ExternalCameraRequest.h"
#include "Game/MathTypes.h"
#include "Game/Task.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using SonicteamUSA::System::Camera::CameraMode;
using SonicteamUSA::System::Camera::CameraModeUser;

extern "C" {
typedef struct RwV3d {
    float x;
    float y;
    float z;
} RwV3d;

typedef struct RwMatrix {
    /* 0x00 */ RwV3d right;
    /* 0x0C */ u32 flags;
    /* 0x10 */ RwV3d up;
    /* 0x1C */ u32 pad1;
    /* 0x20 */ RwV3d at;
    /* 0x2C */ u32 pad2;
    /* 0x30 */ RwV3d pos;
    /* 0x3C */ u32 pad3;
} RwMatrix;

typedef struct RwObject {
    u8 type;
    u8 subKind;
    u8 flags;
    u8 privateFlags;
    void *parent;
} RwObject;

typedef struct RwFrame {
    /* 0x00 */ RwObject object;
    /* 0x08 */ u8 field_0x8[0x10 - 0x8];
    /* 0x10 */ RwMatrix modelling;
} RwFrame;

typedef struct RpClump {
    /* 0x00 */ RwObject object; /* the parent is the clump's frame */
} RpClump;

typedef struct RpAtomic RpAtomic;
typedef RpAtomic *(*RpAtomicCallBack)(RpAtomic *atomic, void *data);

typedef struct RwRGBA {
    u8 red;
    u8 green;
    u8 blue;
    u8 alpha;
} RwRGBA;

typedef struct _stMtnPlayWork _stMtnPlayWork;
}

/* The game state (struct name unknown; see Game/CityBombSmall.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x50];
    /* 0x050 */ s32 m_frameRate; /* (name inferred) */
    /* 0x054 */ u8 field_0x54[0x150 - 0x54];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The stage (class name unknown; fn_8003A840 returns it): the world of each layer (see
 * Game/NpcMotion.cpp), and the names of the event characters' models (name inferred). */
struct UnkCharaName_8051D208 {
    /* 0x00 */ const char *m_name;
    /* 0x04 */ u8 field_0x4[0x18 - 0x4];
};

extern UnkCharaName_8051D208 lbl_8051D208[];

class UnkStage_8003A840 {
  public:
    void *fn_800593D0(int layer);
    /* The model name of character index (name inferred). */
    const char *GetCharaName(int index) {
        return lbl_8051D208[index].m_name;
    }
};

/* The clumps' frame effects (see Game/ClumpFrameEffects.cpp). */
class UnkFrameEffects_803284B4 {
  public:
    UnkFrameEffects_803284B4();
    s32 fn_80328344(RpClump *clump);
    void fn_80328290();
};

/* A loaded clump's animation updater (see Game/GadgetModelInfo.cpp). */
class UnkClumpUpdater_80015A7C {
  public:
    UnkClumpUpdater_80015A7C(RpClump *clump, _stMtnPlayWork *motion);
    ~UnkClumpUpdater_80015A7C();

    /* 0x00 */ u8 field_0x0[0x1C];
};

/* A .ONE archive (class name unknown): its header's file count, and whether it is busy (names
 * inferred). Its constructor (0x8004CFB0) and deleting destructor (0x8004CF68) are out of line. */
struct UnkOneHeader_8004CFB0 {
    /* 0x00 */ u8 field_0x0[0x10];
    /* 0x10 */ s32 m_count;
};

struct UnkOneFile_8004CFB0 {
    /* 0x00 */ u8 field_0x0[0x34];
    /* 0x34 */ UnkOneHeader_8004CFB0 *m_header;
    /* 0x38 */ u8 field_0x38[0x54 - 0x38];
    /* 0x54 */ s32 m_busy;
    /* 0x58 */
};

/* The .CEN file (see Game/CenFile.cpp). */
class UnkCenFile_80329514 {
  public:
    UnkCenFile_80329514();
    ~UnkCenFile_80329514();

    /* 0x00 */ char m_name[0x40];
    /* 0x40 */ s32 m_state; /* 1 loading, 2 loaded */
    /* 0x44 */ u8 field_0x44[0x108 - 0x44];
};

/* The .SNN file of the unit at 0x80228104 (class and meaning unknown; constructor 0x802289B0,
 * destructor 0x80228968). Its other functions keep their fn_ names. */
class UnkSnnFile_802289B0 {
  public:
    UnkSnnFile_802289B0();
    ~UnkSnnFile_802289B0();

    /* 0x00 */ u8 field_0x0[0x54];
};

extern "C" {
void fn_8022890C(UnkSnnFile_802289B0 *file);
bool fn_80228874(UnkSnnFile_802289B0 *file);
bool fn_8022887C(UnkSnnFile_802289B0 *file, UnkOneFile_8004CFB0 *archive, int index);
void fn_80228844(UnkSnnFile_802289B0 *file, float time);
}

/* The name table (defined below, before the event models). */
class UnkNameTable_802DFC7C;

/* The motion heap (class name unknown; constructed by 0x800151EC, destroyed by 0x80015160). */
class UnkMotionHeap_800151EC;

extern "C" {
/* RenderWare: RpClumpForAllAtomics, RpClumpClone, RpClumpDestroy, the world of a clump and
 * removing and adding it (see Game/GadgetModelInfo.cpp), RwFrameUpdateObjects, RwFrameTranslate and
 * RwMatrixTransform (behaviour inferred). */
RpClump *fn_80456C54(RpClump *clump, RpAtomicCallBack callBack, void *data);
RpClump *fn_80457090(RpClump *clump);
void fn_80457468(RpClump *clump);
void *fn_8046256C(RpClump *clump);
void fn_804623EC(void *world, RpClump *clump);
void fn_804622FC(void *world, RpClump *clump);
RwFrame *fn_8048722C(RwFrame *frame);
RwFrame *fn_804875B0(RwFrame *frame, const Vec3f *offset, int combine);
RwMatrix *fn_8047F72C(RwMatrix *matrix, const RwMatrix *transform, int combine);
/* An atomic's alpha, and resetting it (behaviour inferred). */
void fn_80444630(RpAtomic *atomic, float alpha);
void fn_804443A0(RpAtomic *atomic, void *data);
/* The frame of a clump's frame tree with a name (behaviour inferred). */
RwFrame *fn_80038E84(RwFrame *frame, const char *name);
/* A clump's colour, and a clump's draw setup (behaviour inferred). */
void fn_80037B84(RpClump *clump, const RwRGBA *color);
void fn_8003815C(RpClump *clump);
void *fn_80038FEC(RpClump *clump, int arg1);
/* The stage (see above). */
UnkStage_8003A840 *fn_8003A840(void);
UnkFrameEffects_803284B4 *fn_8016F990(void);

/* Motions (see Game/NpcMotion.cpp; behaviour inferred). */
_stMtnPlayWork *fn_8041B908(void *dictionary, int arg1);
void fn_8041B884(_stMtnPlayWork *work);
void fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);
void fn_80416E20(_stMtnPlayWork *work, int arg1, float frame);
void fn_80415EA4(_stMtnPlayWork *work);
void *fn_80415E70(_stMtnPlayWork *work, int id);
void fn_804172D8(_stMtnPlayWork *work, void *node);
void fn_804173A8(_stMtnPlayWork *work, const Vec3f *position, int arg2, int arg3);
void fn_80417568(_stMtnPlayWork *work, u16 motion);
u32 fn_80412BFC(void *data, const char *name, void (*release)(void *), int arg3);
void fn_804129D4(u16 motion);
void fn_80016390(RwMatrix *out, void *node);
void fn_800159AC(UnkClumpUpdater_80015A7C *updater);
/* A bone file (behaviour inferred). */
void fn_80442B98(void *bones);

/* The motion heap, and the bone data of a name (behaviour inferred). */
UnkMotionHeap_800151EC *fn_80170234(void);
void fn_800150FC(UnkMotionHeap_800151EC *loader, int arg1);
UnkNameTable_802DFC7C *fn_801702E4(void);
const char *fn_802DFAB4(UnkNameTable_802DFC7C *table, const char *name);
void *fn_802DFB04(UnkNameTable_802DFC7C *table, void *data);

/* Files of an archive: the name of one, and loading one with a callback (see Game/CenFile.cpp and
 * Game/CenFileNumber.cpp; behaviour inferred). */
UnkOneFile_8004CFB0 *fn_8004CFB0(void *file, int arg1, int arg2);
void fn_8004CF68(UnkOneFile_8004CFB0 *file, int flags);
bool fn_8004CAF8(UnkOneFile_8004CFB0 *file);
const char *fn_8004CA28(UnkOneFile_8004CFB0 *file, int index);
void fn_8004CC6C(UnkOneFile_8004CFB0 *file, const char *name, void (*callback)(void *),
                 void *user, void *buffer, int size);
void fn_8004C358(UnkOneFile_8004CFB0 *file, int index, void (*callback)(void *, void *),
                 void *user);
void fn_8004BF40(UnkOneFile_8004CFB0 *file, int index, void (*callback)(void *, void *),
                 void *user);
void fn_8004BB24(UnkOneFile_8004CFB0 *file, int index, void (*callback)(void *, void *),
                 void *user);
void fn_8004ADB0(UnkOneFile_8004CFB0 *file, int index, void (*callback)(void *, void *),
                 void *user);
/* Allocating and freeing (see Game/CenFileNumber.cpp), and the heap (behaviour inferred). */
void *fn_80049B90(u32 size, int heap);
void fn_80049B34(void *p);
void fn_80049B14(int heap);
void fn_80049AF4(void);
s32 fn_8004E85C(s32 size, s32 align);
/* The file system: whether a file exists, and its size (behaviour inferred). */
struct UnkFileSystem_800371D8 {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ bool (*m_exists)(const char *name);
};
UnkFileSystem_800371D8 *fn_800371D8(void);
s32 fn_80044E34(UnkFileSystem_800371D8 *fs, const char *name);
/* OSReport (behaviour inferred). */
void fn_803A953C(const char *format, ...);
/* strstr and strnicmp (see Game/CenFileNumber.cpp and Game/CenFile.cpp). */
char *fn_803AC6C0(const char *s, const char *sub);
int fn_803AC8DC(const char *a, const char *b, u32 n);

/* The model resources (behaviour inferred). */
void *fn_80013BC4(void);
void fn_8004F9E8(void *out, void *resources, RpClump *clump, void *data, const char *name, int arg5,
                 void *user);
void *fn_8004FE88(void *resources, void *data);
void fn_8004FE00(void *resources, void *data);
void *fn_80014534(void);
void fn_80039618(void *loader, void *data, int arg2);
void fn_802E0600(void *data);
void fn_8048D0C4(void *data);

/* The .CEN file (see Game/CenFile.cpp), the stage's points and the event manager's update
 * (behaviour inferred). */
bool fn_803290D0(UnkCenFile_80329514 *file, float frame);
bool fn_80329420(UnkCenFile_80329514 *file, UnkOneFile_8004CFB0 *archive, int index);
int fn_80329524(const char *name);
struct UnkObject_80170D8C {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ s32 m_state; /* 1 while loading (name inferred) */
    /* 0x8 */ u8 field_0x8[0x34 - 0x8];
};
UnkObject_80170D8C *fn_80170D8C(void);
UnkObject_80170D8C *fn_80174228(UnkObject_80170D8C *object);
void fn_801741E0(void *object, short flags);
void fn_80173CD4(UnkObject_80170D8C *object, s32 scene, float time, float previous);
struct UnkObject_80051734 {
    /* 0x00 */ u8 field_0x0[0x30];
    /* 0x30 */ u32 m_flags;
};
UnkObject_80051734 *fn_80051734(void);
/* The event's task holder, and a debug print to it (behaviour inferred). */
struct UnkEventHolder_801723E0;
UnkEventHolder_801723E0 *fn_801723E0(void);
void fn_80174250(UnkEventHolder_801723E0 *holder, const char *format, ...);

/* Camera paths (see Game/EggLastMechCamera.cpp; behaviour inferred). */
int fn_80010648(void *resource);
UnkCameraData_80012510 *fn_80011CE8(void *resource, int arg1);
void fn_80010010(UnkCameraData_80012510 *data, const Vec3f *position, float time);
int fn_80011B7C(UnkCameraData_80012510 *data, float *time, const float *step);
void fn_8000D968(CameraModeUser *mode, const UnkVec2f_8000A9E8 *angles);
void fn_80009618(boost::shared_ptr<CameraModeUser> *mode);

/* Effects: a matrix from a RenderWare matrix, and an effect at a matrix (see
 * Game/ClumpFrameEffects.cpp and Game/GadgetCommonData.cpp). */
Mtx34f fn_800635A4(const RwMatrix *matrix);
boost::weak_ptr<Effect::System::EffectElement> fn_801D2B74(int arg0, const Mtx34f *matrix, int id,
                                                           int arg3);
}

/* Degrees to radians (0x8000AB90). */
float fn_8000AB90(float degrees);

/* Passes a returned matrix on by address (as in ClumpFrameEffects.cpp). */
inline const Mtx34f &RefM(const Mtx34f &matrix) {
    return matrix;
}

/* The .CEN files' extension (Game/CenFile.cpp) and the .SNN files' (the unit at 0x80228104). */
extern const char lbl_805F9CA8[];
extern const char lbl_805F6F80[];
/* The tag of the camera files (Game/CenFileNumber.cpp). */
extern const char *lbl_805ED3D0;
/* The event's time as other units read it (name inferred). */
extern float lbl_805E39A0;
/* The motion heap's address once created (see fn_80170234; name inferred). */
extern UnkMotionHeap_800151EC *lbl_805EDFF8;

/* The .SNB extension (Game/UnkEventCamera_80171F80.cpp): defined there, so the scene's
 * IsSnbFile addresses it as an array of unknown size (lis/addi), as it does the .CEN and .SNN
 * extensions of their units. */
extern const char lbl_805F4C60[];

/* Whether name is an event character's model, and its index in the character table or -1
 * (Game/UnkEventCharaList_80172D4C.cpp; names inferred). */
bool fn_80172EB8(const char *name);
int fn_80172E24(const char *name);

/* The event state the scene and the event manager share (Game/UnkEventState_80172EE8.cpp; names
 * inferred). */
/* The accessors' caches (Game/UnkEventState_80172EE8.cpp; names inferred). */
extern UnkNameTable_802DFC7C *lbl_805EF290;
extern UnkEventHolder_801723E0 *lbl_805EF294;
extern s8 lbl_805EF298;
extern UnkObject_80170D8C *lbl_805EF29C;
extern s32 lbl_805EF2A0;
extern s32 lbl_805EF2A4;
extern float lbl_805EF2A8;
extern u8 lbl_805EF2AC[8];
extern u8 lbl_805EF2B4;
extern u8 lbl_805EF2B5;
extern s32 lbl_805EF2B8;
extern u8 lbl_805EF2BC;
extern Vec3f lbl_80580218;
extern Vec3f lbl_80580224;
extern Vec3f lbl_80580230;
/* The event camera's angles of view, in degrees (name inferred). */
extern float lbl_805E6838[2];


/* Whether name ends in the extension ext (name inferred; as IsCenFile in Game/CenFile.cpp). */
inline bool IsExtension(const char *name, const char *ext) {
    const char *dot = strchr(name, '.');
    if (dot != 0 && fn_803AC8DC(dot, ext, 4) == 0) {
        return true;
    }
    return false;
}

/* A heap copy of name with its extension cut off (as in Game/CenFileNumber.cpp). */
inline char *CopyBaseName(const char *name) {
    char *copy;
    if (name != 0) {
        u32 length = strlen(name);
        copy = (char *)fn_80049B90(length + 1, 2);
        strcpy(copy, name);
        for (u32 i = length - 1; i > 0; i--) {
            if (copy[i] == '.') {
                copy[i] = 0;
            }
        }
    } else {
        copy = 0;
    }
    return copy;
}

/* An event character's model (name inferred): its name, its kind and its brightness. */
struct UnkEventChara {
    /* 0x0 */ const char *m_name;
    /* 0x4 */ s32 m_kind;
    /* 0x8 */ float m_brightness;
};

class TPjsEventActionData {};

class UnkEventModel_80170A9C;

/* A part of an event model (name inferred): a clone of the model's clump with motions of its own.
 * Part 0's owner and index serve the main model's motion callbacks. */
struct UnkEventModelPart {
    /* The clump (name inferred; Show's registers need an inline getter, wave 51). */
    RpClump *fn_8027E4D8() const { return m_clump; }
    /* 0x00 */ UnkEventModel_80170A9C *m_owner;
    /* 0x04 */ s32 m_index;
    /* 0x08 */ RpClump *m_clump;
    /* 0x0C */ s32 m_clumpState;
    /* 0x10 */ char m_name[0x2C];
    /* 0x3C */ _stMtnPlayWork *m_motion;
    /* 0x40 */ UnkClumpUpdater_80015A7C *m_updater;
    /* 0x44 */ void *m_motions[12];
    /* 0x74 */ s32 m_motionStates[12];
    /* 0xA4 */ u32 m_motionId;
    /* 0xA8 */ s32 m_currentMotion;
};

/* A motion file being loaded: the part it is for and its motion number (name inferred). */
struct UnkEventMotionRequest {
    /* 0x0 */ UnkEventModelPart *m_part;
    /* 0x4 */ s32 m_motion;
};

/* A motion callback put off while the model loads (name inferred). */
struct UnkEventModelPending {
    /* 0x0 */ void *m_data;
    /* 0x4 */ void *m_user;
    /* 0x8 */ void (*m_callback)(void *data, void *user);
};

class TPjsEventActionScene;

/* An event model (class name unknown): a clump (.DFF), its bones (.BON), its textures (.TXD) and
 * motions (.MTN), and up to 19 cloned parts. */
class UnkEventModel_80170A9C {
  public:
    UnkEventModel_80170A9C(const char *name, TPjsEventActionScene *scene);
    ~UnkEventModel_80170A9C();

    void fn_8017079C();
    bool fn_80170730(UnkOneFile_8004CFB0 *archive, int index);
    bool fn_8017061C(UnkOneFile_8004CFB0 *archive, int index);
    bool fn_80170540(UnkOneFile_8004CFB0 *archive, int index, int part, int motion);
    bool fn_801703EC(UnkOneFile_8004CFB0 *archive, int index);
    void fn_8017000C();
    void fn_8017014C();
    bool fn_8016FEC4();
    void fn_8016FAAC(float previous, float time);
    void RemovePartsFromWorld();
    void ReleaseMotions();
    /* The clump (name inferred; Show's registers need an inline getter, wave 51). */
    RpClump *fn_8027E4D8() const { return m_clump; }
    void UpdatePartMotions();
    void fn_8016F9E0(const char *name);
    bool fn_8016F88C();
    bool fn_8016F7F4();
    void fn_8016F7D0(UnkEventModel_80170A9C *target, int node);
    bool fn_8016F73C(RwMatrix *out);
    RwFrame *fn_8016F67C(const char *name);

    static void fn_8017066C(RpClump *clump, UnkEventModel_80170A9C *model);
    static void fn_801705EC(void *data, void *user);
    static void fn_80170440(void *data, void *user);
    static void fn_80170298(void *data, void *user);
    static RpAtomic *fn_8016F6D8(RpAtomic *atomic, void *data);
    static RpAtomic *fn_8016F70C(RpAtomic *atomic, void *data);

    /* The node the model follows, if any (name inferred). */
    void *GetFollowNode() {
        void *node;
        if (!m_following) {
            node = 0;
        } else if (m_followTarget->m_motion == 0) {
            node = 0;
        } else {
            void *found = fn_80415E70(m_followTarget->m_motion, m_followNode);
            if (found == 0) {
                node = 0;
                m_following = 0;
            } else {
                node = found;
            }
        }
        return node;
    }

    /* 0x000 */ s32 m_layer;
    /* 0x004 */ RpClump *m_clump;
    /* 0x008 */ s32 m_clumpState;
    /* 0x00C */ void *m_morph;
    /* 0x010 */ s32 m_morphState;
    /* 0x014 */ void *m_morphTarget;
    /* 0x018 */ u8 m_morphSetUp;
    /* 0x01C */ u32 field_0x1C;
    /* 0x020 */ _stMtnPlayWork *m_motion;
    /* 0x024 */ UnkClumpUpdater_80015A7C *m_updater;
    /* 0x028 */ s32 m_motionState;
    /* 0x02C */ RpClump *field_0x2C; /* removed from its world on hiding (meaning unknown) */
    /* 0x030 */ void *m_bonesData;
    /* 0x034 */ void *m_bones;
    /* 0x038 */ s32 m_bonesState;
    /* 0x03C */ void *m_motions[12];
    /* 0x06C */ s32 m_motionStates[12];
    /* 0x09C */ u32 m_motionId;
    /* 0x0A0 */ s32 m_currentMotion;
    /* 0x0A4 */ UnkEventModel_80170A9C *m_followTarget;
    /* 0x0A8 */ s32 m_followNode;
    /* 0x0AC */ u32 field_0xAC;
    /* 0x0B0 */ u8 m_following;
    /* 0x0B4 */ UnkEventModelPart m_parts[20];
    /* 0xE24 */ const char *m_name;
    /* 0xE28 */ u8 m_first;
    /* 0xE2C */ u32 field_0xE2C;
    /* 0xE30 */ float m_brightness;
    /* 0xE34 */ TPjsEventActionScene *m_scene;
    /* 0xE38 */ u8 m_visible;
    /* 0xE3C */ UnkEventModelPending m_pending[32];
};
SIZE_ASSERT(UnkEventModel_80170A9C, 0xFBC);

/* The props of a scene (name inferred): up to 32 models by name. */
struct UnkEventProp {
    /* 0x00 */ char m_name[0x2C];
    /* 0x2C */ UnkEventModel_80170A9C *m_model;
};

class UnkEventPropList_8017251C {
  public:
    UnkEventPropList_8017251C();
    ~UnkEventPropList_8017251C();

    void fn_80172468();
    bool fn_80172400();
    bool fn_80172248(UnkOneFile_8004CFB0 *archive, int index);
    UnkEventProp *fn_801720D8(const char *name);
    void fn_80172064(bool visible);
    void fn_80171FE0(float time);

    /* 0x000 */ UnkEventProp m_props[32];
    /* 0x600 */ float m_previousTime;
    /* 0x604 */ float m_time;
    /* 0x608 */ TPjsEventActionScene *m_scene;
};
SIZE_ASSERT(UnkEventPropList_8017251C, 0x60C);

/* The characters of a scene (name inferred): up to 64 models by name, with the character's index
 * and the part they are. */
struct UnkEventCharaModel {
    /* 0x00 */ char m_name[0x2C];
    /* 0x2C */ s32 m_chara;
    /* 0x30 */ s32 m_part;
    /* 0x34 */ UnkEventModel_80170A9C *m_model;
};

class UnkEventCharaList_80172D4C {
  public:
    UnkEventCharaList_80172D4C();
    ~UnkEventCharaList_80172D4C();

    int fn_80172D90(const char *name);
    void fn_80172C98();
    bool fn_80172C30();
    bool fn_801729F0(UnkOneFile_8004CFB0 *archive, int index);
    void fn_80172930();
    int fn_80172868(const char *name);
    UnkEventCharaModel *fn_801726A0(const char *name);
    void fn_8017262C(bool visible);
    void fn_80172560(float time);

    /* 0x000 */ UnkEventCharaModel m_models[64];
    /* 0xE00 */ float m_previousTime;
    /* 0xE04 */ float m_time;
    /* 0xE08 */ TPjsEventActionScene *m_scene;
};
SIZE_ASSERT(UnkEventCharaList_80172D4C, 0xE0C);

/* The event camera (name inferred): a camera path (.SNB) played on a user camera mode. */
class UnkEventCamera_80171F80 {
  public:
    UnkEventCamera_80171F80();
    ~UnkEventCamera_80171F80();

    void fn_80171ECC();
    bool fn_80171DEC(UnkOneFile_8004CFB0 *archive, int index);
    bool fn_80171DDC();
    void fn_80171DB8(float time);
    void fn_80171BA0();
    float fn_80171B38();

    static void fn_80171B54(void *data, void *user);

    /* 0x00 */ UnkCameraData_80012510 *m_data;
    /* 0x04 */ void *m_resource;
    /* 0x08 */ float m_time;
    /* 0x0C */ u8 m_finished;
    /* 0x0D */ u8 m_started;
    /* 0x0E */ char m_name[0x42];
    /* 0x50 */ boost::weak_ptr<PJSCamera::ExternalCameraRequest> m_request;
    /* 0x58 */ boost::shared_ptr<CameraModeUser> m_mode;
};
SIZE_ASSERT(UnkEventCamera_80171F80, 0x60);

class TPjsEventActionScene : public TPjsEventActionData, public Task {
  public:
    TPjsEventActionScene(Task *parent, s32 scene);
    virtual ~TPjsEventActionScene();
    virtual void Tick(float dt);

    bool fn_801717BC();
    void fn_801716EC();
    bool fn_801715C8();
    bool fn_80171378();
    void fn_80170FF8();
    bool fn_80170F94(const char *name);
    bool fn_80170F2C(const char *name);
    bool fn_80170EC4(const char *name);
    bool fn_80170E5C(const char *name);
    bool fn_80170DF8(const char *name);

    static void fn_801716E0(void *user);
    static void fn_80171580(void *data, void *user);
    static void fn_80171544(void *data, void *user);

    /* 0x0028 */ s32 m_scene;
    /* 0x002C */ float m_startTime;
    /* 0x0030 */ float m_endTime;
    /* 0x0034 */ float m_time;
    /* 0x0038 */ float m_lastTime;
    /* 0x003C */ float m_propTime;
    /* 0x0040 */ char m_fileName[0x20];
    /* 0x0060 */ s32 m_state;
    /* 0x0064 */ UnkOneFile_8004CFB0 *m_archive;
    /* 0x0068 */ u8 m_paused;
    /* 0x0069 */ u8 m_visible;
    /* 0x006C */ s32 m_fileSize;
    /* 0x0070 */ s32 m_retries;
    /* 0x0074 */ void *m_textures;
    /* 0x0078 */ UnkCenFile_80329514 m_cen;
    /* 0x0180 */ UnkEventCamera_80171F80 m_camera;
    /* 0x01E0 */ UnkSnnFile_802289B0 m_snn;
    /* 0x0234 */ UnkEventCharaList_80172D4C m_charas;
    /* 0x1040 */ UnkEventPropList_8017251C m_props;
    /* 0x164C */ UnkEventPropList_8017251C m_asobi;
    /* 0x1C58 */ void *m_adb;

    static const char *lbl_805E6810;
};
SIZE_ASSERT(TPjsEventActionScene, 0x1C5C);

/* The event characters' models (name inferred): the model name, its kind and its brightness. */
extern "C" {
/* The compiler's registration of a static object's destructor (see
 * Runtime.PPCEABI.H/global_destructor_chain.c), used where the object's class is another unit's. */
void *__register_global_object(void *object, void (*destructor)(void *, short), void *link);
UnkMotionHeap_800151EC *fn_800151EC(void *heap);
void fn_80015160(void *heap, short flags);
}

#endif
