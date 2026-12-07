"""Wave 54 (agent G4): fn_80024AC8: the first statements (v[1] loaded before v[0] in retail)."""
SCORE = ["fn_80024AC8"]
B = """    e1.x = v[1]->x - v[0]->x;
    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    e1.y = v[1]->y - v[0]->y;
    float dz = center->z - v[0]->z;
    e1.z = v[1]->z - v[0]->z;
"""
REPL = {"cur": [],
 "dxlater": [(B, """    e1.x = v[1]->x - v[0]->x;
    e1.y = v[1]->y - v[0]->y;
    e1.z = v[1]->z - v[0]->z;
    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    float dz = center->z - v[0]->z;
""")],
 "dxfirst": [(B, """    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    float dz = center->z - v[0]->z;
    e1.x = v[1]->x - v[0]->x;
    e1.y = v[1]->y - v[0]->y;
    e1.z = v[1]->z - v[0]->z;
""")],
 "v1loc": [(B, """    const Vec3f *v1 = v[1];
    e1.x = v1->x - v[0]->x;
    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    e1.y = v1->y - v[0]->y;
    float dz = center->z - v[0]->z;
    e1.z = v1->z - v[0]->z;
""")],
 "dydecl": [(B, """    float dx;
    float dy;
    float dz;
    e1.x = v[1]->x - v[0]->x;
    dx = center->x - v[0]->x;
    dy = center->y - v[0]->y;
    e1.y = v[1]->y - v[0]->y;
    dz = center->z - v[0]->z;
    e1.z = v[1]->z - v[0]->z;
""")],
}
