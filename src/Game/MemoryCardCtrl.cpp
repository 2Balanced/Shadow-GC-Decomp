/* TMemoryCardCtrl (class name from RTTI): the memory card controller task, and the card access
 * layer under it. UnkMemoryCard_8029A228 runs the Dolphin CARD library's asynchronous calls as a small state
 * machine (mount, check, open, create, read, write, set status, delete, format, file search), one
 * command per frame; UnkMemoryCardFile_8029B93C lays out the banner, icon and comment block in front of the
 * save data. TMemoryCardCtrl turns requests (create, load, save, search, format, delete, ...)
 * into sequences of UnkMemoryCard_8029A228 requests, checksums the save data with MD5 and encrypts it with DES
 * (Game/MemoryCardCrypt.cpp). The names of the two card classes and all member names are
 * inferred; the functions other units call keep their fn_ names. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 43. PollOpen (0x8029AD94) was the last function: retail lowers the request
 * switch as a binary search rooted at case 3 (test 3, then 2 below it, then 6 above it) with all
 * five failure arms reaching one shared block, so its 2, 3, 6 and default arms were still separate
 * blocks when the switch was lowered and became one afterwards. GC/2.7 joins labels on one block
 * before it lowers a switch (every grouping, separator statement and goto of waves 39-41 gave 52
 * to 73 instructions against retail's 58), and arms with code of their own are kept apart to the
 * end (cloned blocks). What reproduces retail: a dead store to `result` in each of the 2, 3 and 6
 * arms, falling through to the failure, with `#pragma opt_dead_assignments off` and
 * `#pragma opt_propagation off` scoped to the function; the stores keep the arms apart until the
 * switch is lowered, and the back end then drops them and threads the branches
 * (probes/Game_MemoryCardCtrl_W43.py; either pragma alone gives 53 instructions, and arms that
 * jump to the failure with goto keep a copy of their code each). The flip also needed
 * RequestFormat and RequestFreeBlocks in each other's places: the two have the same size, so
 * objdiff matched them by name while the DOL had their code (BeginRequest(1) and
 * BeginRequest(6)) swapped. */
#include "Game/MemoryCardCtrl.h"
#include "Game/MemoryCardCrypt.h"
#include "Game/Task.h"
#include <cstdio>
#include <cstring>
#include <dolphin/card.h>
#include <dolphin/types.h>
#include "size_assert.h"

/* The game state (struct name unknown; see Game/TGi.h). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x40];
    /* 0x040 */ s32 m_region; /* 0 Japan, 1 America, 2 Europe (meaning inferred from the codes) */
    /* 0x044 */ u8 field_0x44[0x150 - 0x44];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The save data the controller writes (struct name unknown): an MD5 of the rest, then the game's
 * data. Only the stamp is read here. */
struct UnkSaveData_800BB74C {
    /* 0x0000 */ u8 m_digest[0x10];
    /* 0x0010 */ u8 field_0x10[0x1774 - 0x10];
    /* 0x1774 */ u32 m_stamp; /* (name inferred) */
    /* 0x1778 */ u8 field_0x1778[0x1F5C - 0x1778];
};
SIZE_ASSERT(UnkSaveData_800BB74C, 0x1F5C);

extern "C" {
/* Dolphin SDK CARD functions (names from the SDK; the symbols are still placeholders). */
s32 CARDGetResultCode(s32 chan);
s32 CARDFreeBlocks(s32 chan, s32 *bytesNotUsed, s32 *filesNotUsed);
s32 CARDCheckAsync(s32 chan, CARDCallback callback);                   /* CARDCheckAsync */
s32 CARDProbeEx(s32 chan, s32 *memSize, s32 *sectorSize);           /* CARDProbeEx */
s32 CARDMountAsync(s32 chan, void *workArea, CARDCallback detach, CARDCallback attach); /* CARDMountAsync */
s32 CARDUnmount(s32 chan);                                          /* CARDUnmount */
s32 CARDFormatAsync(s32 chan, CARDCallback callback);                   /* CARDFormatAsync */
s32 CARDOpen(s32 chan, const char *fileName, CARDFileInfo *fileInfo); /* CARDOpen */
s32 CARDClose(CARDFileInfo *fileInfo);                            /* CARDClose */
s32 CARDCreateAsync(s32 chan, const char *fileName, u32 size, CARDFileInfo *fileInfo,
                CARDCallback callback);                             /* CARDCreateAsync */
s32 CARDReadAsync(CARDFileInfo *fileInfo, void *buf, s32 length, s32 offset,
                CARDCallback callback);                             /* CARDReadAsync */
s32 CARDWriteAsync(CARDFileInfo *fileInfo, const void *buf, s32 length, s32 offset,
                CARDCallback callback);                             /* CARDWriteAsync */
s32 CARDDeleteAsync(s32 chan, const char *fileName, CARDCallback callback); /* CARDDeleteAsync */
s32 CARDGetStatus(s32 chan, s32 fileNo, CARDStat *stat);              /* CARDGetStatus */
s32 CARDSetStatusAsync(s32 chan, s32 fileNo, CARDStat *stat, CARDCallback callback); /* CARDSetStatusAsync */
/* MSL string functions (names inferred). */
int fn_803A8DA8(const void *a, const void *b, unsigned long size);  /* memcmp */
char *fn_803AC6C0(const char *s, const char *sub);                  /* strstr */
char *fn_803ACABC(char *dst, const char *src, unsigned long size);  /* strncpy */
/* Game memory: allocate and free (see Game/HintController.cpp). */
void *fn_80049B60(u32 size, int heap, int align);
void fn_80049B34(void *data);
/* Loads a file (see Game/HintController.cpp). */
void *fn_800371D8(void);
void *fn_8004509C(void *fileSystem, const char *path, u32 *size);
/* The game's save data (behaviour inferred). */
UnkSaveData_800BB74C *fn_800BB74C(void);
/* A new value for the save data's stamp (behaviour inferred). */
u32 fn_80051374(void);
}

/* The work area and file state of one card slot (class name inferred). */
class MemoryCardWork {
  public:
    MemoryCardWork() {
        int i;
        m_rawWorkArea = new u8[CARD_WORKAREA_SIZE + 0x20];
        m_workArea = (u8 *)(((u32)m_rawWorkArea + 0x1F) & ~0x1F);
        for (i = 0; i < CARD_FILENAME_MAX; i++) {
            m_fileName[i] = 0;
        }
        m_fileNo = 0;
        m_matchCount = 0;
        m_searchIndex = 0;
    }
    ~MemoryCardWork() {
        if (m_rawWorkArea != 0) {
            delete[] m_rawWorkArea;
        }
    }

    /* 0x00 */ u8 *m_workArea;
    /* 0x04 */ u8 *m_rawWorkArea;
    /* 0x08 */ char m_fileName[CARD_FILENAME_MAX];
    /* 0x28 */ CARDFileInfo m_fileInfo;
    /* 0x3C */ s32 m_fileNo;
    /* 0x40 */ CARDStat m_stat;
    /* 0xAC */ s32 m_matchCount;
    /* 0xB0 */ s32 m_searchIndex;
    /* 0xB4 */ char m_company[2];
    /* 0xB6 */ char m_gameName[4];
};
SIZE_ASSERT(MemoryCardWork, 0xBC);

