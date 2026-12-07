/* csdRW.cpp (file name inferred): the RenderWare build of the Chao CSD library as the game installs
 * it. InitializeRW, which the game calls once (0x800424DC), installs a GameCube platform, an allocator
 * on RenderWare's memory functions, the RenderWare file system and the two RenderWare texture list
 * types, starts the library and sets the chunk identifiers of the project files. All names are
 * inferred, except CMemoryAlloc (from game RTTI). The '.RW2' texture list's own functions are a
 * translation unit of their own (Game/csdTexListRW2.cpp, wave 42): the game's split held both
 * objects, and the 8-byte alignment of that one's .rodata, .data and .bss behind this one's is the
 * 4-byte hole retail has between CMemoryAllocRW's vtable and CTexListRW2's.
 *
 * Code generation follows Game/csdTexListRW.cpp (deferred inlining: functions come out in reverse
 * definition order), with data pooling on, as InitializeRW addresses its static objects from one
 * base. MSL_STRING_CTOR_EXTERN: the unit calls the game's string constructor and has no copy of its
 * own. */
#define CSD_RCPTR_DEALLOC_CTOR
#define MSL_STRING_CTOR_EXTERN
#include <string>

#include <dolphin/types.h>

#include "Game/CsdFileSystem.h"
#include "Game/CsdPlatformRW.h"
#include "Game/CsdTexListRW.h"
#include "Game/CsdTexListRW2.h"

extern "C" {
/* Installs the library's allocator (Game/csdBase.cpp). */
void fn_803605BC(Chao::CSD::CMemoryAlloc *allocator);
}

namespace Chao {
namespace CSD {

/* Game/csdPlatform.cpp, Game/csdFileSystem.cpp, Game/csdScreen.cpp, Game/csdTexList.cpp */
void fn_80361F24(CPlatform *platform);
CFileSystem *fn_803619F8(CFileSystem *fileSystem);
void fn_80361C6C(float w, float h);
void fn_80362220(CTexList *prototype);

/* See Game/CsdFileSystem.h. */
// lbl_80513038: no directory
const char lbl_80513038[8] = "";

/* The platform of the GameCube build: big-endian, so the project files need no swapping. */
class CPlatformRWGC : public CPlatformRW {
  public:
    CPlatformRWGC() {}
    virtual ~CPlatformRWGC();
    virtual s32 fn_80363BE8();
};

/* The library's allocator on RenderWare's memory functions. */
class CMemoryAllocRW : public CMemoryAlloc {
  public:
    CMemoryAllocRW() {}
    virtual void *Allocate(u32 size);
    virtual void Deallocate(void *p);
};

void CMemoryAllocRW::Deallocate(void *p) {
    lbl_805F15B4->fpFree(p);
}

void *CMemoryAllocRW::Allocate(u32 size) {
    return lbl_805F15B4->fpMalloc(size, 0x30000);
}

/* Sets the library up for the game (width and height are the screen size the projects are laid
 * out for). */
// fn_80363BF0: initialize rw
void fn_80363BF0(float width, float height) {
    /* Eight bytes of .bss that nothing reads come first in retail; their purpose is unknown. */
    static u32 s_unknown[2];
    static CPlatformRWGC lbl_80585A18;
    fn_80361F24(&lbl_80585A18);
    static CMemoryAllocRW lbl_80585988;
    fn_803605BC(&lbl_80585988);
    Initialize();
    static CFileSystemRW s_fileSystem;
    fn_803619F8(&s_fileSystem);
    static CTexListRW s_texList;
    static CTexListRW2 s_texList2;
    fn_80362220(&s_texList);
    fn_80362220(&s_texList2);
    fn_80361C6C(width, height);
    lbl_805859E0 = 'NGIF';
    lbl_805859E4 = 'NGTL';
    lbl_805859E8 = 'NGOB';
    lbl_805859EC = 'NGMO';
    lbl_805859F0 = 'NGMM';
    lbl_805859F4 = 'NGMC';
    lbl_805859F8 = 'NGML';
    lbl_805859FC = 'NGMA';
    lbl_80585A00 = 'NGLI';
    lbl_80585A04 = 'NGCA';
    lbl_80585A08 = 'NGMT';
    lbl_80585A0C = 'NGNN';
    lbl_80585A10 = 'NOF0';
    lbl_80585A14 = 'NEND';
}

// fn_80363BE8: is swapped
s32 CPlatformRWGC::fn_80363BE8() {
    return 1;
}

CPlatformRWGC::~CPlatformRWGC() {
}

} // namespace CSD
} // namespace Chao
