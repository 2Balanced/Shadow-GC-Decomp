/* csdmSceneList.cpp (file name inferred from the class and its neighbours): Chao::CSD::CSceneList,
 * the list of scenes a project hands out (see Game/CsdProject.h), split from Game/csdmProject.cpp in
 * wave 41. Retail's sections prove a translation unit of its own: .rodata holds a second copy of
 * "tree::insert length error\n" and "Memory allocation failure", 8-byte aligned at 0x805132D8 after
 * csdmProject's copies and their padding, and the map's insert_unique flags (.data 0x8055FF80) and
 * code (0x8036F410..0x8036F96C) are reached only from here. The map's end() (0x8036F410) and the
 * tree's (0x8036F43C) come first: retail emitted them behind a function the linker dropped, which
 * UnusedEnd below stands for. Definitions are in reverse address order (deferred inlining), the
 * tree's template members follow at the end of the unit (<map_impl>).
 *
 * NonMatching: every function matches (17 of 17, in retail's order since wave 42: fn_8036F470's key
 * comes through an inline function, see there), but the unit does not link. Add calls the pair's
 * converting constructor in csdmProject's code (0x8036C804), as retail does, so that symbol is
 * global in symbols.txt; GC/2.7 gives every instance of a member template internal linkage, so this
 * unit keeps a local copy of its own (0x40 bytes, the whole difference of a flip: text1 grows by
 * 0x40). Declaring that instance as an explicit specialization without a body still makes a local
 * undefined reference that the linker cannot resolve, and defining it gives a local copy again
 * (wave 42, probes/Game_csdmSceneList_W42.py). */
#define CSD_OBJECT_LAYER
#define CSD_PROJECT
#define CSD_RCPTR_DEALLOC_CTOR
#define CSD_RCOBJECT_DTOR_DECL_ONLY
#define MSL_PAIR_CONVERTING_CONSTRUCTOR
#define MSL_TREE_CONST_ITERATOR_MIXED
#define MSL_TREE_ITERATOR_ASSIGN_CALL
#define MSL_TREE_END_NODE_NAME __tree_end_node_csdmSceneList
#define MSL_MULTIMAP
#define MSL_MAKE_PAIR_BY_VALUE
#include <iterator>
#include <functional>

#include "Game/CsdProject.h"

#pragma pool_data off
#pragma auto_inline off

namespace Chao {
namespace CSD {

void CSceneList::Add(const RCPtr<CScene> &scene) {
    m_scenes.insert(std::pair<const char *, RCPtr<CScene> >((const char *)scene->GetOwner(), scene));
}

/* The key a scene is filed under (name and form inferred): read through an inline function, the
 * key is a temporary of the find() call, which gives it retail's stack slot between the find()
 * result and the end() temporary. */
inline const char *SceneKey(const char *name) {
    return name;
}

/* The scene of list named name (game code's fn_8036F470). */
extern "C" RCPtr<CScene> fn_8036F470(CSceneList *list, const char *name) {
    CSceneList::SceneMap::const_iterator it;
    it = list->m_scenes.find(SceneKey(name));
    if (it != list->m_scenes.end()) {
        return (*it).second;
    }
    return RCPtr<CScene>(0);
}

/* Stands for the function retail emitted first and the linker dropped: it makes the map's and the
 * tree's end() come out ahead of fn_8036F470 (name and body invented; nothing calls it). */
extern "C" void UnusedEnd_csdmSceneList(CSceneList *list) {
    list->m_scenes.end();
}

} // namespace CSD
} // namespace Chao

#include <map_impl>
