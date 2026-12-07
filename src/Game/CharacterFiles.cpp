/* The character model files (class names inferred; the game has no RTTI for them): a table of the
 * twenty character/<name>.one files, each loaded on first use and unloaded when its last user lets
 * go, and the set-up and clean-up of the twelve characters' tasks, which hold one reference each.
 * File name inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). */
#include "Game/CharacterFiles.h"
#include "Game/ResourceOneFile.h"
#include "Game/WeaponBase.h"
#include "boost/scoped_ptr.hpp"

extern "C" {
/* The loader's state of a slot (3 loaded; see BKTankController.cpp), and adding a resource to the
 * loader, which returns its slot (behaviours inferred). */
s32 fn_80012408(void *loader, s32 slot);
s32 fn_800128D8(void *loader, ResourceOneFile *resource);
}

/* The file index of each character type (meaning inferred). */
s32 lbl_8054D8D8[] = {
    0x14, 0x0, 0x1, 0x2, 0x3, 0x4, 0x5, 0x6, 0x7, 0x8, 0x9, 0xA, 0xB, 0x0, 0xC, 0xF, 0x10, 0x11, 0x12, 0x13,
};

/* The files. */
const char *lbl_8054D928[] = {
    "character/sonic.one",
    "character/tails.one",
    "character/knuckles.one",
    "character/amy.one",
    "character/rouge.one",
    "character/omega.one",
    "character/vector.one",
    "character/espio.one",
    "character/maria.one",
    "character/bee.one",
    "character/eggmonitor.one",
    "character/doomseye.one",
    "character/shadow.one",
    "character/eshadow.one",
    "character/supershadow.one",
    "character/shadow2py.one",
    "character/shadow2pmtlp.one",
    "character/shadow2pmtlb.one",
    "character/shadow2pcnno.one",
    "character/shadow2pcnng.one",
};

UnkCharacterFile_8027ACEC::UnkCharacterFile_8027ACEC() : m_handle(-1), m_refCount(0), m_acquired(false) {}

UnkCharacterFile_8027ACEC::~UnkCharacterFile_8027ACEC() {}

void UnkCharacterFile_8027ACEC::fn_8027ADC0() {
    if (m_handle == -1) {
        void *loader = fn_800122D4();
        m_handle = fn_800128D8(loader, new ResourceOneFile(lbl_8054D928[m_index], false));
    }
    m_refCount++;
}

void UnkCharacterFile_8027ACEC::fn_8027AD6C() {
    m_refCount--;
    if (m_refCount <= 0) {
        fn_800127F8(fn_800122D4(), m_handle);
        m_handle = -1;
    }
}

void UnkCharacterFile_8027ACEC::fn_8027AD2C() {
    if (!m_acquired) {
        fn_8027ADC0();
        m_acquired = true;
    }
}

void UnkCharacterFile_8027ACEC::fn_8027ACEC() {
    if (m_acquired) {
        fn_8027AD6C();
        m_acquired = false;
    }
}

UnkCharacterFileTable_8027AB54::UnkCharacterFileTable_8027AB54() {
    for (int i = 0; i < 20; i++) {
        m_files[i].m_index = i;
    }
}

UnkCharacterFileManager_8027A9A8::UnkCharacterFileManager_8027A9A8() : m_table(new UnkCharacterFileTable_8027AB54) {}

UnkCharacterFileManager_8027A9A8::~UnkCharacterFileManager_8027A9A8() {}

bool UnkCharacterFileManager_8027A9A8::fn_8027AAA4(int index) {
    void *loader = fn_800122D4();
    s32 handle = fn_8027AB1C(index);
    switch (fn_80012408(loader, handle)) {
    case 3:
        return true;
    case 4:
    default:
        return false;
    }
}

void UnkCharacterFileManager_8027A9A8::fn_8027AA78(int index) {
    m_table->m_files[index].fn_8027ADC0();
}

void UnkCharacterFileManager_8027A9A8::fn_8027AA4C(int index) {
    m_table->m_files[index].fn_8027AD6C();
}

void UnkCharacterFileManager_8027A9A8::fn_8027AA20(int index) {
    m_table->m_files[index].fn_8027AD2C();
}

void UnkCharacterFileManager_8027A9A8::fn_8027A9F4(int index) {
    m_table->m_files[index].fn_8027ACEC();
}

// fn_8027A9A8: release all
void UnkCharacterFileManager_8027A9A8::fn_8027A9A8() {
    for (int i = 0; i < 20; i++) {
        m_table->m_files[i].fn_8027ACEC();
    }
}

extern "C" s32 fn_8027A994(int type) {
    return lbl_8054D8D8[type];
}