/* The banner, icons and comment of a save file and their layout in front of the data (class name
 * inferred). */
class UnkMemoryCardFile_8029B93C {
  public:
    UnkMemoryCardFile_8029B93C(void *banner, void *bannerTlut, void *icon, void *iconTlut, s32 iconCount,
                   s32 animType, s32 iconSpeed, const char *comment, const char *subComment);
    ~UnkMemoryCardFile_8029B93C();
    u32 fn_8029BFB0();
    u32 fn_8029BE98(u8 *dst);
    s32 fn_8029BE10();
    s32 fn_8029BE2C();
    s32 fn_8029BE5C();
    s32 fn_8029BE70();

    /* 0x00 */ u32 m_size;
    /* 0x04 */ char *m_comment;
    /* 0x08 */ void *m_banner;
    /* 0x0C */ void *m_bannerTlut;
    /* 0x10 */ void *m_icon;
    /* 0x14 */ void *m_iconTlut;
    /* 0x18 */ u32 m_commentOffset;
    /* 0x1C */ u32 m_bannerOffset;
    /* 0x20 */ u32 m_iconOffset;
    /* 0x24 */ s32 m_iconCount;
    /* 0x28 */ s32 m_animType;
    /* 0x2C */ s32 m_iconSpeed;
};
SIZE_ASSERT(UnkMemoryCardFile_8029B93C, 0x30);

/* One card slot and the CARD call in progress on it (class name inferred). */
class UnkMemoryCard_8029A228 {
  public:
    enum {
        CMD_IDLE,
        CMD_READY,
        CMD_ERROR,
        CMD_MOUNT,
        CMD_CHECK,
        CMD_OPEN,
        CMD_GET_STATUS,
        CMD_FORMAT,
        CMD_CREATE,
        CMD_DELETE,
        CMD_READ,
        CMD_WRITE,
        CMD_FREE_BLOCKS,
        CMD_SET_STATUS,
        CMD_SEARCH,
    };

    UnkMemoryCard_8029A228(s32 channel);
    ~UnkMemoryCard_8029A228();
    static UnkMemoryCard_8029A228 *fn_8029BDB4(s32 channel);
    s32 fn_8029BC20();
    s32 fn_8029BC18();
    s32 fn_8029BC10();
    s32 fn_8029BC04();
    bool fn_8029BBDC(s32 size);
    bool fn_8029BB78(s32 request);
    bool fn_8029BB24();
    bool fn_8029BAA0(const char *name, s32 size, void *data, UnkMemoryCardFile_8029B93C *file);
    bool fn_8029BA34(const char *name);
    bool fn_8029B9B8(const char *name, s32 size, void *data);
    bool fn_8029B93C(const char *name, s32 size, void *data, UnkMemoryCardFile_8029B93C *file);
    bool fn_8029B8BC(const char *name);
    bool fn_8029B868();
    bool fn_8029B798(s32 command);
    void fn_8029B6E8(s32 command);
    s32 fn_8029B680();
    void fn_8029B62C(s32 command);
    void fn_8029B5B4();
    void fn_8029B540();
    void fn_8029B498(s32 result);
    bool fn_8029B3E0();
    void fn_8029B320();
    void fn_8029B278();
    void fn_8029B1D0();
    bool fn_8029B15C();
    void fn_8029B088();
    bool fn_8029B020();
    void fn_8029AF10();
    bool fn_8029AE7C();
    void fn_8029AD94();
    bool fn_8029AD00();
    void fn_8029ABD4();
    bool fn_8029AB6C();
    void fn_8029AAE8();
    bool fn_8029AA70();
    void fn_8029A990();
    bool fn_8029A920();
    void fn_8029A89C();
    bool fn_8029A824();
    void fn_8029A7A0();
    bool fn_8029A728();
    void fn_8029A5C0();
    bool fn_8029A578();
    void fn_8029A4DC();
    bool fn_8029A468();
    void fn_8029A3E4();
    bool fn_8029A39C();
    void fn_8029A278();
    void fn_8029A228(const char *company, const char *gameName);

    /* 0x00 */ MemoryCardWork *m_work;
    /* 0x04 */ s32 m_channel;
    /* 0x08 */ s32 m_status;
    /* 0x0C */ s32 m_command;
    /* 0x10 */ s32 m_started;
    /* 0x14 */ s32 m_busy;
    /* 0x18 */ s32 m_request;
    /* 0x1C */ s32 m_result;
    /* 0x20 */ u32 m_flags; /* 1 mounted, 2 file open, 4 status read */
    /* 0x24 */ s32 m_size;
    /* 0x28 */ void *m_data;
    /* 0x2C */ UnkMemoryCardFile_8029B93C *m_file;
    /* 0x30 */ s32 m_freeBytes;
    /* 0x34 */ s32 m_freeFiles;
};
SIZE_ASSERT(UnkMemoryCard_8029A228, 0x38);

// lbl_805528C0: icon names
static const char *lbl_805528C0[3] = {
    "mc_icon01.tp",
    "mc_icon02.tp",
    "mc_icon03.tp",
};

static const char *s_taskName = "MemoryCardManager";

/* The maker code and the game codes of the three regions' discs. */
// lbl_805F85D8: maker code
static const char lbl_805F85D8[] = "8P";
// lbl_805F85DC: game code japan
static const char lbl_805F85DC[4] = {'G', 'U', 'P', 'J'};
// lbl_805F85E0: game code america
static const char lbl_805F85E0[4] = {'G', 'U', 'P', 'E'};
// lbl_805F85E4: game code europe
static const char lbl_805F85E4[4] = {'G', 'U', 'P', 'P'};

/* Full-width digits (unused here). */
// lbl_804FB8FC: digits
static const char *const lbl_804FB8FC[10] = {
    "\x82\x4F", "\x82\x50", "\x82\x51", "\x82\x52", "\x82\x53",
    "\x82\x54", "\x82\x55", "\x82\x56", "\x82\x57", "\x82\x58",
};

// lbl_805F0388: banner texture
static void *lbl_805F0388;
// lbl_805F038C: card active
static u8 lbl_805F038C;
// lbl_805F0390: save data
static UnkSaveData_800BB74C *lbl_805F0390;
// lbl_805843B8: icon textures
static void *lbl_805843B8[3];

// fn_8029C16C: memory card file create
UnkMemoryCardFile_8029B93C *fn_8029C16C(void *banner, void *bannerTlut, void *icon, void *iconTlut,
                                      s32 iconCount, s32 animType, s32 iconSpeed,
                                      const char *comment, const char *subComment) {
    return new UnkMemoryCardFile_8029B93C(banner, bannerTlut, icon, iconTlut, iconCount, animType, iconSpeed,
                              comment, subComment);
}

