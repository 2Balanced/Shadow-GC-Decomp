"""Wave 43, round 3: BulletGun's static initializer. Stores to const objects move freely (round 1:
the const speeds go last, non-const ones keep their place); retail has the lmw right after the
records held in r28-r31 and the rest after it, as if the records' stores moved freely too: the
records declared const."""
SRC = open("src/Game/BulletGun.cpp", encoding="utf-8").read()
SCORE = ["__sinit_BulletGun_cpp", "Create0__FRCQ26Weapon8ShotInfo", "HitTest9__FRCQ26Weapon8ShotInfof"]


def const_records(t, ext="extern const", defn="extern const"):
    t = t.replace("extern UnkBulletType_80546018 lbl_", ext + " UnkBulletType_80546018 lbl_")
    t = t.replace("\nUnkBulletType_80546018 lbl_", "\n" + defn + " UnkBulletType_80546018 lbl_")
    return t


REPL = {
    "const_records": [(SRC, const_records(SRC))],
    "const_records_def": [(SRC, const_records(SRC, defn="const"))],
}
