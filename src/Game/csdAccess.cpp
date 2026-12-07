/* csdAccess.cpp (file name from the allocator's records): the lookups of the Chao CSD 2D library
 * into a loaded project. A project's scene tree is a tree of scene nodes; each node holds its
 * scenes and its child nodes together with name tables sorted for bsearch. Paths separate node
 * names with '/'. The file also holds the default values of the cast attributes and the lookup of
 * an attribute in a cast's packed attribute list. All names are inferred.
 *
 * The CSD library is built with its own flags (configure.py): no small data (-sdata 0 -sdata2 0)
 * and automatic inlining one level deep (-inline auto,level=1), so functions come out in
 * definition order and only functions that call no inline function are inlined. Its read-only
 * data is declared const (GC/2.7 then keeps loads of it out of loops).
 *
 * Matching since wave 44. InitCast (0x8035C294) uses five float constants, and retail addresses
 * each of them alone (lis/addi/lfs) although it pools the file's static variables; no function of
 * the CSD library reaches a string or float constant through a pooled base. The mechanism (found
 * with small test units, probes/Game_csdAccess_W44.py): GC/2.7 gives a section its pooled base
 * ('...rodata.0') only when the first object the unit puts into that section is not weak. A weak
 * const object ahead of the first constant (a `__declspec(weak)` const, or the static const of an
 * inline function that is used) leaves .rodata without a base, so every later string and float
 * constant is addressed on its own, while .bss and .data keep theirs. The library's headers
 * evidently put such an object first into every unit's .rodata (the linker drops unreferenced
 * weak objects, so retail shows none); kCsdWeakRodataHead below stands for it.
 * Earlier attempts, for the record: `#pragma pool_data off` around InitCast gives the constant
 * loads but stops pooling the statics (wave 41, 38 rows; the state is read per function); the
 * statics in one struct (19 rows); -pool, -opt, -str and compilers 1.0 to 3.0a5 change nothing
 * (waves 41 and 43, probes/Game_csdAccess_W41*.py and _W43*.py).
 */
#include <string.h>

#include <dolphin/types.h>
#include "size_assert.h"

extern "C" {
/* MSL bsearch and strncpy/strncmp (the symbols are still placeholders). */
void *fn_803A7B40(const void *key, const void *base, u32 count, u32 size,
                  int (*compare)(const void *, const void *));
int fn_803AC8DC(const char *a, const char *b, u32 size);
char *fn_803ACABC(char *dst, const char *src, u32 size);
/* The CSD allocator (behaviour inferred): allocating with the source file and line, and freeing. */
void *fn_80360564(u32 size, const char *file, int line);
void fn_80360528(void *p);
/* Sets a cast's matrix to the identity (csdMatrix.cpp; behaviour inferred). */
void fn_8036017C(void *cast);
}

namespace Chao {
namespace CSD {

/* The first object of the unit's .rodata is weak (see the header comment); nothing refers to it and
 * the linker drops it. */
__declspec(weak) extern const s32 kCsdWeakRodataHead = 0;

/* strchr for a modifiable string (the C++ overload of the original library headers, which is
 * inline). */
inline char *FindChar(char *s, int c) {
    return strchr(s, c);
}

/* An entry of a sorted name table. */
struct UnkSNameIndex_8035BA28 {
    /* 0x0 */ const char *m_name;
    /* 0x4 */ s32 m_index;
};

/* A key to search a name table with (the path lookups build it with a constructor). */
struct SNameKey : public UnkSNameIndex_8035BA28 {
    SNameKey(const char *name) {
        m_name = name;
        m_index = -1;
    }
};

/* An entry of a sorted name table with two values. */
struct UnkSNameIndex2_80366468 {
    /* 0x0 */ const char *m_name;
    /* 0x4 */ s32 m_index;
    /* 0x8 */ s32 m_value;
};

struct SScene;

/* A node of a project's scene tree. */
struct UnkSSceneNode_8035BA84 {
    /* 0x00 */ s32 m_sceneCount;
    /* 0x04 */ SScene **m_scenes;
    /* 0x08 */ UnkSNameIndex_8035BA28 *m_sceneIndex;
    /* 0x0C */ s32 m_childCount;
    /* 0x10 */ const UnkSSceneNode_8035BA84 *m_children;
    /* 0x14 */ UnkSNameIndex_8035BA28 *m_childIndex;
};
SIZE_ASSERT(UnkSSceneNode_8035BA84, 0x18);

/* A loaded project. */
struct Project {
    /* 0x0 */ UnkSSceneNode_8035BA84 *m_root;
    /* 0x4 */ const char *m_name;
};

/* The owner of a UnkSNameIndex2_80366468 table (only the table is used here). */
struct UnkSNameTable2Owner_8035C0AC {
    /* 0x00 */ u8 field_0x0[0x2C];
    /* 0x2C */ s32 m_count;
    /* 0x30 */ UnkSNameIndex2_80366468 *m_entries;
};

/* A cast attribute value. */
struct UnkCValue_8035C414 {
    UnkCValue_8035C414() : m_int(0) {}