UnkMemoryCardFile_8029B93C::UnkMemoryCardFile_8029B93C(void *banner, void *bannerTlut, void *icon, void *iconTlut,
                               s32 iconCount, s32 animType, s32 iconSpeed, const char *comment,
                               const char *subComment) {
    m_banner = banner;
    m_bannerTlut = bannerTlut;
    m_icon = icon;
    m_iconTlut = iconTlut;
    m_iconCount = iconCount;
    m_animType = animType;
    m_iconSpeed = iconSpeed;
    m_comment = new char[0x40];
    memset(m_comment, 0, 0x40);
    char *text = m_comment;
    fn_803ACABC(text, comment, 0x20);
    fn_803ACABC(text + 0x20, subComment, 0x20);
    m_commentOffset = 0;
    m_size = 0x40;
    m_bannerOffset = m_size;
    if (m_banner != 0) {
        if (m_bannerTlut == 0) {
            m_size += 0x1800;
        } else {
            m_size += 0xE00;
        }
    }
    m_iconOffset = m_size;
    if (m_iconCount <= 0 || m_icon == 0) {
        m_iconCount = 1;
        m_icon = 0;
        m_iconTlut = 0;
    }
    if (m_iconCount > CARD_ICON_MAX) {
        m_iconCount = CARD_ICON_MAX;
    }
    if (m_iconTlut == 0) {
        m_size += m_iconCount * 0x800;
    } else {
        m_size += iconCount * 0x400 + 0x200;
    }
}

UnkMemoryCardFile_8029B93C::~UnkMemoryCardFile_8029B93C() {
    if (m_comment != 0) {
        delete[] m_comment;
    }
}

u32 UnkMemoryCardFile_8029B93C::fn_8029BFB0() {
    return m_size;
}

u32 UnkMemoryCardFile_8029B93C::fn_8029BE98(u8 *dst) {
    memcpy(dst, m_comment, 0x40);
    dst += 0x40;
    if (m_banner != 0) {
        if (m_bannerTlut == 0) {
            memcpy(dst, m_banner, 0x1800);
            dst += 0x1800;
        } else {
            memcpy(dst, m_banner, 0xC00);
            memcpy(dst + 0xC00, m_bannerTlut, 0x200);
            dst += 0xE00;
        }
    }
    if (m_icon == 0) {
        u16 *pixel = (u16 *)dst;
        u16 color = 0xFFFF;
        int y;
        int x;
        for (y = 0; y < 32; y++) {
            for (x = 0; x < 32; x++) {
                *pixel++ = color--;
            }
        }
    } else if (m_iconTlut == 0) {
        memcpy(dst, m_icon, m_iconCount << 11);
    } else {
        memcpy(dst, m_icon, m_iconCount << 10);
        memcpy(dst + 1, m_iconTlut, m_iconCount << 9);
    }
    return m_size;
}

// fn_8029BE70: get banner format
s32 UnkMemoryCardFile_8029B93C::fn_8029BE70() {
    if (m_banner == 0) {
        return 0;
    }
    return m_bannerTlut == 0 ? 2 : 1;
}

// fn_8029BE5C: get icon format
s32 UnkMemoryCardFile_8029B93C::fn_8029BE5C() {
    return m_iconTlut == 0 ? 2 : 1;
}

// fn_8029BE2C: get icon speed
s32 UnkMemoryCardFile_8029B93C::fn_8029BE2C() {
    switch (m_iconSpeed) {
    default:
        return 3;
    case 1:
        return 2;
    case 0:
        return 1;
    }
}

// fn_8029BE10: get icon anim
s32 UnkMemoryCardFile_8029B93C::fn_8029BE10() {
    switch (m_animType) {
    default:
        return 0;
    case 1:
        return 4;
    }
}

UnkMemoryCard_8029A228 *UnkMemoryCard_8029A228::fn_8029BDB4(s32 channel) {
    if (channel < 0 || channel >= 2) {
        return 0;
    }
    return new UnkMemoryCard_8029A228(channel);
}

UnkMemoryCard_8029A228::UnkMemoryCard_8029A228(s32 channel) {
    m_work = new MemoryCardWork;
    if (channel < 0) {
        channel = 0;
    } else if (channel >= 2) {
        channel = 1;
    }
    m_channel = channel;
    m_status = 0;
    m_command = CMD_IDLE;
    m_started = 0;
    m_busy = 0;
    m_request = 0;
    m_result = 3;
    m_flags = 0;
    m_size = 0;
    m_data = 0;
    m_file = 0;
    m_freeBytes = 0;
    m_freeFiles = 0;
}

UnkMemoryCard_8029A228::~UnkMemoryCard_8029A228() {
    if (m_flags & 1) {
        CARDUnmount(m_channel);
    }
    if (m_flags & 2) {
        CARDClose(&m_work->m_fileInfo);
    }
    m_flags = 0;
    if (m_work != 0) {
        delete m_work;
    }
}

// fn_8029BC20: get status
s32 UnkMemoryCard_8029A228::fn_8029BC20() {
    return m_status;
}

// fn_8029BC18: is busy
s32 UnkMemoryCard_8029A228::fn_8029BC18() {
    return m_busy;
}

s32 UnkMemoryCard_8029A228::fn_8029BC10() {
    return m_result;
}

// fn_8029BC04: get match count
s32 UnkMemoryCard_8029A228::fn_8029BC04() {
    return m_work->m_matchCount;
}

// fn_8029BBDC: has room
bool UnkMemoryCard_8029A228::fn_8029BBDC(s32 size) {
    bool room = false;
    if (m_freeBytes >= size && m_freeFiles > 0) {
        room = true;
    }
    return room;
}

// fn_8029BB78: begin request
bool UnkMemoryCard_8029A228::fn_8029BB78(s32 request) {
    if (m_busy == 0 && fn_8029B798(CMD_MOUNT)) {
        m_busy = 1;
        m_request = request;
        m_result = 1;
        return true;
    }
    return false;
}