/* The character tasks' set-up and clean-up (names inferred). */
// fn_8027A960: acquire character
static void fn_8027A960(int index) {
    fn_80078C88()->fn_8027AA20(index);
}

// fn_8027A92C: release character
static void fn_8027A92C(int index) {
    fn_80078C88()->fn_8027A9F4(index);
}

// fn_8027A908: initialize sonic
static void fn_8027A908() {
    fn_8027A960(0);
}

// fn_8027A8E4: initialize tails
static void fn_8027A8E4() {
    fn_8027A960(1);
}

// fn_8027A8C0: initialize knuckles
static void fn_8027A8C0() {
    fn_8027A960(2);
}

// fn_8027A89C: initialize amy
static void fn_8027A89C() {
    fn_8027A960(3);
}

// fn_8027A878: initialize rouge
static void fn_8027A878() {
    fn_8027A960(4);
}

// fn_8027A854: initialize omega
static void fn_8027A854() {
    fn_8027A960(5);
}

// fn_8027A830: initialize vector
static void fn_8027A830() {
    fn_8027A960(6);
}

// fn_8027A80C: initialize espio
static void fn_8027A80C() {
    fn_8027A960(7);
}

// fn_8027A7E8: initialize maria
static void fn_8027A7E8() {
    fn_8027A960(8);
}

// fn_8027A7C4: initialize charmy
static void fn_8027A7C4() {
    fn_8027A960(9);
}

// fn_8027A7A0: initialize eggman
static void fn_8027A7A0() {
    fn_8027A960(10);
}

// fn_8027A77C: initialize dooms eye
static void fn_8027A77C() {
    fn_8027A960(11);
}

// fn_8027A758: finalize sonic
static void fn_8027A758() {
    fn_8027A92C(0);
}

// fn_8027A734: finalize tails
static void fn_8027A734() {
    fn_8027A92C(1);
}

// fn_8027A710: finalize knuckles
static void fn_8027A710() {
    fn_8027A92C(2);
}

// fn_8027A6EC: finalize amy
static void fn_8027A6EC() {
    fn_8027A92C(3);
}

// fn_8027A6C8: finalize rouge
static void fn_8027A6C8() {
    fn_8027A92C(4);
}

// fn_8027A6A4: finalize omega
static void fn_8027A6A4() {
    fn_8027A92C(5);
}

// fn_8027A680: finalize vector
static void fn_8027A680() {
    fn_8027A92C(6);
}

// fn_8027A65C: finalize espio
static void fn_8027A65C() {
    fn_8027A92C(7);
}

// fn_8027A638: finalize maria
static void fn_8027A638() {
    fn_8027A92C(8);
}

// fn_8027A614: finalize charmy
static void fn_8027A614() {
    fn_8027A92C(9);
}

// fn_8027A5F0: finalize eggman
static void fn_8027A5F0() {
    fn_8027A92C(10);
}

// fn_8027A5CC: finalize dooms eye
static void fn_8027A5CC() {
    fn_8027A92C(11);
}

UnkWeaponTaskInfo lbl_8054D978 = {
    "Sonic", fn_8027A908, fn_8027A758, 0, 0, 0x80, 0x01910400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054D99C = {
    "Tails", fn_8027A8E4, fn_8027A734, 0, 0, 0x80, 0x01920400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054D9C0 = {
    "Knuckles", fn_8027A8C0, fn_8027A710, 0, 0, 0x80, 0x01930400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054D9E4 = {
    "Amy", fn_8027A89C, fn_8027A6EC, 0, 0, 0x80, 0x01940400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DA08 = {
    "Rouge", fn_8027A878, fn_8027A6C8, 0, 0, 0x80, 0x01950400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DA2C = {
    "Omega", fn_8027A854, fn_8027A6A4, 0, 0, 0x80, 0x01960400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DA50 = {
    "Vector", fn_8027A830, fn_8027A680, 0, 0, 0x80, 0x01970400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DA74 = {
    "Espio", fn_8027A80C, fn_8027A65C, 0, 0, 0x80, 0x01980400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DA98 = {
    "Maria", fn_8027A7E8, fn_8027A638, 0, 0, 0x80, 0x01990400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DABC = {
    "Charmy", fn_8027A7C4, fn_8027A614, 0, 0, 0x80, 0x019A0400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DAE0 = {
    "Eggman", fn_8027A7A0, fn_8027A5F0, 0, 0, 0x80, 0x019B0400, 0, 0,
};

UnkWeaponTaskInfo lbl_8054DB04 = {
    "DoomsEye", fn_8027A77C, fn_8027A5CC, 0, 0, 0x80, 0x019C0400, 0, 0,
};
