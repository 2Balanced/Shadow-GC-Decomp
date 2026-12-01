"""Wave 47 (g1): fn_80414120 and fn_804142B0 as real functions whose body is an expanded inline
(two-level inlining under #pragma inline_depth(2)): retail's code shape and function order."""
SCORE = "fn_80413B30 fn_80413E10 fn_80413E38 fn_80414120 fn_804142B0 fn_80414438 fn_8041474C fn_804149E0 fn_80414CBC fn_80414FD0 fn_8041525C fn_80415530 fn_8041564C fn_804156D8 fn_8041575C fn_80415784".split()
N = chr(10)
A1 = 'extern "C" inline void fn_804142B0(HalfKeyTrack *track) {'
A2 = 'extern "C" inline void fn_80414120(HalfKeyTrack *track) {'
E2 = "/* Starts a track on the packed keys data. */"
TOP = "#define MOTIONHALFKEYTRACK_IMPL"
def wrap(name1="MoveForward_", name2="MoveBack_", member=False):
    if member:
        return [(A1, "inline void HalfKeyTrack_" + name1 + "(HalfKeyTrack *track) {"),
                (A2, "inline void HalfKeyTrack_" + name2 + "(HalfKeyTrack *track) {")]
    return [(A1, "static inline void " + name1 + "(HalfKeyTrack *track) {"),
            (A2, "static inline void " + name2 + "(HalfKeyTrack *track) {"),
            (E2, 'extern "C" void fn_804142B0(HalfKeyTrack *track) {' + N + "    " + name1 + "(track);" + N + "}" + N + N +
                 'extern "C" void fn_80414120(HalfKeyTrack *track) {' + N + "    " + name2 + "(track);" + N + "}" + N + N + E2)]
REPL = {
    "top_d2": wrap() + [(TOP, "#pragma inline_depth(2)" + N + TOP)],
    "top_d2_nonstatic": [(A1, "inline void MoveForward_(HalfKeyTrack *track) {"), (A2, "inline void MoveBack_(HalfKeyTrack *track) {"),
        (E2, 'extern "C" void fn_804142B0(HalfKeyTrack *track) {' + N + "    MoveForward_(track);" + N + "}" + N + N +
             'extern "C" void fn_80414120(HalfKeyTrack *track) {' + N + "    MoveBack_(track);" + N + "}" + N + N + E2),
        (TOP, "#pragma inline_depth(2)" + N + TOP)],
}
import itertools
D2 = ["    u16 *words = track->m_cursor;", "    s16 index = track->m_index;", "    u16 *next;", "    u16 header;"]
D1 = ["    u16 *words = track->m_cursor;", "    s16 index = track->m_index;", "    s16 count = track->m_count;", "    u16 *next;", "    u16 header;"]
OLD2 = A2 + N + N.join(D2) + N
OLD1 = A1 + N + N.join(D1) + N
BASE = wrap() + [(TOP, "#pragma inline_depth(2)" + N + TOP)]
def base_with(old, new):
    r = []
    for a, b in BASE:
        r.append((a, b))
    return [(old, new)] + r
for p in itertools.permutations(range(4)):
    REPL["b%s" % "".join(map(str, p))] = base_with(OLD2, A2 + N + N.join(D2[i] for i in p) + N)
for p in itertools.permutations(range(5)):
    REPL["f%s" % "".join(map(str, p))] = base_with(OLD1, A1 + N + N.join(D1[i] for i in p) + N)
SCORE = ["fn_80414120", "fn_804142B0"]
