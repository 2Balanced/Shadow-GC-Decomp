"""Wave 47 (r2): fn_8049572C's 32-bit inner loop spellings (li offset first)."""
SCORE = ["fn_8049572C"]
OLD = """                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset += 4;
"""
V = {
 "inc_first": """                from = (u16 *)(line + offset);
                offset += 4;
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
""",
 "post": """                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset = offset + 4;
""",
 "inl": """                from = (u16 *)(line + (offset += 4) - 4);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
""",
 "pp": """                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = *from++;
                *(u16 *)(dst + (at + 0x20)) = *from;
                offset += 4;
""",
 "idx": """                *(u16 *)(dst + at) = *(u16 *)(line + offset);
                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + offset + 2);
                offset += 4;
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
FOR = "            for (x = 0; x < width; x++) {\n                if ((x & 3) == 0) tileOffset"
REPL["inc_for"] = [(OLD, OLD.replace("                offset += 4;\n", "")), (FOR, "            for (x = 0; x < width; x++, offset += 4) {\n                if ((x & 3) == 0) tileOffset")]