// fn_8029BB24: request format
bool UnkMemoryCard_8029A228::fn_8029BB24() {
    if (fn_8029BB78(1)) {
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029BAA0: request create
bool UnkMemoryCard_8029A228::fn_8029BAA0(const char *name, s32 size, void *data, UnkMemoryCardFile_8029B93C *file) {
    if (fn_8029BB78(2)) {
        fn_803ACABC(m_work->m_fileName, name, CARD_FILENAME_MAX);
        m_size = size;
        m_data = data;
        m_file = file;
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029BA34: request delete
bool UnkMemoryCard_8029A228::fn_8029BA34(const char *name) {
    if (fn_8029BB78(3)) {
        fn_803ACABC(m_work->m_fileName, name, CARD_FILENAME_MAX);
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029B9B8: request read
bool UnkMemoryCard_8029A228::fn_8029B9B8(const char *name, s32 size, void *data) {
    if (fn_8029BB78(4)) {
        fn_803ACABC(m_work->m_fileName, name, CARD_FILENAME_MAX);
        m_size = size;
        m_data = data;
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029B93C: request write
bool UnkMemoryCard_8029A228::fn_8029B93C(const char *name, s32 size, void *data, UnkMemoryCardFile_8029B93C *file) {
    if (fn_8029BB78(5)) {
        fn_803ACABC(m_work->m_fileName, name, CARD_FILENAME_MAX);
        m_size = size;
        m_data = data;
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029B8BC: request search
bool UnkMemoryCard_8029A228::fn_8029B8BC(const char *name) {
    if (fn_8029BB78(7)) {
        fn_803ACABC(m_work->m_fileName, name, CARD_FILENAME_MAX);
        m_work->m_matchCount = 0;
        m_work->m_searchIndex = 0;
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

// fn_8029B868: request free blocks
bool UnkMemoryCard_8029A228::fn_8029B868() {
    if (fn_8029BB78(6)) {
        m_started = 1;
        m_command = CMD_MOUNT;
        return true;
    }
    return false;
}

bool UnkMemoryCard_8029A228::fn_8029B798(s32 command) {
    bool started = true;
    switch (command) {
    case CMD_IDLE:
    case CMD_READY:
    case CMD_ERROR:
        break;
    case CMD_MOUNT:
        started = fn_8029B15C();
        break;
    case CMD_CHECK:
        started = fn_8029B020();
        break;
    case CMD_OPEN:
        started = fn_8029AE7C();
        break;
    case CMD_GET_STATUS:
        started = fn_8029AD00();
        break;
    case CMD_FORMAT:
        started = fn_8029AB6C();
        break;
    case CMD_CREATE:
        started = fn_8029AA70();
        break;
    case CMD_DELETE:
        started = fn_8029A920();
        break;
    case CMD_READ:
        started = fn_8029A824();
        break;
    case CMD_WRITE:
        started = fn_8029A728();
        break;
    case CMD_FREE_BLOCKS:
        started = fn_8029A578();
        break;
    case CMD_SET_STATUS:
        started = fn_8029A468();
        break;
    case CMD_SEARCH:
        started = fn_8029A39C();
        break;
    }
    return started;
}

void UnkMemoryCard_8029A228::fn_8029B6E8(s32 command) {
    switch (command) {
    case CMD_IDLE:
        fn_8029B320();
        break;
    case CMD_READY:
        fn_8029B278();
        break;
    case CMD_ERROR:
        fn_8029B1D0();
        break;
    case CMD_MOUNT:
        fn_8029B088();
        break;
    case CMD_CHECK:
        fn_8029AF10();
        break;
    case CMD_OPEN:
        fn_8029AD94();
        break;
    case CMD_GET_STATUS:
        fn_8029ABD4();
        break;
    case CMD_FORMAT:
        fn_8029AAE8();
        break;
    case CMD_CREATE:
        fn_8029A990();
        break;
    case CMD_DELETE:
        fn_8029A89C();
        break;
    case CMD_READ:
        fn_8029A7A0();
        break;
    case CMD_WRITE:
        fn_8029A5C0();
        break;
    case CMD_FREE_BLOCKS:
        fn_8029A4DC();
        break;
    case CMD_SET_STATUS:
        fn_8029A3E4();
        break;
    case CMD_SEARCH:
        fn_8029A278();
        break;
    }
}

s32 UnkMemoryCard_8029A228::fn_8029B680() {
    if (m_started == 0) {
        if (fn_8029B798(m_command)) {
            m_started = 1;
            fn_8029B6E8(m_command);
        }
    } else {
        fn_8029B6E8(m_command);
    }
    return m_busy;
}

// fn_8029B62C: set command
void UnkMemoryCard_8029A228::fn_8029B62C(s32 command) {
    if (fn_8029B798(command)) {
        m_started = 1;
        m_command = command;
    } else {
        m_started = 0;
        m_command = command;
    }
}

void UnkMemoryCard_8029A228::fn_8029B5B4() {
    m_busy = 0;
    m_request = 0;
    m_result = 0;
    if (m_flags & 1) {
        CARDUnmount(m_channel);
    }
    if (m_flags & 2) {
        CARDClose(&m_work->m_fileInfo);
    }
    m_flags = 0;
    fn_8029B62C(CMD_READY);
}

// fn_8029B540: fail
void UnkMemoryCard_8029A228::fn_8029B540() {
    m_busy = 0;
    m_request = 0;
    if (m_flags & 1) {
        CARDUnmount(m_channel);
    }
    if (m_flags & 2) {
        CARDClose(&m_work->m_fileInfo);
    }
    m_flags = 0;
    fn_8029B62C(CMD_ERROR);
}

// fn_8029B498: set error
void UnkMemoryCard_8029A228::fn_8029B498(s32 result) {
    s32 error;
    switch (result) {
    case CARD_RESULT_NOPERM:
    case CARD_RESULT_FATAL_ERROR:
        error = 2;
        break;
    case CARD_RESULT_WRONGDEVICE:
        error = 4;
        break;
    case CARD_RESULT_NOCARD:
        error = 3;
        break;
    case CARD_RESULT_IOERROR:
    case CARD_RESULT_BROKEN:
        error = 5;
        break;
    case CARD_RESULT_ENCODING:
        error = 12;
        break;
    case CARD_RESULT_NOFILE:
        error = 9;
        break;
    default:
        error = 2;
        break;
    }
    m_result = error;
    fn_8029B540();
}

/* Waits for the probe and turns its result into m_status: 0 ready, 2 error, 3 no card, 4 wrong
 * device. */
#define PROBE_CARD(result)                                                   \
    {                                                                        \
        s32 sectorSize;                                                      \
        s32 memSize;                                                         \
        do {                                                                 \
            result = CARDProbeEx(m_channel, &memSize, &sectorSize);          \
        } while (result == CARD_RESULT_BUSY);                                \
    }

#define SET_STATUS(result)                     \
    {                                          \
        s32 status;                            \
        switch (result) {                      \
        case CARD_RESULT_FATAL_ERROR:          \
        default:                               \
            status = 2;                        \
            break;                             \
        case CARD_RESULT_NOCARD:               \
        case CARD_RESULT_BUSY:                 \
            status = 3;                        \
            break;                             \
        case CARD_RESULT_WRONGDEVICE:          \
            status = 4;                        \
            break;                             \
        case CARD_RESULT_READY:                \
            status = 0;                        \
            break;                             \
        }                                      \
        m_status = status;                     \
    }

// fn_8029B3E0: check card
bool UnkMemoryCard_8029A228::fn_8029B3E0() {
    s32 result;
    PROBE_CARD(result);
    SET_STATUS(result);
    if (result != CARD_RESULT_READY) {
        m_result = m_status;
        fn_8029B540();
        return true;
    }
    return false;
}

// fn_8029B320: poll idle
void UnkMemoryCard_8029A228::fn_8029B320() {
    s32 result;
    PROBE_CARD(result);
    SET_STATUS(result);
    if (result == CARD_RESULT_READY) {
        fn_8029B62C(CMD_READY);
    } else if (result == CARD_RESULT_BUSY) {
        fn_8029B62C(CMD_ERROR);
    }
}

// fn_8029B278: poll ready
void UnkMemoryCard_8029A228::fn_8029B278() {
    s32 result;
    PROBE_CARD(result);
    SET_STATUS(result);
    if (result != CARD_RESULT_READY) {
        fn_8029B62C(CMD_ERROR);
    }
}

// fn_8029B1D0: poll error
void UnkMemoryCard_8029A228::fn_8029B1D0() {
    s32 result;
    PROBE_CARD(result);
    SET_STATUS(result);
    if (result == CARD_RESULT_READY) {
        fn_8029B62C(CMD_READY);
    }
}

// fn_8029B15C: start mount
bool UnkMemoryCard_8029A228::fn_8029B15C() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDMountAsync(m_channel, m_work->m_workArea, 0, 0) != CARD_RESULT_BUSY;
}

// fn_8029B088: poll mount
void UnkMemoryCard_8029A228::fn_8029B088() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    switch (result) {
    case CARD_RESULT_READY:
    case CARD_RESULT_BROKEN:
    case CARD_RESULT_ENCODING:
        m_flags |= 1;
        break;
    default:
        m_flags &= ~1;
        break;
    }
    if (result == CARD_RESULT_READY || result == CARD_RESULT_BROKEN) {
        fn_8029B62C(CMD_CHECK);
    } else if (m_request == 1 && result == CARD_RESULT_ENCODING) {
        fn_8029B62C(CMD_FORMAT);
    } else {
        fn_8029B498(result);
    }
}

// fn_8029B020: start check
bool UnkMemoryCard_8029A228::fn_8029B020() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDCheckAsync(m_channel, 0) != CARD_RESULT_BUSY;
}

// fn_8029AF10: poll check
void UnkMemoryCard_8029A228::fn_8029AF10() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        switch (m_request) {
        case 0:
            m_result = 2;
            fn_8029B540();
            break;
        case 1:
            fn_8029B62C(CMD_FORMAT);
            break;
        case 6:
            fn_8029B62C(CMD_FREE_BLOCKS);
            break;
        case 4:
        case 5:
            fn_8029B62C(CMD_OPEN);
            break;
        case 2:
            fn_8029B62C(CMD_CREATE);
            break;
        case 3:
            fn_8029B62C(CMD_DELETE);
            break;
        case 7:
            fn_8029B62C(CMD_SEARCH);
            break;
        }
    } else if (m_request == 1) {
        fn_8029B62C(CMD_FORMAT);
    } else {
        m_result = 6;
        fn_8029B540();
    }
}

// fn_8029AE7C: start open
bool UnkMemoryCard_8029A228::fn_8029AE7C() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    result = CARDOpen(m_channel, m_work->m_fileName, &m_work->m_fileInfo);
    if (result == CARD_RESULT_READY) {
        m_flags |= 2;
    } else {
        m_flags &= ~2;
    }
    return result != CARD_RESULT_BUSY;
}

/* Retail lowers the request switch as a binary search rooted at case 3 (test 3, then 2 below it,
 * then 6 above it) with every failure arm reaching one shared block, so its 2, 3 and 6 arms were
 * still blocks of their own when the switch was lowered. With dead assignments and copy
 * propagation off for this function, the dead stores to result (already CARD_RESULT_READY here)
 * keep the arms apart until the switch is lowered; the back end then drops them and joins the
 * arms, as in retail (wave 43; see the note at the top of this file). */
#pragma opt_dead_assignments off
#pragma opt_propagation off
// fn_8029AD94: poll open
void UnkMemoryCard_8029A228::fn_8029AD94() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    if (m_flags & 2) {
        result = CARDGetResultCode(m_channel);
    } else {
        result = CARDOpen(m_channel, m_work->m_fileName, &m_work->m_fileInfo);
    }
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        m_flags |= 2;
        m_work->m_fileNo = m_work->m_fileInfo.fileNo;
        switch (m_request) {
        case 2:
            result = CARD_RESULT_READY;
        case 3:
            result = CARD_RESULT_READY;
        case 6:
            result = CARD_RESULT_READY;
        default:
            m_result = 2;
            fn_8029B540();
            break;
        case 4:
        case 5:
            fn_8029B62C(CMD_GET_STATUS);
            break;
        }
    } else {
        fn_8029B498(result);
    }
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset

// fn_8029AD00: start get status
bool UnkMemoryCard_8029A228::fn_8029AD00() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    result = CARDGetStatus(m_channel, m_work->m_fileNo, &m_work->m_stat);
    if (result == CARD_RESULT_READY) {
        m_flags |= 4;
    } else {
        m_flags &= ~4;
    }
    return result != CARD_RESULT_BUSY;
}

// fn_8029ABD4: poll get status
void UnkMemoryCard_8029A228::fn_8029ABD4() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    if (m_flags & 4) {
        result = CARDGetResultCode(m_channel);
    } else {
        result = CARDGetStatus(m_channel, m_work->m_fileNo, &m_work->m_stat);
    }
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        m_flags |= 4;
        switch (m_request) {
        case 3:
        case 6:
        default:
            m_result = 2;
            fn_8029B540();
            break;
        case 2:
            fn_8029B62C(CMD_WRITE);
            break;
        case 4:
        case 5:
            if (m_work->m_stat.iconAddr == 0xFFFFFFFF) {
                m_result = 8;
                fn_8029B540();
            } else if (m_request == 4) {
                fn_8029B62C(CMD_READ);
            } else {
                fn_8029B62C(CMD_WRITE);
            }
            break;
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029AB6C: start format
bool UnkMemoryCard_8029A228::fn_8029AB6C() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDFormatAsync(m_channel, 0) != CARD_RESULT_BUSY;
}

// fn_8029AAE8: poll format
void UnkMemoryCard_8029A228::fn_8029AAE8() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        if (m_request == 1) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029AA70: start create
bool UnkMemoryCard_8029A228::fn_8029AA70() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDCreateAsync(m_channel, m_work->m_fileName, m_size, &m_work->m_fileInfo, 0) !=
           CARD_RESULT_BUSY;
}

// fn_8029A990: poll create
void UnkMemoryCard_8029A228::fn_8029A990() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        fn_8029B62C(CMD_GET_STATUS);
        m_flags |= 2;
        m_work->m_fileNo = m_work->m_fileInfo.fileNo;
        return;
    }
    switch (result) {
    case CARD_RESULT_EXIST:
        m_result = 10;
        fn_8029B540();
        break;
    case CARD_RESULT_NOENT:
    case CARD_RESULT_INSSPACE:
        m_result = 7;
        fn_8029B540();
        break;
    case CARD_RESULT_NAMETOOLONG:
        m_result = 2;
        fn_8029B540();
        break;
    default:
        fn_8029B498(result);
        break;
    }
}

// fn_8029A920: start delete
bool UnkMemoryCard_8029A228::fn_8029A920() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDDeleteAsync(m_channel, m_work->m_fileName, 0) != CARD_RESULT_BUSY;
}

