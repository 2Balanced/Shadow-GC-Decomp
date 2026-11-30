"""Wave 43: CameraManager - the crossed control blocks. Retail emits CameraManagerUnit's
dispose/get_deleter first and has CameraShake's checked_deleter guard byte first in .sbss, so
CameraShake's control block (and its deleter) was made first; wave 42 (W42b) only tried making
CameraManagerUnit's early. Here CameraShake's is made early instead."""
A = "typedef boost::shared_ptr<CameraManagerUnit> UnitPtr;\n"
CS = "boost::detail::sp_counted_base_impl<CameraShake *, boost::checked_deleter<CameraShake> >"
CMU = "boost::detail::sp_counted_base_impl<CameraManagerUnit *, boost::checked_deleter<CameraManagerUnit> >"
SCORE = []
REPL = {
    "base": [],
    "sizeof_cs_del": [(A, A + "enum { kShakeDeleterSize43 = sizeof(boost::checked_deleter<CameraShake>) };\n")],
    "sizeof_cs_impl": [(A, A + "enum { kShakeImplSize43 = sizeof(" + CS + ") };\n")],
    "sizeof_cs_then_cmu": [(A, A + "enum { kShakeImplSize43 = sizeof(" + CS + ") };\n"
                            "enum { kUnitImplSize43 = sizeof(" + CMU + ") };\n")],
    "inl_sp_cs": [(A, A + "inline boost::shared_ptr<CameraShake> ShakeMake43(CameraShake *p) {\n"
                   "    return boost::shared_ptr<CameraShake>(p);\n}\n")],
    "inl_touch_cs": [(A, A + "inline void ShakeDeleterTouch43(CameraShake *p) {\n"
                      "    boost::checked_deleter<CameraShake>()(p);\n}\n")],
}
MS = "inline boost::shared_ptr<CameraShake> MakeShake(float duration, float amplitude, float frequency) {"
REPL.update({
    "makeshake_noinline": [(MS, MS.replace("inline ", ""))],
    "makeshake_noinline_sizeof": [(MS, MS.replace("inline ", "")),
                                  (A, A + "enum { kShakeImplSize43 = sizeof(" + CS + ") };\n")],
})
SCORE = [
    "__dt__Q35boost6detail137sp_counted_base_impl<PQ412SonicteamUSA6System6Camera11CameraShake,Q25boost60checked_deleter<Q412SonicteamUSA6System6Camera11CameraShake>>Fv",
    "__dt__Q35boost6detail149sp_counted_base_impl<PQ412SonicteamUSA6System6Camera17CameraManagerUnit,Q25boost66checked_deleter<Q412SonicteamUSA6System6Camera17CameraManagerUnit>>Fv",
]
U = "using SonicteamUSA::System::Camera::CameraFactory;\n"
BD = ("namespace boost {\nnamespace detail {\ninline sp_counted_base::~sp_counted_base() {}\n"
      "} // namespace detail\n} // namespace boost\n\n")
REPL.update({
    "ms_noinl_basedtor": [(MS, MS.replace("inline ", "")), (U, BD + U)],
})
INC = '#include "Game/CameraShake.h"\n'
REPL.update({
    "ms_noinl_basedtor_early": [(MS, MS.replace("inline ", "")),
                                (INC, '#include "boost/shared_ptr.hpp"\n' + BD + INC)],
    "basedtor_early": [(INC, '#include "boost/shared_ptr.hpp"\n' + BD + INC)],
})
OLD = "private:\n\n    sp_counted_base(sp_counted_base const &);\n    sp_counted_base & operator= (sp_counted_base const &);\n\n    long use_count_;        // #shared\n    long weak_count_;       // #weak + (#shared != 0)\n};\n"
NEW = OLD + "\n#ifdef BOOST_SP_INLINE_BASE_DESTRUCTOR\ninline sp_counted_base::~sp_counted_base() {}\n#endif\n"
DEF = "#define BOOST_SP_EXTERN_BASE_DESTRUCTOR\n"
HDR = {"hdr_def_ms": {"boost/detail/sp_counted_base_impl.hpp": [(OLD, NEW)]},
       "hdr_def": {"boost/detail/sp_counted_base_impl.hpp": [(OLD, NEW)]}}
REPL.update({
    "hdr_def_ms": [(MS, MS.replace("inline ", "")), (DEF, DEF + "#define BOOST_SP_INLINE_BASE_DESTRUCTOR\n")],
    "hdr_def": [(DEF, DEF + "#define BOOST_SP_INLINE_BASE_DESTRUCTOR\n")],
})
# Round 2 (unit applied: MakeShake ordinary, base destructor inline): std::exception's RTTI name
# ahead of std::bad_alloc's in .rodata.
UU = "void UnusedUpdate_8000D094(CameraManager *manager, float dt) {\n    fn_8000D0F0(manager, 0);\n"
WH = "#define MSL_EXCEPTION_WHAT_OUT_OF_LINE\n"
REPL.update({
    "r2_base": [],
    "r2_what_inline": [(WH, "")],
    "r2_typeid_unused": [(UU, UU.replace("    fn_8000D0F0(manager, 0);\n", "    (void)typeid(std::exception);\n    fn_8000D0F0(manager, 0);\n"))],
    "r2_typeid_unused_end": [(UU, UU + "    (void)typeid(std::exception);\n")],
    "r2_typeid_inline_top": [(U, "inline const std::type_info &ExceptionType() {\n    return typeid(std::exception);\n}\n" + U)],
})
