"""Wave 44: fn_80043FB8's set-up block unscheduled (the order GC/2.7 hands its scheduler), and with
other types for the locals (in Game/GameSystem a char local's type changed a later block's
scheduling with the same instructions)."""
SECTIONS = [".sdata2"]
SCORE = ["fn_80043FB8"]
F = "extern \"C\" u32 fn_80043FB8(const u8 *src, u8 *dst) {\n"
N = "/* The notice's task (names inferred). */\n"
REPL = {
  "nosched": [(F, "#pragma scheduling off\n" + F)],
}

# .data order: retail has fn_80043C58's jump table ahead of TExpandBG's vtable (compare with
# build/t/order.py): which virtual is the class's key function
SECTIONS = [".data", ".rodata", ".text"]
VD = "    virtual ~TExpandBG();\n    virtual bool Run();\n"
REPL["run_first"] = [(VD, "    virtual bool Run();\n    virtual ~TExpandBG();\n")]
DD = "TExpandBG::~TExpandBG() {\n    fn_8025D144(fn_80014B90(), this);\n}\n"
REPL["dtor_inline"] = [(DD, "inline " + DD)]
REPL["dtor_inclass"] = [(DD, ""), ("    virtual ~TExpandBG();\n", "    virtual ~TExpandBG() {\n        fn_8025D144(fn_80014B90(), this);\n    }\n")]
REPL["notice_dtor"] = [("    virtual void Tick(float dt);\n\n    static const char *s_taskName;", "    virtual ~TExpandNotice();\n    virtual void Tick(float dt);\n\n    static const char *s_taskName;"), ("void TExpandNotice::Tick(float dt) {", "TExpandNotice::~TExpandNotice() {}\n\nvoid TExpandNotice::Tick(float dt) {")]
REPL["run_inline"] = [("bool TExpandBG::Run() {", "inline bool TExpandBG::Run() {")]
REPL["both_inline"] = [(DD, "inline " + DD), ("bool TExpandBG::Run() {", "inline bool TExpandBG::Run() {")]