// fn_8029A89C: poll delete
void UnkMemoryCard_8029A228::fn_8029A89C() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        if (m_request == 3) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029A824: start read
bool UnkMemoryCard_8029A228::fn_8029A824() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDReadAsync(&m_work->m_fileInfo, m_data, m_size, 0, 0) != CARD_RESULT_BUSY;
}

// fn_8029A7A0: poll read
void UnkMemoryCard_8029A228::fn_8029A7A0() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        if (m_request == 4) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029A728: start write
bool UnkMemoryCard_8029A228::fn_8029A728() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDWriteAsync(&m_work->m_fileInfo, m_data, m_size, 0, 0) != CARD_RESULT_BUSY;
}

// fn_8029A5C0: poll write
void UnkMemoryCard_8029A228::fn_8029A5C0() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        if (m_request == 2) {
            MemoryCardWork *work = m_work;
            s32 speed;
            int i;
            work->m_stat.commentAddr = m_file->m_commentOffset;
            work->m_stat.bannerFormat =
                (work->m_stat.bannerFormat & ~3) | m_file->fn_8029BE70();
            work->m_stat.iconAddr = m_file->m_bannerOffset;
            speed = m_file->fn_8029BE2C();
            for (i = 0; i < m_file->m_iconCount; i++) {
                work->m_stat.iconFormat = (work->m_stat.iconFormat & ~(3 << (i * 2))) |
                                          (m_file->fn_8029BE5C() << (i * 2));
                work->m_stat.iconSpeed = (work->m_stat.iconSpeed & ~(3 << (i * 2))) | (speed << (i * 2));
            }
            work->m_stat.iconSpeed &= ~(3 << (m_file->m_iconCount * 2));
            work->m_stat.bannerFormat = (work->m_stat.bannerFormat & ~4) | m_file->fn_8029BE10();
            fn_8029B62C(CMD_SET_STATUS);
        } else if (m_request == 5) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029A578: start free blocks
