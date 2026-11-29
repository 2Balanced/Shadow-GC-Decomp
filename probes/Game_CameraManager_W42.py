"""Wave 42: CameraManager - the shared_ptr base destructor declared out of line (no local vtable) but
defined inline, so the control blocks' destructors inline it as retail's do."""
D1 = "    __dt__Q35boost6detail137sp_counted_base_impl<PQ412SonicteamUSA6System6Camera11CameraShake,Q25boost60checked_deleter<Q412SonicteamUSA6System6Camera11CameraShake>>Fv"
SCORE = ["__dt__Q35boost6detail137sp_counted_base_impl<PQ412SonicteamUSA6System6Camera11CameraShake,Q25boost60checked_deleter<Q412SonicteamUSA6System6Camera11CameraShake>>Fv",
         "__dt__Q35boost6detail149sp_counted_base_impl<PQ412SonicteamUSA6System6Camera17CameraManagerUnit,Q25boost66checked_deleter<Q412SonicteamUSA6System6Camera17CameraManagerUnit>>Fv"]
OLD = "private:\n\n    sp_counted_base(sp_counted_base const &);\n    sp_counted_base & operator= (sp_counted_base const &);\n\n    long use_count_;        // #shared\n    long weak_count_;       // #weak + (#shared != 0)\n};\n"
NEW = OLD + "\n#ifdef BOOST_SP_EXTERN_BASE_DESTRUCTOR\ninline sp_counted_base::~sp_counted_base() {}\n#endif\n"
HDR = {"inline_def": {"boost/detail/sp_counted_base_impl.hpp": [(OLD, NEW)]}}
REPL = {}
