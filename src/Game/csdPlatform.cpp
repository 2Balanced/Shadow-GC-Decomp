/* csdPlatform.cpp (file name inferred from the class UnkCPlatformRW_80362DB0, which the library's assert
 * messages name, and its base UnkCPlatform_80361E80; the library's records name no file here): the platform
 * layer the Chao CSD library draws and prints through, which the game installs, and the chunk
 * identifiers of the project file format, which the platform sets up. All names are inferred.
 * Code generation follows Game/csdLoader.cpp. */
#include <dolphin/types.h>

#include "Game/CsdLib.h"

#pragma pool_data off

/* The MSL variable argument list (layout of the PowerPC EABI va_list; see
 * Game/PjsEventActionManager.cpp). */
typedef struct __va_list_struct {
    char gpr;
    char fpr;
    char reserved[2];
    char *input_arg_area;
    char *reg_save_area;
} va_list[1];
#define va_start(ap, fmt) ((void)fmt, __builtin_va_info(&ap))
#define va_end(ap) ((void)0)

extern "C" {
/* MSL vsnprintf (the symbol is still a placeholder). */
int fn_803A9350(char *s, u32 n, const char *format, va_list arg);
}

namespace Chao {
namespace CSD {

/* The chunk identifiers of a project file ('NGIF', 'NGTL', ...; set by the platform). */
#pragma pool_data on
// lbl_805859E0: chunk info
u32 lbl_805859E0;
// lbl_805859E4: chunk tex list
u32 lbl_805859E4;
// lbl_805859E8: chunk object
u32 lbl_805859E8;
// lbl_805859EC: chunk motion
u32 lbl_805859EC;
// lbl_805859F0: chunk mm
u32 lbl_805859F0;
// lbl_805859F4: chunk mc
u32 lbl_805859F4;
// lbl_805859F8: chunk ml
u32 lbl_805859F8;
// lbl_805859FC: chunk ma
u32 lbl_805859FC;
// lbl_80585A00: chunk li
u32 lbl_80585A00;
// lbl_80585A04: chunk ca
u32 lbl_80585A04;
// lbl_80585A08: chunk mt
u32 lbl_80585A08;
// lbl_80585A0C: chunk nn
u32 lbl_80585A0C;
// lbl_80585A10: chunk offsets
u32 lbl_80585A10;
// lbl_80585A14: chunk end
u32 lbl_80585A14;

// lbl_80585A18: platform
static UnkCPlatform_80361E80 *lbl_80585A18;
#pragma pool_data off

// fn_80361CF8: terminate
void fn_80361CF8() {
    fn_8035F394();
}

} // namespace CSD
} // namespace Chao

using namespace Chao::CSD;

/* Prints an error message and stops. */
extern "C" void fn_80361D18(const char *format, ...) {
    char buffer[0x100];
    va_list args;
    va_start(args, format);
    fn_803A9350(buffer, 0x100, format, args);
    va_end(args);
    lbl_80585A18->fn_80362E7C(buffer);
    for (;;) {
    }
}

/* Prints a message. */
extern "C" void fn_80361DC4(const char *format, ...) {
    char buffer[0x100];
    va_list args;
    va_start(args, format);
    fn_803A9350(buffer, 0x100, format, args);
    va_end(args);
    lbl_80585A18->fn_80362E7C(buffer);
}

namespace Chao {
namespace CSD {

// fn_80361E80: end platform
void fn_80361E80(UnkCPlatform_80361E80 *platform) {
    platform->m_beginCount--;
    if (platform->m_beginCount == 0) {
        platform->End();
    }
}

// fn_80361EC4: begin platform
void fn_80361EC4(UnkCPlatform_80361E80 *platform) {
    if (platform->m_beginCount == 0) {
        platform->Begin();
    }
    platform->m_beginCount++;
}

// fn_80361F14: get platform
UnkCPlatform_80361E80 *fn_80361F14() {
    return lbl_80585A18;
}

// fn_80361F24: set platform
void fn_80361F24(UnkCPlatform_80361E80 *platform) {
    lbl_80585A18 = platform;
}

} // namespace CSD
} // namespace Chao
