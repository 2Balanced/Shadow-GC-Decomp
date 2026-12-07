#ifndef GAME_CHARACTERFILES_H
#define GAME_CHARACTERFILES_H

#include <dolphin/types.h>
#include "boost/scoped_ptr.hpp"
#include "size_assert.h"

/* The character model files (character/<name>.one) loaded on demand, with a reference count per
 * file (class, member and method names inferred; the game has no RTTI for them). The game keeps
 * one UnkCharacterFileManager_8027A9A8 in a function-local static (fn_80078C88). Defined in
 * Game/CharacterFiles.cpp. */
class UnkCharacterFile_8027ACEC {
  public:
    UnkCharacterFile_8027ACEC();
    ~UnkCharacterFile_8027ACEC();

    /* Load and unload the file, counting references (0x8027ADC0 and 0x8027AD6C). */
    void fn_8027ADC0();
    void fn_8027AD6C();
    /* Take and drop the one reference the character tasks hold (0x8027AD2C and 0x8027ACEC). */
    void fn_8027AD2C();
    void fn_8027ACEC();

    /* 0x0 */ s32 m_index; /* into the file name table */
    /* 0x4 */ s32 m_handle; /* the loader slot, -1 when not loaded */
    /* 0x8 */ s32 m_refCount;
    /* 0xC */ bool m_acquired;
};
SIZE_ASSERT(UnkCharacterFile_8027ACEC, 0x10);

class UnkCharacterFileTable_8027AB54 {
  public:
    UnkCharacterFileTable_8027AB54();

    /* Written through a pointer: retail calls the smart pointer's operator-> out of line before
     * it (see Coaster.cpp). */
    void GetHandle(int index, s32 *handle) {
        *handle = m_files[index].m_handle;
    }

    /* 0x000 */ UnkCharacterFile_8027ACEC m_files[20];
};
SIZE_ASSERT(UnkCharacterFileTable_8027AB54, 0x140);

class UnkCharacterFileManager_8027A9A8 {
  public:
    UnkCharacterFileManager_8027A9A8();
    ~UnkCharacterFileManager_8027A9A8();

    void fn_8027A9A8();
    void fn_8027A9F4(int index);
    void fn_8027AA20(int index);
    void fn_8027AA4C(int index);
    void fn_8027AA78(int index);
    /* Whether the file of index has finished loading (loader state 3). */
    bool fn_8027AAA4(int index);

    /* The loader slot of the file of index. */
#ifdef CHARACTER_FILES_GET_HANDLE_EXTERN
    /* Declared only: a unit linked before Game/CharacterFiles.cpp would otherwise emit the weak
     * copy the linker keeps (the game's is 0x8027AB1C; see Game/PlayerShadow.cpp). */
    s32 fn_8027AB1C(int index);
#else
    s32 fn_8027AB1C(int index) {
        s32 handle;
        m_table->GetHandle(index, &handle);
        return handle;
    }
#endif

    /* 0x0 */ boost::scoped_ptr<UnkCharacterFileTable_8027AB54> m_table;
};
SIZE_ASSERT(UnkCharacterFileManager_8027A9A8, 0x4);

extern "C" {
/* The game's UnkCharacterFileManager_8027A9A8. */
UnkCharacterFileManager_8027A9A8 *fn_80078C88(void);
/* The file index of character type type (0x8027A994). */
s32 fn_8027A994(int type);
}

#endif
