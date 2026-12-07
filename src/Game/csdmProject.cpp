/* csdmProject.cpp (file name from the allocator's records): Chao::CSD::UnkCProject_8003E808, a loaded project of
 * the Chao CSD library and the scenes made from it (see Game/CsdProject.h). Game code calls most of it
 * through the extern "C" fn_ names. CSceneList's code (Add, fn_8036F470 and the name map's tree from
 * 0x8036F410) is a translation unit of its own since wave 41, Game/csdmSceneList.cpp: retail's
 * .rodata repeats "tree::insert length error\n" and "Memory allocation failure" there, 8-byte aligned.
 *
 * Code generation follows Game/csdmScene.cpp: deferred inlining, so the functions are defined in the
 * reverse of their address order and the trees' template members follow at the end of the unit
 * (<map_impl>). The MSL options: MSL_MULTIMAP gives <map> the multimaps the project keeps its scenes
 * in (by name and by frame count); MSL_MAKE_PAIR_BY_VALUE makes make_pair copy its arguments, as the
 * multimaps' equal_range has it; the others are as in Game/csdmScene.cpp.
 *
 * Linking (wave 42) took three changes besides the code, which matched since wave 39:
 * - MSL_PAIR_CONST_FIRST: Game/csdmSceneList.cpp calls this unit's copy of the conversion from
 *   pair<const char *, RCPtr<CScene> > to the multimap's value, which GC/2.7 keeps local when it is
 *   pair's member template (the flip then failed to link). As a constructor of the value type's own
 *   it is a weak global, as in retail; its symbols (and the float map's) are named that way now.
 * - Stand-ins for functions the linker dropped (bodies invented; nothing calls them), each defined
 *   where retail emits what it calls first: UnusedStep_csdmProject (the scene multimap's
 *   const_iterator increment, behind the destructor's), UnusedArrow_csdmProject (the iterator's
 *   operator->), UnusedAssign_csdmProject (the scene list's const_iterator assignment, which
 *   Game/csdmSceneList.cpp calls), UnusedSize_csdmProject (the scene tree's size() and size_ref())
 *   and UnusedOrder_csdmProject (the maps' pair constructors and destructors, the frame-count
 *   multimap's begin()/end() and the iterator assignment, ahead of Reorder).
 * - MSL_TREE_END_NODE_PER_TREE: the end node constructor of the scene list's map comes behind that
 *   tree's members, not behind the members of CScene's node map that this unit instantiates (and
 *   the linker drops, the game keeps them elsewhere) ahead of them. Its symbol is renamed. */
#define CSD_OBJECT_LAYER
#define CSD_PROJECT
#define CSD_RCPTR_DEALLOC_CTOR
#define CSD_RCOBJECT_DTOR_DECL_ONLY
#define MSL_PAIR_CONST_FIRST
#define MSL_TREE_CONST_ITERATOR_MIXED
#define MSL_TREE_ITERATOR_ASSIGN_CALL
#define MSL_TREE_END_NODE_NAME __tree_end_node_csdmProject
#define MSL_TREE_END_NODE_PER_TREE
#define MSL_MULTIMAP
#define MSL_MAKE_PAIR_BY_VALUE
#include <iterator>
#include <functional>

#include "Game/CsdProject.h"

#pragma pool_data off
#pragma auto_inline off

extern "C" {
/* MSL strrchr and strncpy (the symbols are still placeholders). */
char *fn_803AC864(const char *s, int c);
char *fn_803ACABC(char *dst, const char *src, u32 size);
/* The texture list of a type (Game/csdTexList.cpp). */
Chao::CSD::RCPtr<Chao::CSD::CTexList> fn_80362094(u32 type);
}

