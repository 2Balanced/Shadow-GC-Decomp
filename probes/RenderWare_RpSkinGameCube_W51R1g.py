"""Wave 51 (R1): fn_8044DD1C: (u32)i * 2 index with the u8 temporaries of W51R1d (f8 forms),
for retail's copy of the bone byte (lbz r0; mr r27,r0)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpSkinGameCube_W51R1d.py")).read())
SCORE = ["fn_8044DD1C", "fn_8044DE74"]
NEW = {}
for k, v in REPL.items():
    NEW[k] = [(a, b.replace("[i * 2 + start", "[(u32)i * 2 + start")) for a, b in v]
# block-scope u8 temporaries, function-scope rest
for jpos in range(0, 8):
    order = base[:]
    order.insert(jpos, "j")
    for blk in ("u8 b8 = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start];\n        u8 c8 = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start + 1];\n        bone = b8;\n        count = c8;\n",
                "u8 b8 = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start];\n        count = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start + 1];\n        bone = b8;\n",
                "u32 b8 = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start];\n        count = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start + 1];\n        bone = b8;\n"):
        NEW["blk%d_j%d" % (len(blk) % 7, jpos)] = [(OLD, "".join(D[x] for x in order) + HEAD + "        " + blk + "\n")]
REPL = NEW