    union {
        s32 m_int;
        f32 m_float;
    };
};

int fn_8035C3C4(const void *a, const void *b);
int fn_8035C3EC(const void *a, const void *b);
int fn_8035BEDC(const char *path);
void fn_8035BF0C(char *path);
void fn_8035BF94(char *dst, const char *path);

/* Packs two floats into one 64-bit value. */
// fn_8035BA0C: pack float 2
u64 fn_8035BA0C(f32 x, f32 y) {
    union {
        f32 m_floats[2];
        u64 m_value;
    } value;
    value.m_floats[0] = x;
    value.m_floats[1] = y;
    return value.m_value;
}

/* The index stored for name, or -1. */
// fn_8035BA28: find index
s32 fn_8035BA28(const UnkSNameIndex_8035BA28 *table, s32 count, const char *name) {
    UnkSNameIndex_8035BA28 key;
    key.m_name = name;
    key.m_index = -1;
    UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, table, count, sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        return found->m_index;
    }
    return -1;
}

/* The node at path below node. */
// fn_8035BA84: find node
const UnkSSceneNode_8035BA84 *fn_8035BA84(char *path, const UnkSSceneNode_8035BA84 *node) {
    if (fn_8035BEDC(path)) {
        char *head = (char *)fn_80360564(strlen(path) + 1, "csdAccess.cpp", 0x416);
        if (head == 0) {
            return 0;
        }
        fn_8035BF94(head, path);
        SNameKey key(head);
        UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_childIndex, node->m_childCount,
                                                      sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
        fn_80360528(head);
        if (found != 0) {
            fn_8035BF0C(path);
            return fn_8035BA84(path, &node->m_children[found->m_index]);
        }
        return 0;
    }
    SNameKey key(path);
    UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_childIndex, node->m_childCount,
                                                  sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        return &node->m_children[found->m_index];
    }
    return 0;
}

/* The node called name anywhere below node. */
const UnkSSceneNode_8035BA84 *SearchNode(const char *name, const UnkSSceneNode_8035BA84 *node) {
    UnkSNameIndex_8035BA28 key;
    key.m_name = name;
    key.m_index = -1;
    UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_childIndex, node->m_childCount,
                                                  sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        return &node->m_children[found->m_index];
    }
    for (s32 i = 0; i < node->m_childCount; i++) {
        const UnkSSceneNode_8035BA84 *result = SearchNode(name, &node->m_children[i]);
        if (result != 0) {
            return result;
        }
    }
    return 0;
}

/* The node at path, whose first name is the project's. */
const UnkSSceneNode_8035BA84 *fn_8035BCD0(const char *path, const Project *project) {
    char *copy = (char *)fn_80360564(strlen(path) + 1, "csdAccess.cpp", 0x3C5);
    strcpy(copy, path);
    if (fn_803AC8DC(copy, project->m_name, FindChar(copy, '/') - copy) != 0) {
        return 0;
    }
    fn_8035BF0C(copy);
    const UnkSSceneNode_8035BA84 *node = fn_8035BA84(copy, project->m_root);
    fn_80360528(copy);
    return node;
}

/* The node called name anywhere in the project. */
const UnkSSceneNode_8035BA84 *SearchNode(const char *name, const Project *project) {
    return SearchNode(name, project->m_root);
}

