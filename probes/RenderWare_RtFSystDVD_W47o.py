"""Wave 47 (r3): fn_8047AC10 on W47j s32_bytes: spellings of the refill's bound test."""
import importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("j", os.path.join(_d, "RenderWare_RtFSystDVD_W47j.py")); J = importlib.util.module_from_spec(s); s.loader.exec_module(J)
BASE = J.REPL["s32_bytes"]
C0 = "            if (end < bytes + offset) {\n                bytes = end - offset;\n            }\n"
V = {
 "gt": "            if (bytes + offset > end) {\n                bytes = end - offset;\n            }\n",
 "ogt": "            if (offset + bytes > end) {\n                bytes = end - offset;\n            }\n",
 "olt": "            if (end < offset + bytes) {\n                bytes = end - offset;\n            }\n",
 "sub": "            if (end - offset < bytes) {\n                bytes = end - offset;\n            }\n",
 "ge": "            if (!(end >= bytes + offset)) {\n                bytes = end - offset;\n            }\n",
 "tern": "            bytes = (end < bytes + offset) ? end - offset : bytes;\n",
 "neg": "            if (end < bytes + offset) {\n                bytes = -offset + end;\n            }\n",
 "sum": "            {\n                s32 last = bytes + offset;\n                if (end < last) {\n                    bytes = end - offset;\n                }\n            }\n",
}
REPL = {k: [(a, b.replace(C0, v)) for a, b in BASE] for k, v in V.items()}
