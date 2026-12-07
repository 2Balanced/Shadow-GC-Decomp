/* TextureUVAnimManagerTask (class name from RTTI): the task that plays the texture UV animations of
 * the clumps registered with the manager behind GetUVAnimManager (class name unknown). The manager
 * keeps the clumps by name in a std::map (stand-in in MSL_C++), counting how often each name was
 * added; Game/DeltaMorphAnimManagerTask.cpp is its twin for delta morph animations. File name from
 * the class. Names marked "(name inferred)" are not original. Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first).
 *
 * Links in place (wave 43). Retail calls the pair's destructor out of line from the tree
 * (0x801EB718) and inlines it for the temporary pair in fn_801EB660 (0x801EB6FC calls the string's
 * destructor directly); GC/2.7 inlines an inline function at every call or at none, and decides it
 * once, when it first builds the implicit destructor (a string destructor given an inline body
 * later in the file, #pragma dont_inline, inline_depth or always_inline around fn_801EB660 change
 * nothing, wave 42). The lever of Game/DeltaMorphAnimManagerTask.cpp, the twin unit, works here
 * unchanged: with the clump's empty destructor the pair's destructor stays out of line, as the
 * tree needs, fn_801EB660 builds its temporary as UnkUVAnimClumpValue (the value's layout with a
 * trivially destroyed clump, so its destructor, the string's only, is inlined), and a dead value of
 * the real type keeps the pair's destructor emitted behind fn_801EB660, where retail has it. The
 * stand-in's own destructor is emitted there too, unused, and the linker strips it.
 * The allocation-failure stand-in below is named for this unit: SavedataAnalyzer.cpp defines
 * UnusedAllocationFailure too, and the flipped unit failed to link on the duplicate. */
#define MSL_PAIR_CONVERTING_CONSTRUCTOR
#define MSL_PAIR_COPY_CALL
#define MSL_STRING_COPY
#define MSL_STRING_LESS
#define MSL_MAP_ERASE_KEY
#define MSL_TREE_CONST_ITERATOR_MIXED
#define MSL_TREE_END_NODE_NAME __tree_end_node_TextureUVAnim
#include "Game/Task.h"
#include <dolphin/types.h>
#include "size_assert.h"
#include <map>
#include <string>

extern "C" {
typedef struct RpClump RpClump;

/* Plays a clump's UV animation on by dt (behaviour inferred; the last argument is -1). */
void fn_80039B94(RpClump *clump, float dt, float frame);
}

/* A clump the manager animates and how often its name was added (struct name unknown). */
struct UnkUVAnimClump_801EB5CC {
    /* 0x0 */ RpClump *m_clump;
    /* 0x4 */ s32 m_count;

    /* An empty destructor: written out, the pair's destructor is called out of line from the tree
     * (retail calls it there). */
    ~UnkUVAnimClump_801EB5CC() {}
};

/* The manager of the clumps whose UV animations play (class name unknown; see Game/HintRing.cpp). */
class UnkUVAnimManager_801EB994 {
  public:
    typedef std::map<std::string, UnkUVAnimClump_801EB5CC> ClumpMap;

    UnkUVAnimManager_801EB994();
    ~UnkUVAnimManager_801EB994();

    /* 0x00 */ ClumpMap m_clumps;
};
SIZE_ASSERT(UnkUVAnimManager_801EB994, 0x10);

/* The manager (defined in another unit; see Game/HintRing.cpp). */
UnkUVAnimManager_801EB994 *fn_8010A458();

extern "C" {
/* Adds clump under name, or counts name once more if it is there; true if the clump was added
 * (names inferred). */
bool fn_801EB660(UnkUVAnimManager_801EB994 *manager, const std::string &name, RpClump *clump);
/* Counts name once less and drops it at zero (name inferred). */
void fn_801EB550(UnkUVAnimManager_801EB994 *manager, const std::string &name);
/* Plays every clump's animation (name inferred). */
void fn_801EB764(UnkUVAnimManager_801EB994 *manager, float dt);
}

class TextureUVAnimManagerTask : public Task {
  public:
    /* Out of line: Game/GameSystem.cpp constructs the task (it calls the constructor by its
     * mangled name on the memory it allocates). */
    TextureUVAnimManagerTask(Task *parent);
    virtual ~TextureUVAnimManagerTask();
    virtual void Tick(float dt);

    static const char *lbl_805E8DB8;
};
SIZE_ASSERT(TextureUVAnimManagerTask, 0x28);

const char *TextureUVAnimManagerTask::lbl_805E8DB8 = "TextureUVAnimManagerTask";

/* Not called anywhere: the linker strips it from the game. Retail's .rodata has the allocation
 * failure message before the tree's length error, the order of a unit that uses it before the
 * tree's instances. */
void TextureUVAnimUnusedAllocationFailure() {
    std::__msl_error("Memory allocation failure");
}

UnkUVAnimManager_801EB994::UnkUVAnimManager_801EB994() {
    m_clumps.clear();
}

UnkUVAnimManager_801EB994::~UnkUVAnimManager_801EB994() {
    m_clumps.clear();
}

void fn_801EB764(UnkUVAnimManager_801EB994 *manager, float dt) {
    UnkUVAnimManager_801EB994::ClumpMap::const_iterator it;
    for (it = manager->m_clumps.begin(); it != manager->m_clumps.end(); ++it) {
        fn_80039B94((*it).second.m_clump, dt, -1.0f);
    }
}

/* The map's value with a trivially destroyed clump (a stand-in; see the header comment): its
 * destructor calls only the string's, so GC/2.7 inlines it. */
struct UnkUVAnimClumpValue {
    struct Clump {
        /* 0x0 */ RpClump *m_clump;
        /* 0x4 */ s32 m_count;
    };

    UnkUVAnimClumpValue(const std::string &name, const UnkUVAnimClump_801EB5CC &entry) : first(name) {
        second.m_clump = entry.m_clump;
        second.m_count = entry.m_count;
    }

    /* 0x0 */ std::string first;
    /* 0xC */ Clump second;
};

bool fn_801EB660(UnkUVAnimManager_801EB994 *manager, const std::string &name, RpClump *clump) {
    UnkUVAnimManager_801EB994::ClumpMap::iterator it = manager->m_clumps.find(name);
    if (it != manager->m_clumps.end()) {
        (*it).second.m_count++;
        return false;
    }
    UnkUVAnimClump_801EB5CC entry;
    entry.m_clump = clump;
    entry.m_count = 1;
    if (false) {
        UnkUVAnimManager_801EB994::ClumpMap::value_type value(name, entry);
    }
    manager->m_clumps.insert(
        reinterpret_cast<const UnkUVAnimManager_801EB994::ClumpMap::value_type &>(
            UnkUVAnimClumpValue(name, entry)));
    return true;
}

void fn_801EB550(UnkUVAnimManager_801EB994 *manager, const std::string &name) {
    UnkUVAnimManager_801EB994::ClumpMap::iterator it = manager->m_clumps.find(name);
    if (it != manager->m_clumps.end()) {
        (*it).second.m_count--;
        if ((*it).second.m_count <= 0) {
            manager->m_clumps.erase(name);
        }
    }
}

TextureUVAnimManagerTask::TextureUVAnimManagerTask(Task *parent) : Task(parent) {
    m_name = lbl_805E8DB8;
}

TextureUVAnimManagerTask::~TextureUVAnimManagerTask() {}

void TextureUVAnimManagerTask::Tick(float dt) {
    fn_801EB764(fn_8010A458(), dt);
}

#include <map_impl>