/* The scene at path below node; its table name goes to name. */
SScene *fn_8035BD9C(char *path, const UnkSSceneNode_8035BA84 *node, const char **name) {
    if (fn_8035BEDC(path)) {
        char *head = (char *)fn_80360564(strlen(path) + 1, "csdAccess.cpp", 0x305);
        if (head == 0) {
            return 0;
        }
        fn_8035BF94(head, path);
        SNameKey key(head);
        UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_childIndex, node->m_childCount,
                                                      sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
        fn_80360528(head);
        if (found != 0) {
            fn_8035BF0C(path);
            return fn_8035BD9C(path, &node->m_children[found->m_index], name);
        }
        return 0;
    }
    SNameKey key(path);
    UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_sceneIndex, node->m_sceneCount,
                                                  sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        if (name != 0) {
            *name = node->m_sceneIndex[found->m_index].m_name;
        }
        return node->m_scenes[found->m_index];
    }
    return 0;
}

/* Whether path holds a separator. */
// fn_8035BEDC: has separator
int fn_8035BEDC(const char *path) {
    bool result = strchr(path, '/') != 0;
    return result;
}

/* Removes the first name and its separator from path. */
void fn_8035BF0C(char *path) {
    char *copy = (char *)fn_80360564(strlen(path) + 1, "csdAccess.cpp", 0x2D3);
    if (copy == 0) {
        strcpy(path, "");
        return;
    }
    strcpy(copy, path);
    strcpy(path, FindChar(path, '/') + 1);
    fn_80360528(copy);
}

/* Copies the first name of path to dst. */
// fn_8035BF94: copy head
void fn_8035BF94(char *dst, const char *path) {
    const char *separator = strchr(path, '/');
    fn_803ACABC(dst, path, (u32)separator - (u32)path);
    dst[separator - path] = 0;
}

/* The scene at path, whose first name is the project's; its table name goes to name. */
SScene *fn_8035BFEC(const char *path, const Project *project, const char **name) {
    if (name != 0) {
        *name = 0;
    }
    char *copy = (char *)fn_80360564(strlen(path) + 1, "csdAccess.cpp", 0x29B);
    strcpy(copy, path);
    if (fn_803AC8DC(copy, project->m_name, FindChar(copy, '/') - copy) != 0) {
        return 0;
    }
    fn_8035BF0C(copy);
    SScene *scene = fn_8035BD9C(copy, project->m_root, name);
    fn_80360528(copy);
    return scene;
}

/* The entry called name of owner's table. */
UnkSNameIndex2_80366468 *fn_8035C0AC(const char *name, const UnkSNameTable2Owner_8035C0AC *owner) {
    UnkSNameIndex2_80366468 key;
    key.m_name = name;
    key.m_index = -1;
    key.m_value = -1;
    UnkSNameIndex2_80366468 *found = (UnkSNameIndex2_80366468 *)fn_803A7B40(&key, owner->m_entries, owner->m_count,
                                                    sizeof(UnkSNameIndex2_80366468), fn_8035C3EC);
    if (found != 0) {
        return found;
    }
    return 0;
}

/* The scene called name anywhere below node; its name goes to name. */
SScene *SearchScene(const char *name, const UnkSSceneNode_8035BA84 *node, const char **outName) {
    UnkSNameIndex_8035BA28 key;
    key.m_name = name;
    key.m_index = -1;
    UnkSNameIndex_8035BA28 *found = (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, node->m_sceneIndex, node->m_sceneCount,
                                                  sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        if (outName != 0) {
            *outName = found->m_name;
        }
        return node->m_scenes[found->m_index];
    }
    for (s32 i = 0; i < node->m_childCount; i++) {
        SScene *result = SearchScene(name, &node->m_children[i], outName);
        if (result != 0) {
            return result;
        }
    }
    return 0;
}

/* The scene called name anywhere in the project; its name goes to name. */
SScene *SearchScene(const char *name, const Project *project, const char **outName) {
    if (outName != 0) {
        *outName = 0;
    }
    return SearchScene(name, project->m_root, outName);
}

