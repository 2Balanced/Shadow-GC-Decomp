/* csdFileSystem.cpp (file name inferred; the library's records name no file here): the file system
 * the Chao CSD library loads through, which the game installs, and the directory file names are
 * relative to. All names are inferred.
 *
 * Code generation follows Game/csdLoader.cpp. MSL_STRING_COMPARE declares basic_string::compare and
 * the operator!= this unit emits (see <string>). */
#include <stdio.h>
#include <string.h>

#define MSL_STRING_DEFAULT_CTOR
#define MSL_STRING_COMPARE
#include <string>

#include <dolphin/types.h>

#include "Game/CsdFileSystem.h"
#include "Game/CsdLib.h"

#pragma pool_data off

extern "C" {
/* MSL strncpy (the symbol is still a placeholder). */
char *fn_803ACABC(char *dst, const char *src, u32 size);
}

namespace Chao {
namespace CSD {

#pragma pool_data on
static UnkCFileSystem_80361798 *lbl_805859A0;
#pragma pool_data off

void fn_80361738(char *buffer, u32 size) {
    lbl_805859A0->fn_80361798(buffer, size);
}

void fn_80361768(const char *path) {
    lbl_805859A0->fn_803617DC(path);
}

void UnkCFileSystem_80361798::fn_80361798(char *buffer, u32 size) {
    fn_803ACABC(buffer, m_directory.c_str(), size);
}

void UnkCFileSystem_80361798::fn_803617DC(const char *path) {
    char buffer[0x200];
    strcpy(buffer, path);
    switch (buffer[strlen(buffer) - 1]) {
    case '\\':
    case '/':
        buffer[strlen(buffer) - 1] = 0;
        break;
    }
    m_directory = buffer;
}

bool UnkCFileSystem_80361798::fn_80361854(void *out, const char *name) {
    char path[0x200];
    fn_803618F0(path, name);
    return Load(out, path);
}

u32 UnkCFileSystem_80361798::fn_803618A4(const char *name) {
    char path[0x200];
    fn_803618F0(path, name);
    return Load(path);
}

// fn_803618F0: make path
void UnkCFileSystem_80361798::fn_803618F0(char *out, const char *name) {
    if (m_directory != "") {
        const char *directory = m_directory.c_str();
        sprintf(out, "%s/%s", directory, name);
    } else {
        strcpy(out, name);
    }
}

bool fn_80361998(void *out, const char *name) {
    return lbl_805859A0->fn_80361854(out, name);
}

u32 fn_803619C8(const char *name) {
    return lbl_805859A0->fn_803618A4(name);
}

/* Installs fileSystem unless it is zero; returns the one installed before (or the current one). */
// fn_803619F8: set file system
UnkCFileSystem_80361798 *fn_803619F8(UnkCFileSystem_80361798 *fileSystem) {
    if (fileSystem != 0) {
        UnkCFileSystem_80361798 *old = lbl_805859A0;
        lbl_805859A0 = fileSystem;
        return old;
    }
    return lbl_805859A0;
}

} // namespace CSD
} // namespace Chao
