"""Wave 54 (agent G4): fn_80025E2C register residue (13 rows): inner-block shapes."""
SCORE = ["fn_80025E2C"]
IN0 = """        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
        float eps2 = 0.0001f * (mc * ma);"""
REPL = {"cur": []}
REPL["axloc"] = [(IN0, """        float ax = a->x;
        float ay = a->y;
        float az = a->z;
        n.x = c->y * az - c->z * ay;
        n.y = c->z * ax - c->x * az;
        n.z = c->x * ay - c->y * ax;
        float eps2 = 0.0001f * (mc * ma);""")]
REPL["eps2first"] = [(IN0, """        float eps2 = 0.0001f * (mc * ma);
        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;""")]
REPL["n2"] = [(IN0, """        Vec3f n2;
        n2.x = c->y * a->z - c->z * a->y;
        n2.y = c->z * a->x - c->x * a->z;
        n2.z = c->x * a->y - c->y * a->x;
        n = n2;
        float eps2 = 0.0001f * (mc * ma);""")]
REPL["abs_late"] = [("""    Vec3f ab;
    ab.x = a->x + b->x;
    ab.y = a->y + b->y;
    ab.z = a->z + b->z;
    float ma""", """    float ma"""), ("""    Vec3f n;
    float mz;""", """    Vec3f ab;
    ab.x = a->x + b->x;
    ab.y = a->y + b->y;
    ab.z = a->z + b->z;
    Vec3f n;
    float mz;""")]
REPL["mamc"] = [("float eps2 = 0.0001f * (mc * ma);", "float eps2 = 0.0001f * (ma * mc);")]
REPL["epsfirst"] = [("""    n.x = c->y * b->z - c->z * b->y;
    n.y = c->z * b->x - c->x * b->z;
    n.z = c->x * b->y - c->y * b->x;
    float eps = 0.0001f * (mc * mb);""", """    float eps = 0.0001f * (mc * mb);
    n.x = c->y * b->z - c->z * b->y;
    n.y = c->z * b->x - c->x * b->z;
    n.z = c->x * b->y - c->y * b->x;""")]
REPL["t1sub"] = [("float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;",
                  "float t1 = mx * (c->x - a->x) + my * (c->y - a->y) + mz * (c->z - a->z);")]
REPL["mdecl_xyz"] = [("""    float mz;
    float my;
    float mx;""", """    float mx;
    float my;
    float mz;""")]
REPL["m2locals"] = [("""    mx = b->y * n.z - b->z * n.y;
    my = b->z * n.x - b->x * n.z;
    mz = b->x * n.y - b->y * n.x;""", """    float mx2 = b->y * n.z - b->z * n.y;
    float my2 = b->z * n.x - b->x * n.z;
    float mz2 = b->x * n.y - b->y * n.x;
    mx = mx2; my = my2; mz = mz2;""")]
REPL["dotA"] = [("if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {",
                 "float s0 = a->x * mx + a->y * my + a->z * mz;\n    if (s0 * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {")]
REPL["t0pos"] = [("float t0 = -(a->x * mx + a->y * my + a->z * mz);", "float t0 = -(a->y * my + a->x * mx + a->z * mz);")]
