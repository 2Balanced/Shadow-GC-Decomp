#ifndef GAME_CSDFILESYSTEM_H
#define GAME_CSDFILESYSTEM_H

/* The file system the Chao CSD library loads through (Game/csdFileSystem.cpp), which the game
 * installs (Game/csdFileSystemRW.cpp is its implementation). It keeps the directory that file names
 * are relative to. Names are inferred. The includer includes <string> first. */

#include <dolphin/types.h>

#include "Game/CsdLib.h"

namespace Chao {
namespace CSD {

/* The empty directory a file system starts with (Game/csdRW.cpp, which constructs the file system):
 * retail passes an eight-byte block of zeros there, not a one-byte string. */
extern const char lbl_80513038[8];

class UnkCFileSystem_80361798 {
  public:
    /* (The empty inline call keeps the constructor out of line; see UnkCPlatform_80361E80 in Game/CsdLib.h.) */
    UnkCFileSystem_80361798() : m_directory(lbl_80513038) {
        __csd_nothing();
    }

    /* Returns the size of a file, and reads a file into out. */
    virtual u32 Load(const char *path) = 0;
    virtual bool Load(void *out, const char *path) = 0;
    virtual ~UnkCFileSystem_80361798() {}

    void fn_80361798(char *buffer, u32 size);
    void fn_803617DC(const char *path);
    bool fn_80361854(void *out, const char *name);
    u32 fn_803618A4(const char *name);
    void fn_803618F0(char *out, const char *name);

    /* 0x4 */ std::string m_directory;
};

/* The file system of the RenderWare build (Game/csdFileSystemRW.cpp; name inferred). */
class UnkCFileSystemRW_80362BD4 : public UnkCFileSystem_80361798 {
  public:
    UnkCFileSystemRW_80362BD4() {}
    virtual u32 Load(const char *path);
    virtual bool Load(void *out, const char *path);
    virtual ~UnkCFileSystemRW_80362BD4();
};

} // namespace CSD
} // namespace Chao

#endif
