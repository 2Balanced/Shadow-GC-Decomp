"""Wave 43 (k2): where CObserver<CNode>::RemoveSubject is generated (retail: between the list's
template members and the tree's, 0x8036B9FC). Compared by function order (the retail-named
functions of each variant's object against retail's split), the winner by a flip.

  base, obs_late, obs_late_sz   after the tree's members (13 functions out of place)
  rm_end and every *_rm         CPtrList<CNode>::remove generated early by an unused caller:
                                RemoveSubject ahead of every template member (15 out of place)
  map_late                      <map> read after the observer templates: retail's order, 0 out
                                of place; kept as CSD_MAP_AFTER_OBSERVER in Game/CsdScene.h"""
END = "CNode *CNode::GetSubject() {\n    return this;\n}\n"
RM_ANCHOR = END + """
/* (Not original; never called.) */
void UnusedRemoveAnchor(CPtrList<CNode> *list, CNode *node) {
    list->remove(node);
}
"""
MAP_TOP = "#include <list>\n#include <map>\n"
MAP_LATE_A = (MAP_TOP, "#include <list>\n")
MAP_LATE_B = ("\nclass CScene;\nclass CNode;\nclass CProject;\n",
              "\n} // namespace CSD\n} // namespace Chao\n#include <map>\nnamespace Chao {\nnamespace CSD {\n"
              "class CScene;\nclass CNode;\nclass CProject;\n")
OBS = """/* What observes a node: told when it updates. */
class CNodeObserver : public CObserver<CNode> {
  public:
    virtual ~CNodeObserver();
    virtual void OnUpdate(CNode *node) = 0;
};
"""
NODE_END = "    /* 0x50 */ SNodePool *m_pool;\n};\n"
OBS_LATE = [(OBS, "class CNodeObserver;\n"), (NODE_END, NODE_END + "\n" + OBS)]
SZ = [("    /* 0x40 */ LinkMap m_links;", "    typedef char ObserverSize[sizeof(CObserver<CNode>)];\n    /* 0x40 */ LinkMap m_links;")]
H = "Game/CsdScene.h"
REPL = {
    "base": [],
    "rm_end": [(END, RM_ANCHOR)],
    "map_late_rm": [(END, RM_ANCHOR)],
    "obs_late_rm": [(END, RM_ANCHOR)],
    "obs_late_sz_rm": [(END, RM_ANCHOR)],
}
HDR = {
    "map_late": {H: [MAP_LATE_A, MAP_LATE_B]},
    "map_late_rm": {H: [MAP_LATE_A, MAP_LATE_B]},
    "obs_late": {H: OBS_LATE},
    "obs_late_rm": {H: OBS_LATE},
    "obs_late_sz": {H: OBS_LATE + SZ},
    "obs_late_sz_rm": {H: OBS_LATE + SZ},
}