namespace Chao {
namespace CSD {

/* "[%c%c%c%c] wo shori suru tekusucha shisutemu ga mitsukarimasen." (no texture list handles the
 * project's texture list type; Shift-JIS). */
#define s_noTexList                                                                                   \
    "[%c%c%c%c]\x82\xF0\x8F\x88\x97\x9D\x82\xB7\x82\xE9\x83" "e\x83N\x83X\x83`\x83\x83\x83V\x83X\x83" \
    "e\x83\x80\x82\xAA\x8C\xA9\x82\xC2\x82\xA9\x82\xE8\x82\xDC\x82\xB9\x82\xF1\x81" "B\n"

/* Stands for a function the linker dropped (body invented): retail emits the scene multimap's
 * const_iterator increment here, behind the destructor's iterator increment. */
extern "C" void UnusedStep_csdmProject(UnkCProject_8003E808::SceneMap::const_iterator *it) {
    ++*it;
}

UnkCProject_8003E808::~UnkCProject_8003E808() {
    SceneMap::iterator it;
    for (it = m_scenes.begin(); it != m_scenes.end();) {
        (it++)->second->SetProject(0);
    }
    if (m_fontList != 0) {
        delete m_fontList;
        m_fontList = 0;
    }
}

void UnkCProject_8003E808::CopyFrom(const CResourceBase<Project> &base) {
    const UnkCProject_8003E808 &other = static_cast<const UnkCProject_8003E808 &>(base);
    CResourceBase<Project>::CopyFrom(other);
    m_texList = other.m_texList;
    if (m_fontList != 0) {
        delete m_fontList;
        m_fontList = 0;
    }
    if (other.m_fontList != 0) {
        m_fontList = new ("csdmProject.cpp", 0x53) UnkCFontList_80364538(other.m_fontList);
    }
}

extern "C" void fn_8036E39C(UnkCProject_8003E808 *project) {
    project->m_fontList = 0;
}

/* Loads the project file path, with its textures from path's directory; returns the texture
 * list's result. */
extern "C" int fn_8036E114(UnkCProject_8003E808 *project, const char *path) {
    int result = 1;
    if (project->m_resource != 0) {
        return 0;
    }
    u32 size = fn_803619C8(path);
    if (size == 0) {
        return 0;
    }
    void *file = fn_80360564(size, "csdmProject.cpp", 0x86);
    fn_80361998(file, path);
    void *data;
    void *textures;
    u32 dataSize;
    u32 texturesSize;
    fn_8035F3DC(&data, &dataSize, &textures, &texturesSize, file, size);
    UnkSProjectRoot_8035F694 *root;
    fn_8035F694(&root, data);
    if (textures != 0) {
        char directory[0x100];
        fn_80361738(directory, 0x100);
        /* The directory part of path: up to its last '/', or failing that its last '\\'. */
        const char *slash = fn_803AC864(path, '/');
        const char *separator = slash;
        if (slash == 0) {
            separator = fn_803AC864(path, '\\');
        }
        if (separator != 0) {
            char *dir = (char *)fn_80360564(strlen(path) + 1, "csdmProject.cpp", 0xa1);
            u32 length = separator - path;
            fn_803ACABC(dir, path, length);
            dir[length] = 0;
            fn_80361768(dir);
            fn_80360528(dir);
        }
        RCPtr<CTexList> texList = fn_80362094(((Project *)root)->m_texListType);
        if (texList.Get() != 0) {
            result = texList->Load(textures, texturesSize);
            if (result > 0) {
                fn_8036C64C(project, texList);
            }
        } else {
            const char *type = (const char *)&((Project *)root)->m_texListType;
            if (fn_80361F14()->fn_80363BE8()) {
                fn_80361DC4(s_noTexList, type[0], type[1], type[2], type[3]);
            } else {
                fn_80361DC4(s_noTexList, type[3], type[2], type[1], type[0]);
            }
        }
        fn_80360528(textures);
        fn_80361768(directory);
    }
    project->Init(root, (unsigned char *)data, UnkRCFreeTag_80369BB0());
    fn_80360528(file);
    return result;
}

/* Takes a project file of size bytes at file (its textures read from directory). */
extern "C" int fn_8036DB70(UnkCProject_8003E808 *project, const void *file, u32 size, const char *directory) {
    int result = 1;
    void *data;
    void *textures;
    u32 dataSize;
    u32 texturesSize;
    fn_8035F3DC(&data, &dataSize, &textures, &texturesSize, (void *)file, size);
    UnkSProjectRoot_8035F694 *root;
    fn_8035F694(&root, data);
    project->Init(root, (unsigned char *)data, UnkRCFreeTag_80369BB0());
    if (textures != 0) {
        char current[0x100];
        fn_80361738(current, 0x100);
        if (directory != 0) {
            fn_80361768(directory);
        }
        RCPtr<CTexList> texList = fn_80362094(((Project *)root)->m_texListType);
        if (texList.Get() != 0) {
            result = texList->Load(textures, texturesSize);
            if (result != 0) {
                fn_8036C64C(project, texList);
            }
        } else {
            /* (Here the type's value itself is taken as the address of its characters.) */
            const char *type = (const char *)((Project *)root)->m_texListType;
            if (fn_80361F14()->fn_80363BE8()) {
                fn_80361DC4(s_noTexList, type[0], type[1], type[2], type[3]);
            } else {
                fn_80361DC4(s_noTexList, type[3], type[2], type[1], type[0]);
            }
        }
        fn_80360528(textures);
        fn_80361768(current);
    }
    return result;
}

/* Advances every scene by one frame of the default length. */
extern "C" void fn_8036DAD4(UnkCProject_8003E808 *project) {
    if (project->m_resource != 0) {
        project->fn_8036C3AC();
        project->fn_8036CB58();
        UnkCProject_8003E808::OrderMap::iterator it;
        for (it = project->m_order.begin(); it != project->m_order.end(); ++it) {
            fn_80366F9C((*it).second.Get());
        }
    }
}

/* Advances every scene by dt. */
extern "C" void fn_8036DA1C(UnkCProject_8003E808 *project, float dt) {
    if (project->m_resource != 0) {
        project->fn_8036C3AC();
        project->fn_8036CB58();
        UnkCProject_8003E808::OrderMap::iterator it;
        for (it = project->m_order.begin(); it != project->m_order.end(); ++it) {
            (*it).second->Update(dt);
        }
    }
}

/* Draws every scene in order. */
extern "C" void fn_8036D94C(UnkCProject_8003E808 *project) {
    if (project->m_resource != 0 && project->m_texList.Get() != 0) {
        fn_8035F25C()->fn_8035EEF8();
        UnkCProject_8003E808::OrderMap::iterator it;
        for (it = project->m_order.begin(); it != project->m_order.end(); ++it) {
            (*it).second->Render(project->m_texList);
        }
        fn_8035F25C()->fn_8035EEC0();
    }
}

/* The scene at path, playing its motion number motion. */
extern "C" RCPtr<CScene> fn_8036D890(UnkCProject_8003E808 *project, const char *path, s32 motion, UnkCSceneFactory_8036BCAC *factory) {
    if (project->m_resource == 0) {
        return RCPtr<CScene>(0);
    }
    RCPtr<CScene> scene = project->fn_8036C0C4(path, factory);
    if (scene.Get() != 0) {
        fn_80367274(scene.Get(), motion);
    }
    return scene;
}

/* The scene at path, playing its motion named motion. */
extern "C" RCPtr<CScene> fn_8036D7D4(UnkCProject_8003E808 *project, const char *path, const char *motion,
                                     UnkCSceneFactory_8036BCAC *factory) {
    if (project->m_resource == 0) {
        return RCPtr<CScene>(0);
    }
    RCPtr<CScene> scene = project->fn_8036C0C4(path, factory);
    if (scene.Get() != 0) {
        fn_80367238(scene.Get(), motion);
    }
    return scene;
}

/* Has the project remove scene at its next update. */
extern "C" void fn_8036D6E0(UnkCProject_8003E808 *project, CScene *scene) {
    project->fn_8036D700(scene);
}

/* Stands for a function the linker dropped (body invented): retail emits the scene iterator's
 * operator-> here, between fn_8036D660 and fn_8036D6E0. */
extern "C" const char *UnusedArrow_csdmProject(const UnkCProject_8003E808::SceneMap::iterator &it) {
    return it->first;
}

/* The first scene named name. */
extern "C" RCPtr<CScene> fn_8036D660(UnkCProject_8003E808 *project, const char *name) {
    std::pair<UnkCProject_8003E808::SceneMap::iterator, UnkCProject_8003E808::SceneMap::iterator> range = project->m_scenes.equal_range(name);
    if (range.first != range.second) {
        return (*range.first).second;
    }
    return RCPtr<CScene>(0);
}

/* A list of every scene of the project. */
extern "C" UnkCsdHandle_80042DF0 fn_8036D598(UnkCProject_8003E808 *project, UnkCSceneFactory_8036BCAC *factory) {
    if (project->m_resource == 0) {
        return UnkCsdHandle_80042DF0(0);
    }
    UnkCsdHandle_80042DF0 list(new ("csdmProject.cpp", 0x296) CSceneList(), UnkRCDeleteTag_8003F4BC());
    project->fn_8036D238(project->m_resource->m_root, list, factory);
    return list;
}

/* A list of the scenes under the node at path. */
extern "C" UnkCsdHandle_80042DF0 fn_8036D2FC(UnkCProject_8003E808 *project, const char *path, UnkCSceneFactory_8036BCAC *factory) {
    if (project->m_resource == 0) {
        return UnkCsdHandle_80042DF0(0);
    }
    const UnkSSceneNode_8035BA84 *node;
    if (strchr(path, '/') != 0) {
        node = fn_8035BCD0(path, project->m_resource);
    } else {
        node = SearchNode(path, project->m_resource);
    }
    if (node == 0) {
        return UnkCsdHandle_80042DF0(0);
    }
    UnkCsdHandle_80042DF0 list(new ("csdmProject.cpp", 0x2ce) CSceneList(), UnkRCDeleteTag_8003F4BC());
    /* (AddListScenes reads the node through a plain pointer: it reloads its fields every pass.) */
    project->fn_8036D238((UnkSSceneNode_8035BA84 *)node, list, factory);
    return list;
}

/* Stands for a function the linker dropped (name and body invented; nothing calls it): retail
 * emits the scene list's const_iterator assignment here, between AddListScenes and fn_8036D2FC,
 * and Game/csdmSceneList.cpp's fn_8036F470 calls this copy. */
extern "C" void UnusedAssign_csdmProject(CSceneList::SceneMap::const_iterator *to,
                                          const CSceneList::SceneMap::iterator &from) {
    *to = from;
}

/* Adds the scenes of node and of the nodes under it to list. */
// fn_8036D238: add list scenes
void UnkCProject_8003E808::fn_8036D238(UnkSSceneNode_8035BA84 *node, const UnkCsdHandle_80042DF0 &list, UnkCSceneFactory_8036BCAC *factory) {
    for (s32 i = 0; i < node->m_sceneCount; i++) {
        fn_8036D1B0(node->m_scenes[node->m_sceneIndex[i].m_index], node->m_sceneIndex[i].m_name, list, factory);
    }
    for (s32 i = 0; i < node->m_childCount; i++) {
        fn_8036D238(&node->m_children[i], list, factory);
    }
}

// fn_8036D1B0: add list scene
void UnkCProject_8003E808::fn_8036D1B0(UnkSSceneInfo_8035CDCC *info, const char *name, const UnkCsdHandle_80042DF0 &list,
                            UnkCSceneFactory_8036BCAC *factory) {
    RCPtr<CScene> scene = fn_8036BCAC(info, name, list, factory);
    fn_80367274(scene.Get(), 0);
}

// fn_8036D0BC: add scene
void UnkCProject_8003E808::fn_8036D0BC(const RCPtr<CScene> &scene) {
    m_scenes.insert(std::pair<const char *, RCPtr<CScene> >((const char *)scene->fn_803674F8(), scene));
    m_order.insert(std::pair<float, RCPtr<CScene> >(scene->fn_80365424(), scene));
}

// fn_8036D054: remove scene
void UnkCProject_8003E808::fn_8036D054(const RCPtr<CScene> &scene) {
    /* (Tested without "!= 0": the pointer's operator-> stays out of line then, as in retail.) */
    if (scene->GetProject()) {
        fn_8036CE94(scene);
        scene->SetProject(0);
        fn_8036CDB0(scene);
    }
}

// fn_8036CE94: remove name
void UnkCProject_8003E808::fn_8036CE94(const RCPtr<CScene> &scene) {
    std::pair<SceneMap::iterator, SceneMap::iterator> range = m_scenes.equal_range((const char *)scene->fn_803674F8());
    for (; range.first != range.second; ++range.first) {
        if ((*range.first).second == scene) {
            m_scenes.erase(range.first);
            break;
        }
    }
}

// fn_8036CDB0: remove order
void UnkCProject_8003E808::fn_8036CDB0(const RCPtr<CScene> &scene) {
    std::pair<OrderMap::iterator, OrderMap::iterator> range = m_order.equal_range(scene->fn_80365424());
    for (; range.first != range.second; ++range.first) {
        if ((*range.first).second == scene) {
            m_order.erase(range.first);
            break;
        }
    }
}

RCPtr<CScene> UnkCProject_8003E808::fn_8036CCEC(CScene *scene) {
    std::pair<OrderMap::iterator, OrderMap::iterator> range = m_order.equal_range(scene->fn_80365424());
    for (; range.first != range.second; ++range.first) {
        if (&*(*range.first).second == scene) {
            return (*range.first).second;
        }
    }
    return RCPtr<CScene>(0);
}

UnkCProject_8003E808::iterator UnkCProject_8003E808::fn_8036CCA4() {
    return iterator(m_order.begin());
}

UnkCProject_8003E808::iterator UnkCProject_8003E808::fn_8036CC50() {
    return iterator(m_order.end());
}

/* Stands for a function the linker dropped (body invented): retail emits the scene multimap tree's
 * size() and size_ref() here, between ProcessReorders and End. */
extern "C" u32 UnusedSize_csdmProject(const UnkCProject_8003E808 *project) {
    return project->m_scenes.size();
}

// fn_8036CB58: process reorders
void UnkCProject_8003E808::fn_8036CB58() {
    ReorderList::iterator it;
    for (it = m_reorders.begin(); it != m_reorders.end(); ++it) {
        fn_8036C8E0(it);
    }
    m_reorders.clear();
}

/* Moves the scene of a reorder to its new place in the drawing order. */
// fn_8036C8E0: reorder
void UnkCProject_8003E808::fn_8036C8E0(ReorderList::iterator &reorder) {
    std::pair<OrderMap::iterator, OrderMap::iterator> range = m_order.equal_range(reorder->m_order);
    RCPtr<CScene> found;
    for (; range.first != range.second; ++range.first) {
        if (&*(*range.first).second == reorder->m_scene) {
            found = (*range.first).second;
            m_order.erase(range.first);
            break;
        }
    }
    if (found != RCPtr<CScene>(0)) {
        m_order.insert(std::pair<float, RCPtr<CScene> >(found->fn_80365424(), found));
    }
}

/* Stands for a function the linker dropped (body invented; nothing calls it): retail emits the
 * maps' pair constructors and destructors, the frame-count multimap's begin() and end() and the
 * scene iterator's assignment here, between fn_8036C64C and Reorder. */
extern "C" void UnusedOrder_csdmProject(UnkCProject_8003E808 *project, UnkCProject_8003E808::SceneMap::iterator *to,
                                        const UnkCProject_8003E808::SceneMap::iterator &from,
                                        const std::pair<const char *, RCPtr<CScene> > &name,
                                        const std::pair<float, RCPtr<CScene> > &order) {
    *to = from;
    {
        std::pair<const char *, RCPtr<CScene> > copy(name.first, name.second);
    }
    new UnkCProject_8003E808::SceneMap::value_type(name);
    project->m_order.begin();
    project->m_order.end();
    {
        std::pair<float, RCPtr<CScene> > copy(order.first, order.second);
    }
    new UnkCProject_8003E808::OrderMap::value_type(order);
}

/* Sets and gets the project's texture list. */
extern "C" void fn_8036C64C(UnkCProject_8003E808 *project, const RCPtr<CTexList> &texList) {
    project->m_texList = texList;
}

extern "C" RCPtr<CTexList> fn_8036C628(UnkCProject_8003E808 *project) {
    return project->m_texList;
}

void UnkCProject_8003E808::fn_8036C46C(const UnkCFontList_80364538 *fontList) {
    if (m_fontList != 0) {
        delete m_fontList;
        m_fontList = 0;
    }
    if (fontList != 0) {
        m_fontList = new ("csdmProject.cpp", 0x526) UnkCFontList_80364538(fontList);
    }
    for (SceneMap::iterator it = m_scenes.begin(); it != m_scenes.end(); ++it) {
        (*it).second->fn_80364538(fontList);
    }
}

// fn_8036C3AC: process removals
void UnkCProject_8003E808::fn_8036C3AC() {
    for (SceneList::iterator it = m_removals.begin(); it != m_removals.end(); ++it) {
        /* (Through operator->, which retail inlines here, unlike the list's operator*.) */
        fn_8036D054(*it.operator->());
    }
    m_removals.clear();
}

/* Removes every scene at the next update. */
extern "C" void fn_8036C248(UnkCProject_8003E808 *project) {
    UnkCProject_8003E808::iterator it;
    for (it = project->fn_8036CCA4(); it != project->fn_8036CC50(); ++it) {
        fn_8036D6E0(project, &*it);
    }
}

/* Makes the scene at path (a path, or a name searched for), with factory if there is one. */
RCPtr<CScene> UnkCProject_8003E808::fn_8036C0C4(const char *path, UnkCSceneFactory_8036BCAC *factory) {
    if (m_resource == 0) {
        return RCPtr<CScene>(0);
    }
    const char *name = 0;
    UnkSSceneInfo_8035CDCC *info;
    if (strchr(path, '/') != 0) {
        info = Chao::CSD::fn_8035BFEC(path, m_resource, &name);
    } else {
        info = SearchScene(path, m_resource, &name);
    }
    if (info == 0) {
        return RCPtr<CScene>(0);
    }
    RCPtr<CScene> scene((CScene *)0);
    if (factory != 0) {
        scene = factory->Create();
    } else {
        scene.Attach(new ("csdmProject.cpp", 0x579) CScene(), UnkRCDeleteTag_8003F4BC());
    }
    scene->fn_803648DC(info, m_data, (void *)name, this, m_fontList);
    fn_8036D0BC(scene);
    return scene;
}

/* Makes the scene of info, named name, for list. */
RCPtr<CScene> UnkCProject_8003E808::fn_8036BCAC(UnkSSceneInfo_8035CDCC *info, const char *name, const UnkCsdHandle_80042DF0 &list,
                                    UnkCSceneFactory_8036BCAC *factory) {
    RCPtr<CScene> scene((CScene *)0);
    if (factory != 0) {
        scene = factory->Create();
    } else {
        scene.Attach(new ("csdmProject.cpp", 0x593) CScene(), UnkRCDeleteTag_8003F4BC());
    }
    scene->fn_803648DC(info, m_data, (void *)name, this, m_fontList);
    fn_8036D0BC(scene);
    list.Get()->fn_8036F4F0(scene);
    return scene;
}

} // namespace CSD
} // namespace Chao

#include <map_impl>
