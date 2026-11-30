"""Wave 43, round 2: BulletGun's static initializer. The speeds non-const (stores to them keep
their place among the records' stores, round 1), defined between the fourth and the fifth record
as retail stores them; the records moved ahead of the functions (forward declarations of the
Create functions) and an unused function that pools the speeds' constants first (wave 41's
builder)."""
SRC = open("src/Game/BulletGun.cpp", encoding="utf-8").read()
SCORE = ["__sinit_BulletGun_cpp"]
SPEEDS = """/* The speeds of the bullets. */
static const float s_speed = Plain(500.0f);
static const float s_slowSpeed = Plain(300.0f);
"""
NSPEEDS = SPEEDS.replace("static const float", "static float")
REC_START = SRC.index("UnkBulletType_80546018 lbl_8051DB34 = {")
REC_END = SRC.index("UnkBulletType_80546018 lbl_8051DC38 = {")
REC_END = SRC.index("\n", REC_END) + 1
RECORDS = SRC[REC_START:REC_END]
R1 = RECORDS[:RECORDS.index("UnkBulletType_80546018 lbl_8051DB84")]
R2 = RECORDS[len(R1):]
FWD = "".join("static void Create%d(const ShotInfo &info);\n" % i for i in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13))
FWD += "static HitResult HitTest9(const ShotInfo &info, float time);\nstatic HitResult HitTest10(const ShotInfo &info, float time);\n\n"
EXTERNS_END = "extern UnkBulletType_80546018 lbl_8051DC38;\n"
UNUSED = """/* Not original: never called (the linker drops it); it pools the speeds' constants ahead of the
 * records' ones, as retail has them. */
void BulletGunSpeedOrder_(float *speeds) {
    speeds[0] = 500.0f;
    speeds[1] = 300.0f;
}

"""
UNUSED_NOW = "#pragma defer_codegen off\n" + UNUSED + "#pragma defer_codegen reset\n"


def build(mid, unused=UNUSED, top=False):
    t = SRC.replace(SPEEDS, "")
    t = t.replace(RECORDS, "")
    if top:
        t = t.replace("static BulletPosition Propagate(", (unused or "") + "static BulletPosition Propagate(", 1)
        unused = ""
    t = t.replace(EXTERNS_END, EXTERNS_END + "\n" + (unused or "") + FWD + mid)
    return t


V = {}
V["mid_unused"] = build(R1 + NSPEEDS + R2)
V["mid"] = build(R1 + NSPEEDS + R2, unused="")
V["mid_now"] = build(R1 + NSPEEDS + R2, unused=UNUSED_NOW)
V["before_unused"] = build(NSPEEDS + RECORDS)
V["mid_const_now"] = build(R1 + SPEEDS + R2, unused=UNUSED_NOW)
REPL = {}
for k, v in V.items():
    REPL[k] = [(SRC, v)]