bool UnkMemoryCard_8029A228::fn_8029A578() {
    s32 result;
    PROBE_CARD(result);
    return result == CARD_RESULT_READY;
}

// fn_8029A4DC: poll free blocks
void UnkMemoryCard_8029A228::fn_8029A4DC() {
    s32 result;
    s32 bytes;
    s32 files;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDFreeBlocks(m_channel, &bytes, &files);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        m_freeBytes = bytes;
        m_freeFiles = files;
        if (m_request == 6) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029A468: start set status
bool UnkMemoryCard_8029A228::fn_8029A468() {
    s32 result;
    PROBE_CARD(result);
    if (result != CARD_RESULT_READY) {
        return false;
    }
    return CARDSetStatusAsync(m_channel, m_work->m_fileNo, &m_work->m_stat, 0) != CARD_RESULT_BUSY;
}

// fn_8029A3E4: poll set status
void UnkMemoryCard_8029A228::fn_8029A3E4() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    result = CARDGetResultCode(m_channel);
    if (result == CARD_RESULT_BUSY) {
        return;
    }
    if (result == CARD_RESULT_READY) {
        if (m_request == 2) {
            fn_8029B5B4();
        } else {
            m_result = 2;
            fn_8029B540();
        }
    } else {
        fn_8029B498(result);
    }
}

// fn_8029A39C: start search
bool UnkMemoryCard_8029A228::fn_8029A39C() {
    s32 result;
    PROBE_CARD(result);
    return result == CARD_RESULT_READY;
}

// fn_8029A278: poll search
void UnkMemoryCard_8029A228::fn_8029A278() {
    s32 result;
    if (fn_8029B3E0()) {
        return;
    }
    while (m_work->m_searchIndex != 127) {
        result = CARDGetStatus(m_channel, m_work->m_searchIndex, &m_work->m_stat);
        if (result == CARD_RESULT_BUSY) {
            return;
        }
        if (result != CARD_RESULT_NOPERM &&
            fn_803A8DA8(m_work->m_company, m_work->m_stat.company, 2) == 0 &&
            fn_803A8DA8(m_work->m_gameName, m_work->m_stat.gameName, 4) == 0) {
            switch (result) {
            case CARD_RESULT_READY:
                if (fn_803AC6C0(m_work->m_stat.fileName, m_work->m_fileName) != 0) {
                    m_work->m_matchCount++;
                }
                break;
            case CARD_RESULT_NOFILE:
                break;
            default:
                m_work->m_matchCount = 0;
                fn_8029B498(result);
                return;
            }
        }
        m_work->m_searchIndex++;
    }
    if (m_work->m_searchIndex == 127) {
        fn_8029B5B4();
    }
}

// fn_8029A228: set game code
void UnkMemoryCard_8029A228::fn_8029A228(const char *company, const char *gameName) {
    memcpy(m_work->m_company, company, 2);
    memcpy(m_work->m_gameName, gameName, 4);
}

/* Encrypts (encrypt != 0) or decrypts the save data in place. */
// fn_8029A164: crypt save data
void fn_8029A164(void *data, int encrypt) {
    const u64 key = 0xEEB06CAEA4784990ULL;
    if (data != 0) {
        char in[8];
        char out[8];
        UnkCardDes_80297AB0 des;
        u32 size = sizeof(UnkSaveData_800BB74C) - 4;
        u8 *block = (u8 *)data;
        des.fn_80297E18((const char *)&key);
        for (; size != 0; size -= 8) {
            memset(in, 0, 8);
            memcpy(in, block, 8);
            des.fn_80297AB0(in, out, encrypt);
            memcpy(block, out, 8);
            block += 8;
        }
        memset(in, 0, 8);
        memset(out, 0, 8);
    }
}

/* Stores the digest of the save data in front of it. */
// fn_8029A104: sign save data
void fn_8029A104(UnkSaveData_800BB74C *data) {
    UnkCardMd5_80297FF4 md5;
    md5.fn_802982B8();
    md5.fn_802981C0(data->field_0x10, sizeof(UnkSaveData_800BB74C) - 0x10);
    md5.fn_80297FF4(data->m_digest);
}

/* Whether the digest in front of the save data matches it. */
// fn_8029A078: check save data
bool fn_8029A078(UnkSaveData_800BB74C *data) {
    u8 digest[16];
    UnkCardMd5_80297FF4 md5;
    bool ok;
    md5.fn_802982B8();
    md5.fn_802981C0(data->field_0x10, sizeof(UnkSaveData_800BB74C) - 0x10);
    md5.fn_80297FF4(digest);
    ok = fn_803A8DA8(digest, data->m_digest, 16) == 0;
    memset(digest, 0, 16);
    return ok;
}

extern "C" void fn_80299FE0(void) {
    int i;
    if (lbl_805F0388 == 0) {
        lbl_805F0388 = fn_8004509C(fn_800371D8(), "mc_bunner_e.tp", 0);
    }
    for (i = 0; i != 3; i++) {
        if (lbl_805843B8[i] == 0) {
            lbl_805843B8[i] = fn_8004509C(fn_800371D8(), lbl_805528C0[i], 0);
        }
    }
    lbl_805F0390 = fn_800BB74C();
}

extern "C" void fn_80299F5C(void) {
    int i;
    lbl_805F0390 = 0;
    if (lbl_805F0388 != 0) {
        fn_80049B34(lbl_805F0388);
        lbl_805F0388 = 0;
    }
    for (i = 0; i != 3; i++) {
        if (lbl_805843B8[i] != 0) {
            fn_80049B34(lbl_805843B8[i]);
            lbl_805843B8[i] = 0;
        }
    }
    lbl_805F038C = 0;
}

extern "C" TMemoryCardCtrl *fn_80299F14(Task *parent) {
    return new TMemoryCardCtrl(parent);
}

TMemoryCardCtrl::TMemoryCardCtrl(Task *parent) : Task(parent) {
    int i;
    m_name = s_taskName;
    m_fileName[0] = 0;
    m_request = 0;
    m_step = 0;
    m_subStep = 0;
    m_fileCount = 0;
    for (i = 0; i < 100; i++) {
        m_slotStates[i] = 2;
    }
    m_result = 0;
    m_card = UnkMemoryCard_8029A228::fn_8029BDB4(0);
    m_file = fn_8029C16C(lbl_805F0388, 0, lbl_805843B8[0], 0, 1, 0, 1, "GAMENAME",
                                   "FILEINFO");
    if (m_card != 0) {
        switch (lbl_8057D6A0.m_region) {
        case 1:
            m_card->fn_8029A228(lbl_805F85D8, lbl_805F85E0);
            break;
        case 2:
            m_card->fn_8029A228(lbl_805F85D8, lbl_805F85E4);
            break;
        case 0:
        default:
            m_card->fn_8029A228(lbl_805F85D8, lbl_805F85DC);
            break;
        }
    }
    m_fileNameFormat = "SHADOWTHEHEDGEHOG";
    m_searchName = "SHADOWTHEHEDGEHOG";
    m_headerSize = (m_file->fn_8029BFB0() + 0x1F) & ~0x1F;
    m_imageSize = (m_headerSize + sizeof(UnkSaveData_800BB74C) + 0x1FFF) & ~0x1FFF;
    m_image = (u8 *)fn_80049B60(m_imageSize, 1, 2);
    m_saveData = m_image + m_headerSize;
    m_slotImages = 0;
    m_slotImage = 0;
    m_savedStamp = 0;
    m_checkStamp = 1;
    m_flags |= 0x100;
}