/* The default cast attributes, whether they are set, and the mask of all attributes. */
// lbl_805858B0: defaults set
static s32 lbl_805858B0;
static UnkCValue_8035C414 lbl_805858B4[15];
// lbl_805858F0: cached index
static s32 lbl_805858F0;
// lbl_805858F4: cached attribute
static s32 lbl_805858F4;
// lbl_805858F8: cached mask
static u32 lbl_805858F8;
// lbl_805858FC: all attributes
static u32 lbl_805858FC;

inline void fn_8040E3A0() {
    if (lbl_805858B0 == 0) {
        lbl_805858B4[0].m_int = 0;
        lbl_805858B4[1].m_float = 0.0f;
        lbl_805858B4[2].m_float = 0.0f;
        lbl_805858B4[3].m_float = 0.0f;
        lbl_805858B4[4].m_float = 1.0f;
        lbl_805858B4[5].m_float = 1.0f;
        lbl_805858B4[6].m_float = 0.0f;
        lbl_805858B4[7].m_int = -1;
        lbl_805858B4[8].m_int = -1;
        lbl_805858B4[9].m_int = -1;
        lbl_805858B4[10].m_int = -1;
        lbl_805858B4[11].m_int = -1;
        lbl_805858B4[12].m_int = 0;
        lbl_805858B4[13].m_int = 0;
        lbl_805858B4[14].m_int = 0;
        lbl_805858B0 = 1;
        for (s32 i = 0; i < 15; i++) {
            lbl_805858FC |= 1 << i;
        }
    }
}

/* Clears a cast's state (0x144 bytes) and sets its defaults. */
// fn_8035C294: init cast
void fn_8035C294(void *cast) {
    fn_8040E3A0();
    memset(cast, 0, 0x144);
    fn_8036017C(cast);
    u8 *p = (u8 *)cast;
    *(s32 *)(p + 0x24) = -1;
    *(s32 *)(p + 0x44) = -1;
    *(f32 *)(p + 0x38) = 1.0f;
    *(f32 *)(p + 0x3C) = 1.0f;
    *(f32 *)(p + 0x40) = -100000.0f;
    *(s32 *)(p + 0x48) = *(s32 *)(p + 0x4C) = *(s32 *)(p + 0x50) = *(s32 *)(p + 0x54) = -1;
    *(f32 *)(p + 0x6C) = -1.0f;
    *(f32 *)(p + 0x70) = -1000000.0f;
}

// fn_8035C3C4: compare name
int fn_8035C3C4(const void *a, const void *b) {
    return strcmp(((const UnkSNameIndex_8035BA28 *)a)->m_name, ((const UnkSNameIndex_8035BA28 *)b)->m_name);
}

// fn_8035C3EC: compare name 2
int fn_8035C3EC(const void *a, const void *b) {
    return strcmp(((const UnkSNameIndex2_80366468 *)a)->m_name, ((const UnkSNameIndex2_80366468 *)b)->m_name);
}

/* The position of attribute attr in a packed list that holds the attributes of mask, or -1 (the
 * last position found is cached). */
inline s32 FindAttribute(s32 attr, u32 mask) {
    if (mask == 0) {
        return -1;
    }
    s32 index = 0;
    s32 i = 0;
    if (lbl_805858F8 == mask && lbl_805858F4 <= attr) {
        index = lbl_805858F0;
        i = lbl_805858F4;
    }
    for (; i < 15; i++) {
        if (i == attr) {
            lbl_805858F0 = index;
            lbl_805858F4 = attr;
            lbl_805858F8 = mask;
            if (mask & (1 << i)) {
                return index;
            }
            return -1;
        }
        if (mask & (1 << i)) {
            index++;
        }
    }
    lbl_805858F8 = 0;
    return -1;
}

/* Attribute attr of a cast whose packed values present hold the attributes of mask, or its
 * default. */
// fn_8035C414: get attribute
void fn_8035C414(UnkCValue_8035C414 *out, s32 attr, u32 mask, const UnkCValue_8035C414 *present) {
    s32 index = FindAttribute(attr, mask);
    if (index < 0) {
        fn_8040E3A0();
        *out = lbl_805858B4[attr];
    } else {
        *out = present[index];
    }
}

// fn_8035C574: get all attributes
u32 fn_8035C574() {
    return lbl_805858FC;
}

} // namespace CSD
} // namespace Chao
