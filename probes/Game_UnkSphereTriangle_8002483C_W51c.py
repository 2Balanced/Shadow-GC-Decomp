"""Wave 51 (agent M6): fn_80025E2C under opt_propagation off - the c - a vector, the scale."""
SCORE = ["fn_80025E2C"]
T1 = "    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;\n"
CA = "    Vec3f ca;\n    ca.x = c->x - a->x;\n    ca.y = c->y - a->y;\n    ca.z = c->z - a->z;\n"
T0 = "    float t0 = -(a->x * mx + a->y * my + a->z * mz);\n"
NE = "        nearest->x = c->x * Abs(t0 / (t0 - t1));\n        nearest->y = c->y * Abs(t0 / (t0 - t1));\n        nearest->z = c->z * Abs(t0 / (t0 - t1));\n"
REPL = {"cur": [],
  "ca_before_t0": [(T0, CA + T0), (T1, "    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n")],
  "ca_after_t0": [(T1, CA + "    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n")],
  "ca_top": [("    Vec3f ab;\n", "    Vec3f ab;\n    Vec3f ca;\n"), (T1, CA.replace("    Vec3f ca;\n", "") + "    float t1 = ca.x * mx + ca.y * my + ca.z * mz;\n")],
  "t_local": [(NE, "        float t = t0 / (t0 - t1);\n        nearest->x = c->x * Abs(t);\n        nearest->y = c->y * Abs(t);\n        nearest->z = c->z * Abs(t);\n")],
  "t0neg": [(T0, "    float t0 = a->x * mx + a->y * my + a->z * mz;\n    t0 = -t0;\n")],
}