TMemoryCardCtrl::~TMemoryCardCtrl() {
    if (m_image != 0) {
        fn_80049B34(m_image);
    }
    if (m_slotImages != 0) {
        fn_80049B34(m_slotImages);
    }
    if (m_file != 0) {
        delete m_file;
    }
    if (m_card != 0) {
        delete m_card;
    }
    lbl_805F038C = 0;
}

void TMemoryCardCtrl::Tick(float dt) {
    int i;
    if (m_card != 0) {
        m_card->fn_8029B680();
        if (m_card->fn_8029BC20() != 0) {
            for (i = 0; i < 100; i++) {
                m_slotStates[i] = 2;
            }
        }
    }
    switch (m_request) {
    case 1:
        fn_8029986C(m_step);
        break;
    case 5:
        fn_80299780(m_step);
        break;
    case 2:
        fn_802994A0(m_step);
        break;
    case 3:
        fn_8029937C(m_step);
        break;
    case 4:
        fn_80299130(m_step);
        break;
    case 6:
        fn_80299618(m_step);
        break;
    case 7:
        fn_80299598(m_step);
        break;
    case 8:
        fn_802990AC(m_step);
        break;
    case 9:
        fn_80298F98(m_step);
        break;
    }
}

/* Requests: 2 load, 1 create, 4 save, 5 search; 7 format and 8 delete (names inferred). */
extern "C" bool fn_80299B4C(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(2, 0);
        return true;
    }
    return false;
}

extern "C" bool fn_80299AEC(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(4, 0);
        return true;
    }
    return false;
}

extern "C" bool fn_80299A8C(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(1, 0);
        return true;
    }
    return false;
}

extern "C" bool fn_80299A2C(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(5, 0);
        return true;
    }
    return false;
}

extern "C" bool fn_802999CC(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(7, 0);
        return true;
    }
    return false;
}

extern "C" bool fn_8029996C(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0 && ctrl->m_card->fn_8029BC18() == 0) {
        ctrl->fn_80298ECC(8, 0);
        return true;
    }
    return false;
}

/* The number of matching files the last search found. */
extern "C" s32 fn_80299950(TMemoryCardCtrl *ctrl) {
    if (ctrl->m_request == 0) {
        return ctrl->m_fileCount;
    }
    return 0;
}

/* Writes a new file. */
// fn_8029986C: step create
void TMemoryCardCtrl::fn_8029986C(int step) {
    switch (step) {
    case 0: {
        UnkSaveData_800BB74C *saveData = lbl_805F0390;
        saveData->m_stamp = fn_80051374();
        memset(m_image, 0, m_imageSize);
        fn_80298D88();
        m_file->fn_8029BE98(m_image);
        memcpy(m_saveData, lbl_805F0390, sizeof(UnkSaveData_800BB74C));
        fn_8029A104((UnkSaveData_800BB74C *)m_saveData);
        fn_8029A164((UnkSaveData_800BB74C *)m_saveData, 1);
        m_card->fn_8029BAA0(m_fileName, m_imageSize, m_image, m_file);
        m_step = 1;
        break;
    }
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            m_result = m_card->fn_8029BC10();
            fn_80298ECC(0, 0);
        }
        break;
    }
}

/* Counts the files whose name contains m_searchName. */
// fn_80299780: step search
void TMemoryCardCtrl::fn_80299780(int step) {
    switch (step) {
    case 0:
        if (m_card->fn_8029BC18() == 0) {
            m_card->fn_8029B868();
            m_step = 1;
        }
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            m_card->fn_8029B8BC(m_searchName);
            m_step = 2;
        }
        break;
    case 2:
        if (m_card->fn_8029BC18() == 0) {
            if (m_card->fn_8029BC10() == 0) {
                m_fileCount = m_card->fn_8029BC04();
            } else {
                m_fileCount = 0;
            }
            m_result = m_card->fn_8029BC10();
            fn_80298ECC(0, 0);
        }
        break;
    }
}

/* Reads the file of slot m_slot and records whether it is valid. */
// fn_80299618: step read slot
void TMemoryCardCtrl::fn_80299618(int step) {
    switch (step) {
    case 0:
        if (m_slotImages == 0) {
            m_slotImage = m_image;
        } else {
            m_slotImage = m_slotImages + m_imageSize * m_slot;
        }
        m_card->fn_8029B9B8(m_fileName, m_imageSize, m_slotImage);
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            UnkSaveData_800BB74C *saveData = (UnkSaveData_800BB74C *)(m_slotImage + m_headerSize);
            switch (m_card->fn_8029BC10()) {
            case 0:
                fn_8029A164(saveData, 0);
                if (!fn_8029A078(saveData)) {
                    m_slotStates[m_slot] = 3;
                } else {
                    m_slotStates[m_slot] = 1;
                }
                m_result = 0;
                break;
            case 9:
                m_slotStates[m_slot] = 0;
                m_result = 0;
                break;
            default:
                m_slotStates[m_slot] = 3;
                m_result = m_card->fn_8029BC10();
                break;
            }
            fn_80298ECC(0, 0);
        }
        break;
    }
}

/* Formats the card. */
// fn_80299598: step format
void TMemoryCardCtrl::fn_80299598(int step) {
    switch (step) {
    case 0:
        m_card->fn_8029BB24();
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            m_result = m_card->fn_8029BC10();
            fn_80298ECC(0, 0);
        }
        break;
    }
}

/* Loads the file into the game's save data. */
// fn_802994A0: step load
void TMemoryCardCtrl::fn_802994A0(int step) {
    switch (step) {
    case 0:
        m_card->fn_8029B9B8(m_fileName, m_imageSize, m_image);
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            switch (m_card->fn_8029BC10()) {
            case 0: {
                UnkSaveData_800BB74C *saveData = (UnkSaveData_800BB74C *)m_saveData;
                fn_8029A164(saveData, 0);
                if (!fn_8029A078(saveData)) {
                    m_result = 8;
                } else {
                    memcpy(lbl_805F0390, saveData, sizeof(UnkSaveData_800BB74C));
                    m_result = 0;
                }
                fn_80298ECC(0, 0);
                break;
            }
            default:
                m_result = m_card->fn_8029BC10();
                fn_80298ECC(0, 0);
                break;
            }
        }
        break;
    }
}

