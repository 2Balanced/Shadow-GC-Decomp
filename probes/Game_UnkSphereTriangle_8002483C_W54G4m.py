"""Wave 54 (agent G4): fn_80024AC8: SegmentDistanceSq's locals in other declaration orders."""
SCORE = ["fn_80024AC8"]
B1 = """        if (t >= length) {
            float dx = x - segment.x;
            float dy = y - segment.y;
            float dz = z - segment.z;
            return dx * dx + dy * dy + dz * dz;
        }"""
B2 = """        float f = t / length;
        float dx = x - f * segment.x;
        float dy = y - f * segment.y;
        float dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;"""
R1 = """        if (t >= length) {
            float dz;
            float dy;
            float dx;
            dx = x - segment.x;
            dy = y - segment.y;
            dz = z - segment.z;
            return dx * dx + dy * dy + dz * dz;
        }"""
R2a = """        float dz;
        float dy;
        float dx;
        float f = t / length;
        dx = x - f * segment.x;
        dy = y - f * segment.y;
        dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;"""
R2b = """        float dz;
        float dy;
        float dx;
        float f;
        f = t / length;
        dx = x - f * segment.x;
        dy = y - f * segment.y;
        dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;"""
R2c = """        float dx;
        float dy;
        float dz;
        float f = t / length;
        dx = x - f * segment.x;
        dy = y - f * segment.y;
        dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;"""
REPL = {"cur": [], "r1": [(B1, R1)], "r1r2a": [(B1, R1), (B2, R2a)], "r1r2b": [(B1, R1), (B2, R2b)],
        "r1r2c": [(B1, R1), (B2, R2c)], "r2a": [(B2, R2a)]}
