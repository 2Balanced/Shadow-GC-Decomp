"""Wave 51 (R1): fn_8044DD1C (a_j6 of W51R1d): spellings of the run index (retail zero-extends and
doubles i in one rlwinm in the body; we reuse the loop test's clrlwi)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpSkinGameCube_W51R1d.py")).read())
SCORE = ["fn_8044DD1C"]
B = REPL["a_j6"]
OLDR = RD
FORMS = {
 "shl": ("i << 1", "(i << 1)"),
 "two": ("2 * i", "2 * i"),
 "cast": ("(u32)i * 2", "(u32)i * 2"),
 "s32": ("(s32)i * 2", "(s32)i * 2"),
 "add": ("i + i", "i + i"),
 "front": None,
 "u8p": None,
 "idx2": None,
}
NEW = {}
for k, f in FORMS.items():
    if f is None: continue
    nr = "        bone = ((u8 *)skin->split.meshRLE)[%s + start];\n        count = ((u8 *)skin->split.meshRLE)[%s + start + 1];\n" % f
    NEW[k] = [(B[0][0], B[0][1].replace(OLDR, nr))]
nr = "        bone = ((u8 *)skin->split.meshRLE)[start + i * 2];\n        count = ((u8 *)skin->split.meshRLE)[start + i * 2 + 1];\n"
NEW["front"] = [(B[0][0], B[0][1].replace(OLDR, nr))]
nr = "        bone = (((u8 *)skin->split.meshRLE) + i * 2)[start];\n        count = (((u8 *)skin->split.meshRLE) + i * 2)[start + 1];\n"
NEW["u8p"] = [(B[0][0], B[0][1].replace(OLDR, nr))]
nr = "        bone = ((u8 *)skin->split.meshRLE)[i * 2 + start];\n        count = ((u8 *)skin->split.meshRLE)[1 + i * 2 + start];\n"
NEW["idx2"] = [(B[0][0], B[0][1].replace(OLDR, nr))]
for name in list(NEW):
    NEW[name + "_wh"] = [(a, b.replace("    for (i = 0; i < numRuns; i++) {\n", "    i = 0;\n    while (i < numRuns) {\n").replace("        bone++;\n        }\n    }\n}\n", "XX")) for a, b in NEW[name]]
REPL = {k: v for k, v in NEW.items() if not k.endswith("_wh")}
REPL["base"] = B
