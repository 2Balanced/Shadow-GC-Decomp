"""Wave 43: the three bind callers with TargetVector's copy constructor out of line (what retail's
bl fn_800091EC; mr r6,r3 calls for), scored with the bind instances whose code it changes."""
SCORE = ["fn_801E7FB4", "fn_801E81B0", "fn_801E8218",
         "__ct__Q35boost3_bi21value<12TargetVector>FRCQ35boost3_bi21value<12TargetVector>"]
TV = """    TargetVector(const TargetVector &from) {
        fn_800091EC(reinterpret_cast<Vec3f *>(this), reinterpret_cast<const Vec3f *>(&from));
    }
"""
REPL = {
    "base": [],
    "ool": [(TV, "    TargetVector(const TargetVector &from);\n")],
}