/* Loads the file if its stamp matches the game's. */
// fn_8029937C: step load checked
void TMemoryCardCtrl::fn_8029937C(int step) {
    switch (step) {
    case 0:
        m_card->fn_8029B9B8(m_fileName, m_imageSize, m_image);
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            switch (m_card->fn_8029BC10()) {
            case 0: {
                UnkSaveData_800BB74C *saveData = (UnkSaveData_800BB74C *)m_saveData;
                fn_8029A164(saveData, 0);
                if (!fn_8029A078(saveData)) {
                    m_result = 8;
                } else if (saveData->m_stamp != lbl_805F0390->m_stamp) {
                    m_result = 11;
                    fn_80298ECC(0, 0);
                } else {
                    memcpy(lbl_805F0390, saveData, sizeof(UnkSaveData_800BB74C));
                    m_result = 0;
                }
                fn_80298ECC(0, 0);
                break;
            }
            default:
                m_result = m_card->fn_8029BC10();
                fn_80298ECC(0, 0);
                break;
            }
        }
        break;
    }
}

/* Checks the file on the card, then overwrites it. */
// fn_80299130: step save
void TMemoryCardCtrl::fn_80299130(int step) {
    if (m_subStep == 0) {
        switch (step) {
        case 0:
            m_card->fn_8029B9B8(m_fileName, m_imageSize, m_image);
            m_step = 1;
            break;
        case 1:
            if (m_card->fn_8029BC18() == 0) {
                switch (m_card->fn_8029BC10()) {
                case 0: {
                    UnkSaveData_800BB74C *saveData = (UnkSaveData_800BB74C *)m_saveData;
                    fn_8029A164(saveData, 0);
                    if (!fn_8029A078(saveData)) {
                        m_result = 8;
                        fn_80298ECC(0, 0);
                    } else if (m_checkStamp != 0 && saveData->m_stamp != lbl_805F0390->m_stamp) {
                        m_result = 11;
                        fn_80298ECC(0, 0);
                    } else {
                        m_step = 0;
                        m_subStep = 1;
                    }
                    break;
                }
                default:
                    m_result = m_card->fn_8029BC10();
                    fn_80298ECC(0, 0);
                    break;
                }
            }
            break;
        }
    }
    if (m_subStep == 1) {
        switch (m_step) {
        case 0: {
            m_savedStamp = lbl_805F0390->m_stamp;
            UnkSaveData_800BB74C *saveData = lbl_805F0390;
            saveData->m_stamp = fn_80051374();
            memset(m_image, 0, m_imageSize);
            fn_80298D88();
            m_file->fn_8029BE98(m_image);
            memcpy(m_saveData, lbl_805F0390, sizeof(UnkSaveData_800BB74C));
            fn_8029A104((UnkSaveData_800BB74C *)m_saveData);
            fn_8029A164((UnkSaveData_800BB74C *)m_saveData, 1);
            m_card->fn_8029B93C(m_fileName, m_imageSize, m_image, m_file);
            m_step = 1;
            break;
        }
        case 1:
            if (m_card->fn_8029BC18() == 0) {
                switch (m_card->fn_8029BC10()) {
                case 0: {
                    m_result = 0;
                    fn_80298ECC(0, 0);
                    break;
                }
                default:
                    lbl_805F0390->m_stamp = m_savedStamp;
                    m_result = m_card->fn_8029BC10();
                    fn_80298ECC(0, 0);
                    break;
                }
            }
            break;
        }
    }
}

/* Deletes the file. */
// fn_802990AC: step delete
void TMemoryCardCtrl::fn_802990AC(int step) {
    switch (step) {
    case 0:
        m_card->fn_8029BA34(m_fileName);
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            m_result = m_card->fn_8029BC10();
            fn_80298ECC(0, 0);
        }
        break;
    }
}

/* Reads the file and checks its digest and stamp. */
// fn_80298F98: step verify
void TMemoryCardCtrl::fn_80298F98(int step) {
    switch (step) {
    case 0:
        m_card->fn_8029B9B8(m_fileName, m_imageSize, m_image);
        m_step = 1;
        break;
    case 1:
        if (m_card->fn_8029BC18() == 0) {
            switch (m_card->fn_8029BC10()) {
            case 0: {
                UnkSaveData_800BB74C *saveData = (UnkSaveData_800BB74C *)m_saveData;
                fn_8029A164(saveData, 0);
                if (!fn_8029A078(saveData)) {
                    m_result = 8;
                } else if (m_checkStamp != 0 && saveData->m_stamp != lbl_805F0390->m_stamp) {
                    m_result = 11;
                } else {
                    m_result = 0;
                }
                fn_80298ECC(0, 0);
                break;
            }
            default:
                m_result = m_card->fn_8029BC10();
                fn_80298ECC(0, 0);
                break;
            }
        }
        break;
    }
}

// fn_80298ECC: set request
void TMemoryCardCtrl::fn_80298ECC(int request, int slot) {
    int i;
    m_request = request;
    m_step = 0;
    m_subStep = 0;
    lbl_805F038C = 0;
    switch (request) {
    case 1:
        lbl_805F038C = 1;
        m_slot = 0;
        break;
    case 4:
        lbl_805F038C = 1;
        m_slot = 0;
        break;
    case 2:
    case 3:
    case 8:
    case 9:
        m_slot = 0;
        break;
    case 5:
        m_fileCount = 0;
        m_slot = 0;
        for (i = 0; i < 100; i++) {
            m_slotStates[i] = 2;
        }
        break;
    case 6:
        m_slot = slot;
        break;
    case 7:
        lbl_805F038C = 1;
        m_slot = 0;
        break;
    }
    sprintf(m_fileName, "%s", m_fileNameFormat);
}

/* Whether the request finished (behaviour inferred). */
extern "C" bool fn_80298EBC(TMemoryCardCtrl *ctrl) {
    return ctrl->m_request != 0;
}

extern "C" s32 fn_80298EB4(TMemoryCardCtrl *ctrl) {
    return ctrl->m_result;
}

/* Whether the card has room for the file. The parameter is const (as in the wrappers of
 * Game/VehicleBirdPath.cpp): only then does GC/2.7 read ctrl->m_card above the store of the link
 * register, the way retail does. */
extern "C" bool fn_80298E88(const TMemoryCardCtrl *ctrl) {
    return ctrl->m_card->fn_8029BBDC(ctrl->m_imageSize);
}

extern "C" void fn_80298E80(TMemoryCardCtrl *ctrl, u8 checkStamp) {
    ctrl->m_checkStamp = checkStamp;
}

extern "C" s32 fn_80298E5C(const TMemoryCardCtrl *ctrl) {
    return ctrl->m_card->fn_8029BC20();
}

/* Recreates the file description with the comment in the game's language. */
// fn_80298D88: rebuild file
void TMemoryCardCtrl::fn_80298D88() {
    char subComment[64];
    char comment[64];
    if (m_file != 0) {
        delete m_file;
    }
    if (lbl_8057D6A0.m_region == 0) {
        sprintf(comment, "\x83\x56\x83\x83\x83\x68\x83\x45\x81\x45\x83\x55\x81\x45\x83\x77\x83\x62"
                         "\x83\x57\x83\x7A\x83\x62\x83\x4F");
        sprintf(subComment, "\x83\x51\x81\x5B\x83\x80\x83\x66\x81\x5B\x83\x5E");
    } else {
        sprintf(comment, "SHADOW THE HEDGEHOG");
        sprintf(subComment, "GAME DATA");
    }
    m_file = fn_8029C16C(lbl_805F0388, 0, lbl_805843B8[0], 0, 1, 0, 1, comment,
                                   subComment);
}
