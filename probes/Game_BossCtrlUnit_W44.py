"""Wave 44: BossCtrlUnit_StageObject::Tick with the vector class (Game/Vector3.h) in place of the
explicit calls of its copy constructor and assignment."""
SCORE = ["Tick__24BossCtrlUnit_StageObjectFf"]
INC = ('#include "Game/CameraState.h"\n', '#include "Game/CameraState.h"\n#include "Game/Vector3.h"\n')
CAM = ("    Vec3f camera;\n    fn_800091EC(&camera, fn_80010244(fn_80009548(), index));\n",
       "    Vector3 camera(*reinterpret_cast<const Vector3 *>(fn_80010244(fn_80009548(), index)));\n")
TGT = ("    Vec3f target;\n    if (chara.get() != 0) {\n        fn_800091D0(&target, &chara->m_position);\n    }\n",
       "    Vector3 target;\n    if (chara.get() != 0) {\n        target = *reinterpret_cast<const Vector3 *>(&chara->m_position);\n    }\n")
LN1 = ("fn_80020A20(&line, &camera, &target);", "fn_80020A20(&line, AsVec3f(camera), AsVec3f(target));")
LN2 = ("fn_80020A20(&back, &target, &camera);", "fn_80020A20(&back, AsVec3f(target), AsVec3f(camera));")
LN1c = ("fn_80020A20(&line, &camera, &target);", "fn_80020A20(&line, (Vec3f *)&camera, (Vec3f *)&target);")
LN2c = ("fn_80020A20(&back, &target, &camera);", "fn_80020A20(&back, (Vec3f *)&target, (Vec3f *)&camera);")
H1 = ("            Vec3f hit;\n            fn_800091EC(&hit, fn_8001E9BC(HitObject(backHits)));\n            if (fn_8040CF50(&Ref(((VectorSubtractFn)fn_8040CD74)(&hit, &m_position))) < m_radius) {",
      "            Vector3 hit(*reinterpret_cast<const Vector3 *>(fn_8001E9BC(HitObject(backHits))));\n            if (fn_8040CF50(&Ref(((VectorSubtractFn)fn_8040CD74)((Vec3f *)&hit, &m_position))) < m_radius) {")
H0 = ("        Vec3f hit;\n        fn_800091EC(&hit, fn_8001E9BC(HitObject(hits)));\n        if (fn_8040CF50(&Ref(((VectorSubtractFn)fn_8040CD74)(&hit, &m_position))) < m_radius) {",
      "        Vector3 hit(*reinterpret_cast<const Vector3 *>(fn_8001E9BC(HitObject(hits))));\n        if (fn_8040CF50(&Ref(((VectorSubtractFn)fn_8040CD74)((Vec3f *)&hit, &m_position))) < m_radius) {")
REPL = {
    "base": [],
    "cam": [INC, CAM, LN1c, LN2c],
    "cam_tgt": [INC, CAM, TGT, LN1c, LN2c],
    "all": [INC, CAM, TGT, LN1c, LN2c, H0, H1],
    "all_inl": [INC, CAM, TGT, LN1, LN2, H0, H1],
    "hits": [INC, H0, H1],
}
