"""Wave 47 (g1): the two-level form with the cursor and index passed to the inline."""
N = chr(10)
exec(open("probes/Game_MotionHalfKeyTrack_W47g1.py").read().split("REPL = {")[0])
SCORE = ["fn_80414120", "fn_804142B0"]
D2 = ["    u16 *words = track->m_cursor;", "    s16 index = track->m_index;", "    u16 *next;", "    u16 header;"]
D1 = ["    u16 *words = track->m_cursor;", "    s16 index = track->m_index;", "    s16 count = track->m_count;", "    u16 *next;", "    u16 header;"]
OLD2 = A2 + N + N.join(D2) + N
OLD1 = A1 + N + N.join(D1) + N
P2 = "static inline void MoveBack_(HalfKeyTrack *track, u16 *words, s16 index) {" + N + "    u16 *next;" + N + "    u16 header;" + N
P1 = "static inline void MoveForward_(HalfKeyTrack *track, u16 *words, s16 index, s16 count) {" + N + "    u16 *next;" + N + "    u16 header;" + N
W = lambda c1, c2: (E2, 'extern "C" void fn_804142B0(HalfKeyTrack *track) {' + N + c1 + "}" + N + N +
                 'extern "C" void fn_80414120(HalfKeyTrack *track) {' + N + c2 + "}" + N + N + E2)
T = (TOP, "#pragma inline_depth(2)" + N + TOP)
REPL = {
  "args": [(OLD2, P2), (OLD1, P1), T, W("    MoveForward_(track, track->m_cursor, track->m_index, track->m_count);" + N,
                                         "    MoveBack_(track, track->m_cursor, track->m_index);" + N)],
  "locs": [(OLD2, P2), (OLD1, P1), T, W("    u16 *words = track->m_cursor;" + N + "    s16 index = track->m_index;" + N + "    s16 count = track->m_count;" + N + "    MoveForward_(track, words, index, count);" + N,
                                         "    u16 *words = track->m_cursor;" + N + "    s16 index = track->m_index;" + N + "    MoveBack_(track, words, index);" + N)],
}
