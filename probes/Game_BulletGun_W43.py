"""Wave 43: BulletGun's static initializer (retail stores the two speeds right after the lmw, ahead
of the records kept in volatile registers; GC/2.7 stores them last). BulletCannon.cpp, which
matches, declares its speeds `static float` (not const): the speeds' constness and place."""
SRC = open("src/Game/BulletGun.cpp", encoding="utf-8").read()
SCORE = ["__sinit_BulletGun_cpp"]
SPEEDS = """/* The speeds of the bullets. */
static const float s_speed = Plain(500.0f);
static const float s_slowSpeed = Plain(300.0f);
"""
REPL = {
    "nonconst_both": [(SPEEDS, SPEEDS.replace("static const float", "static float"))],
    "nonconst_speed": [(SPEEDS, SPEEDS.replace("static const float s_speed", "static float s_speed"))],
    "nonconst_slow": [(SPEEDS, SPEEDS.replace("static const float s_slowSpeed", "static float s_slowSpeed"))],
    "volatile_both": [(SPEEDS, SPEEDS.replace("static const float", "static volatile float"))],
}
