"""Wave 44: ProcessEvents with its loop inside an inline function (the wave 40 lever: an inlined
loop gets a block of its own, so what the loop hoists follows the copy of this), and LoadParts."""
P = "ProcessEvents__Q218UnkMotion_8022F0584ImplFP14_stMtnPlayWork"
SCORE = [P]
OLD = open(__file__.replace("probes", "src/Game").replace("Game_UnkMotion_8022F058_W44.py", "UnkMotion_8022F058.cpp"), encoding="utf-8").read()
a = OLD.index("void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n")
b = OLD.index("void UnkMotion_8022F058::Impl::LoadParts(")
FN = OLD[a:b]
DECL = "    void ProcessEvents(_stMtnPlayWork *work);\n"

def loopfn(head, selfdecl, s="self", vconst="const "):
    body = FN.split("{\n", 1)[1]
    body = body.replace("    Impl *const self = this;\n", selfdecl)
    body = body.replace("self->", s).replace(", self, 2", ", " + ("this" if s == "" else "self") + ", 2")
    body = body.replace("s32 *const value", "s32 *" + vconst + "value")
    return head + " {\n" + body

REPL = {"base": []}
# the loop in an inline member, this plain
REPL["inl_member"] = [(DECL, DECL + "    void PumpEvents(_stMtnPlayWork *work);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(_stMtnPlayWork *work)", "", "") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(work);\n}\n\n")]
REPL["inl_member_nc"] = [(DECL, DECL + "    void PumpEvents(_stMtnPlayWork *work);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(_stMtnPlayWork *work)", "", "", "") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(work);\n}\n\n")]
REPL["inl_member_self"] = [(DECL, DECL + "    void PumpEvents(_stMtnPlayWork *work);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(_stMtnPlayWork *work)", "    Impl *const self = this;\n") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(work);\n}\n\n")]
# the loop in an inline static taking the impl
REPL["inl_static"] = [(DECL, DECL + "    static void PumpEvents(Impl *self, _stMtnPlayWork *work);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(Impl *self, _stMtnPlayWork *work)", "") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(this, work);\n}\n\n")]
REPL["inl_static_nc"] = [(DECL, DECL + "    static void PumpEvents(Impl *self, _stMtnPlayWork *work);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(Impl *self, _stMtnPlayWork *work)", "", vconst="") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(this, work);\n}\n\n")]
REPL["inl_static_wfirst"] = [(DECL, DECL + "    static void PumpEvents(_stMtnPlayWork *work, Impl *self);\n"),
    (FN, loopfn("inline void UnkMotion_8022F058::Impl::PumpEvents(_stMtnPlayWork *work, Impl *self)", "") +
     "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n    PumpEvents(work, this);\n}\n\n")]
# plain this, no copy
REPL["plain"] = [(FN, loopfn("void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work)", "", ""))]
REPL["plain_nc"] = [(FN, loopfn("void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work)", "", "", ""))]

# The scheduler's processor model, for this function only.
HEAD = "void UnkMotion_8022F058::Impl::ProcessEvents(_stMtnPlayWork *work) {\n"
NEXT = "void UnkMotion_8022F058::Impl::LoadParts(s32 slot, const BirdMotionTable *table) {\n"
for cpu in ("401", "403", "505", "555", "601", "602", "603", "604", "740", "750", "7400", "8240", "8260")  # 801/821/823/850/860 hang the compiler; every model leaves the 0xD004 temporary in r5:
    REPL["sched_" + cpu] = [(HEAD, "#pragma scheduling " + cpu + "\n" + HEAD), (NEXT, "#pragma scheduling reset\n" + NEXT)]
