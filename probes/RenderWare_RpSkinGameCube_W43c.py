"""Wave 43, RenderWare/RpSkinGameCube: fn_8044F740, the run address's operand order."""
SCORE = ["fn_8044F740"]
R = """            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
"""
V = {
 "g1": """            R2SkinRLE *run = (R2SkinRLE *)(first + (u8 *)(skin->split.meshRLE + k));
""",
 "g2": """            R2SkinRLE *run = (R2SkinRLE *)(first + (u8 *)&skin->split.meshRLE[k]);
""",
 "g3": """            R2SkinRLE *run = (R2SkinRLE *)&((u8 *)&skin->split.meshRLE[k])[first];
""",
 "g4": """            R2SkinRLE *run = (R2SkinRLE *)&first[(u8 *)&skin->split.meshRLE[k]];
""",
 "g5": """            R2SkinRLE *run = (R2SkinRLE *)((u8 *)skin->split.meshRLE + k * 2 + first);
""",
 "g6": """            R2SkinRLE *run = (R2SkinRLE *)(first + ((u8 *)skin->split.meshRLE + k * 2));
""",
}
REPL = {k: [(R, v)] for k, v in V.items()}
