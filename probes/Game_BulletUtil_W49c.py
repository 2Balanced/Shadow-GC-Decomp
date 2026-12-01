"""Wave 49 (g4): fn_8005A9D0: the manager, world and object as inline results (kind 4)."""
SCORE = ["fn_8005A9D0"]
HEAD = "#pragma opt_dead_assignments off\nextern \"C\" HitResult fn_8005A9D0("
MGRI = "static inline void *ContactManager() { return fn_80021B08(); }\nstatic inline void *ContactWorld() { return fn_80020D40(); }\n"
W = "    void *world = fn_80020D40();\n    void *manager = fn_80021B08();\n"
O1 = "            void *object = node->m_object;\n            boost::shared_ptr<CharInfo> hit;\n"
A_O2 = "            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n"
A_N2 = "            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));\n            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));\n"
import itertools
REPL = {}
ws = {"w0": W,
      "wm": "    void *world = fn_80020D40();\n    void *manager = ContactManager();\n",
      "ww": "    void *world = ContactWorld();\n    void *manager = fn_80021B08();\n",
      "wb": "    void *world = ContactWorld();\n    void *manager = ContactManager();\n",
      "mw": "    void *manager = fn_80021B08();\n    void *world = fn_80020D40();\n"}
os_ = {"o0": O1, "oi": O1.replace("node->m_object", "ContactObject(node)")}
ds = {"d0": A_O2, "d1": A_N2}
for (wk, wv), (ok, ov), (dk, dv) in itertools.product(ws.items(), os_.items(), ds.items()):
    REPL["%s_%s_%s" % (wk, ok, dk)] = [(HEAD, MGRI + HEAD), (W, wv), (O1, ov), (A_O2, dv)]
