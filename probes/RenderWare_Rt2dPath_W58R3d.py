"""Wave 58 (R3): fn_804754F4's halving as sums then scales (RwV2dAdd/RwV2dScale style), and the
product's operand order."""
import re
SCORE = ["fn_804754F4"]
OLD = """            left[1].x = 0.5f * (x0 + x1);
            mid.x = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + p[2].y);
            right[2].x = 0.5f * (p[3].x + p[2].x);
            right[2].y = 0.5f * (p[3].y + p[2].y);
            left[2].y = 0.5f * (left[1].y + mid.y);
            left[2].x = 0.5f * (left[1].x + mid.x);
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * (right[2].y + mid.y);
            left[3].x = 0.5f * (left[2].x + right[1].x);
            left[3].y = 0.5f * (left[2].y + right[1].y);
"""
def post(s):
    return re.sub(r"0\.5f \* \(([^+]+) \+ ([^)]+)\)", r"(\1 + \2) * 0.5f", s)
def split(s):
    out = []
    for line in s.splitlines(True):
        m = re.match(r"(\s*)(\S+) = 0\.5f \* \((.+)\);", line)
        out.append("%s%s = %s;\n%s%s *= 0.5f;\n" % (m.group(1), m.group(2), m.group(3), m.group(1), m.group(2)))
    return "".join(out)
def split2(s):
    a, b = [], []
    for line in s.splitlines(True):
        m = re.match(r"(\s*)(\S+) = 0\.5f \* \((.+)\);", line)
        a.append("%s%s = %s;\n" % (m.group(1), m.group(2), m.group(3)))
        b.append("%s%s *= 0.5f;\n" % (m.group(1), m.group(2)))
    return "".join(a[:2] + b[:2] + a[2:4] + b[2:4] + a[4:6] + b[4:6] + a[6:8] + b[6:8] + a[8:10] + b[8:10] + a[10:] + b[10:])
REPL = {"post": [(OLD, post(OLD))], "split": [(OLD, split(OLD))], "split2": [(OLD, split2(OLD))]}
