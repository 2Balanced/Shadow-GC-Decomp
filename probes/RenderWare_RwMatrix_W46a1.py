"""Wave 46 (a1): fn_8047E298's absolute dot products as ternaries / helpers, with decl orders."""
import itertools
N = ["upAt", "atRight", "rightUp"]
OLD = {n: "                if (%s >= 0.0f) {\n                } else {\n                    %s = -%s;\n                }\n" % (n, n, n) for n in N}
FORMS = [
 lambda n: "                %s = (%s >= 0.0f) ? %s : -%s;\n" % (n, n, n, n),
 lambda n: "                if (%s < 0.0f) {\n                    %s = -%s;\n                }\n" % (n, n, n),
 lambda n: "                if (!(%s >= 0.0f)) {\n                    %s = -%s;\n                }\n" % (n, n, n),
 lambda n: "                if (%s >= 0.0f) {\n                    %s = %s;\n                } else {\n                    %s = -%s;\n                }\n" % (n, n, n, n, n),
]
ALTS = {n: (OLD[n], [f(n) for f in FORMS]) for n in N}
MORE = [
 lambda n: "                if (%s >= 0.0f) {\n                    ;\n                } else {\n                    %s = -%s;\n                }\n" % (n, n, n),
 lambda n: "                if (%s >= 0.0f) {\n                    goto %sDone;\n                }\n                %s = -%s;\n            %sDone:\n" % (n, n, n, n, n),
 lambda n: "                %s = R5Abs(%s);\n" % (n, n),
 lambda n: "                if (%s >= 0.0f) {\n                } else if (1) {\n                    %s = -%s;\n                }\n" % (n, n, n),
 lambda n: "                do {\n                    if (%s >= 0.0f) break;\n                    %s = -%s;\n                } while (0);\n" % (n, n, n),
]
ALTS = {n: (OLD[n], [f(n) for f in FORMS + MORE]) for n in N}
ALTS_MODE = "cross"
