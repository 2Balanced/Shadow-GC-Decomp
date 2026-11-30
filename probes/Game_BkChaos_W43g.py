"""Wave 43, round 7: BkChaos's .data (kept whole). Retail's weak vtables end with std::exception,
bad_weak_ptr, EnemyTemplate's and then sp_counted_base's (zeroed); GC/2.7 puts sp_counted_base's
ahead of EnemyTemplate's, and BOOST_SP_EXTERN_BASE_DESTRUCTOR drops it altogether. A never-called
function that uses sp_counted_base's vtable (its destructor called explicitly), at the end of the
file (generated first) or at the top (generated last)."""
SCORE = ["StretchCallback__7BkChaosFP19_stMtnCallbackParam"]
SRC = open("src/Game/BkChaos.cpp", encoding="utf-8").read()
MACRO = """/* The control blocks' base destructor is the game's shared copy (0x80009500, see
 * boost/detail/sp_counted_base_impl.hpp): retail's .data has no sp_counted_base vtable of its own. */
#define BOOST_SP_EXTERN_BASE_DESTRUCTOR
"""
END = """static float UnkConstantUser(float x) {
    x *= 0.0f;
    x *= 0.5f;
    return x;
}
"""
DUMMY = """
/* Not original: never called (the linker drops it). */
void BkChaosCountedBaseOrder_(boost::detail::sp_counted_base *base) {
    base->boost::detail::sp_counted_base::~sp_counted_base();
}
"""
TOP = "#include <boost/bind.hpp>\n"
REPL = {
    "end": [(MACRO, ""), (END, END + DUMMY)],
    "top": [(MACRO, ""), (TOP, TOP + DUMMY)],
}
